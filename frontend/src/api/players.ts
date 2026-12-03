export type Player = {
  user_id: number
  game_tag: string
  is_host: number
}

export type AddedPlayer = {
  id: string
  game_tag: string
  is_host: number
}

export type ApiError = {
  error: string
  message: string
}

const UNKNOWN_ERROR: ApiError = {
  error: 'UNKNOWN',
  message: 'Something went wrong. Try again.',
}

function isApiError(body: unknown): body is ApiError {
  return (
    typeof body === 'object' &&
    body !== null &&
    typeof (body as ApiError).error === 'string' &&
    typeof (body as ApiError).message === 'string'
  )
}

async function readError(response: Response): Promise<ApiError> {
  const body: unknown = await response.json().catch(() => null)
  return isApiError(body) ? body : UNKNOWN_ERROR
}

export async function listPlayers(): Promise<Player[]> {
  const response = await fetch('/players').catch(() => {
    throw UNKNOWN_ERROR
  })
  if (!response.ok) {
    throw await readError(response)
  }
  return response.json()
}

export async function addPlayer(gameTag: string): Promise<AddedPlayer> {
  const response = await fetch('/players', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ game_tag: gameTag }),
  }).catch(() => {
    throw UNKNOWN_ERROR
  })
  if (!response.ok) {
    throw await readError(response)
  }
  return response.json()
}
