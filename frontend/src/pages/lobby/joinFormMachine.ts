import type { AddedPlayer, ApiError } from '../../api/players'

type Role = 'GUEST' | 'HOST'

export type JoinFormState =
  | { status: 'EDITING' }
  | { status: 'JOINING'; tag: string }
  | { status: 'JOINING_FAILED'; error: ApiError }
  | { status: 'JOINED'; me: AddedPlayer; role: Role }

export type JoinFormEvent =
  | { type: 'join clicked'; tag: string }
  | { type: 'reply'; ok: true; me: AddedPlayer }
  | { type: 'reply'; ok: false; error: ApiError }

export const EDITING: JoinFormState = { status: 'EDITING' }

function tagNotEmpty(tag: string) {
  return tag !== ''
}

function hostCheck(me: AddedPlayer): Role {
  return me.is_host === 1 ? 'HOST' : 'GUEST'
}

export function joinFormMachine(state: JoinFormState, event: JoinFormEvent): JoinFormState {
  switch (state.status) {
    case 'EDITING':
    case 'JOINING_FAILED':
      return event.type === 'join clicked' && tagNotEmpty(event.tag)
        ? { status: 'JOINING', tag: event.tag }
        : state
    case 'JOINING':
      if (event.type !== 'reply') return state
      return event.ok
        ? { status: 'JOINED', me: event.me, role: hostCheck(event.me) }
        : { status: 'JOINING_FAILED', error: event.error }
    case 'JOINED':
      return state
  }
}
