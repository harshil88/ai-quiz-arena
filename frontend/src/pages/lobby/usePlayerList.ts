import { useEffect, useReducer } from 'react'
import { listPlayers, type ApiError } from '../../api/players'
import { LOADING, playerListMachine } from './playerListMachine'

export function usePlayerList() {
  const [state, send] = useReducer(playerListMachine, LOADING)

  useEffect(() => {
    if (state.status !== 'LOADING') return
    listPlayers().then(
      (players) => send({ type: 'reply', ok: true, players }),
      (error: ApiError) => send({ type: 'reply', ok: false, error }),
    )
  }, [state.status])

  return [state, send] as const
}
