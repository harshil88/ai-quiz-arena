import { useEffect, useReducer } from 'react'
import { addPlayer, type ApiError } from '../../api/players'
import { EDITING, joinFormMachine } from './joinFormMachine'

export function useJoinForm() {
  const [state, send] = useReducer(joinFormMachine, EDITING)

  useEffect(() => {
    if (state.status !== 'JOINING') return
    addPlayer(state.tag).then(
      (me) => send({ type: 'reply', ok: true, me }),
      (error: ApiError) => send({ type: 'reply', ok: false, error }),
    )
  }, [state])

  return [state, send] as const
}
