import asyncio
from collections.abc import AsyncIterator

import httpx
from starlette.types import ASGIApp, Message, Scope


class StreamingASGITransport(httpx.AsyncBaseTransport):
    def __init__(self, app: ASGIApp) -> None:
        self._app = app

    async def handle_async_request(self, request: httpx.Request) -> httpx.Response:
        exchange = Exchange(await request.aread())
        app_task = asyncio.create_task(exchange.run(self._app, to_scope(request)))
        await asyncio.wait([app_task, exchange.response_start], return_when=asyncio.FIRST_COMPLETED)
        if not exchange.response_start.done():
            app_task.result()
            raise RuntimeError("The app finished without sending a response")
        start = exchange.response_start.result()
        return httpx.Response(
            status_code=start["status"],
            headers=start["headers"],
            stream=ResponseStream(exchange, app_task),
        )


class Exchange:
    def __init__(self, body: bytes) -> None:
        self._body = body
        self._body_sent = False
        self.response_start: asyncio.Future[Message] = asyncio.get_running_loop().create_future()
        self.chunks: asyncio.Queue[bytes | None] = asyncio.Queue()
        self.disconnected = asyncio.Event()

    async def run(self, app: ASGIApp, scope: Scope) -> None:
        try:
            await app(scope, self.receive, self.send)
        finally:
            self.chunks.put_nowait(None)

    async def receive(self) -> Message:
        if not self._body_sent:
            self._body_sent = True
            return {"type": "http.request", "body": self._body, "more_body": False}
        await self.disconnected.wait()
        return {"type": "http.disconnect"}

    async def send(self, message: Message) -> None:
        if message["type"] == "http.response.start":
            self.response_start.set_result(message)
        elif message["type"] == "http.response.body" and message.get("body"):
            self.chunks.put_nowait(message["body"])


class ResponseStream(httpx.AsyncByteStream):
    def __init__(self, exchange: Exchange, app_task: asyncio.Task[None]) -> None:
        self._exchange = exchange
        self._app_task = app_task

    async def __aiter__(self) -> AsyncIterator[bytes]:
        while (chunk := await self._exchange.chunks.get()) is not None:
            yield chunk

    async def aclose(self) -> None:
        self._exchange.disconnected.set()
        await self._app_task


def to_scope(request: httpx.Request) -> Scope:
    return {
        "type": "http",
        "asgi": {"version": "3.0"},
        "http_version": "1.1",
        "method": request.method,
        "headers": [(name.lower(), value) for name, value in request.headers.raw],
        "scheme": request.url.scheme,
        "path": request.url.path,
        "raw_path": request.url.raw_path.split(b"?")[0],
        "query_string": request.url.query,
        "server": (request.url.host, request.url.port),
        "client": ("127.0.0.1", 123),
        "root_path": "",
    }
