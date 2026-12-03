import type { ApiError, Player } from '../../api/players'

export type PlayerListState =
  | { status: 'LOADING' }
  | { status: 'LIST_SHOWN'; players: Player[] }
  | { status: 'LIST_FAILED'; error: ApiError }

export type PlayerListEvent =
  | { type: 'reply'; ok: true; players: Player[] }
  | { type: 'reply'; ok: false; error: ApiError }
  | { type: 'retry tapped' }
  | { type: 'joined' }

export const LOADING: PlayerListState = { status: 'LOADING' }

export function playerListMachine(state: PlayerListState, event: PlayerListEvent): PlayerListState {
  switch (state.status) {
    case 'LOADING':
      if (event.type !== 'reply') return state
      return event.ok
        ? { status: 'LIST_SHOWN', players: event.players }
        : { status: 'LIST_FAILED', error: event.error }
    case 'LIST_FAILED':
      return event.type === 'retry tapped' ? LOADING : state
    case 'LIST_SHOWN':
      return event.type === 'joined' ? LOADING : state
  }
}
