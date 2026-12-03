import { useEffect } from 'react'
import JoinForm from './JoinForm'
import type { JoinFormState } from './joinFormMachine'
import PlayerList from './PlayerList'
import { useJoinForm } from './useJoinForm'
import { usePlayerList } from './usePlayerList'
import './Lobby.css'

function captionFor(join: JoinFormState) {
  if (join.status !== 'JOINED') return 'Pick a tag and join your friends.'
  return join.role === 'HOST'
    ? "You're the host. Start when everyone's in."
    : 'Waiting for the host to start the game.'
}

function Lobby() {
  const [list, sendToList] = usePlayerList()
  const [join, sendToJoin] = useJoinForm()

  useEffect(() => {
    if (join.status === 'JOINED') sendToList({ type: 'joined' })
  }, [join.status, sendToList])

  return (
    <main className="lobby">
      <header className="lobby__header">
        <span className="chip chip--label">Lobby</span>
        <h1 className="lobby__title">AI Quiz Arena</h1>
        <p className="lobby__caption">{captionFor(join)}</p>
      </header>

      <JoinForm state={join} onJoinClicked={(tag) => sendToJoin({ type: 'join clicked', tag })} />

      <PlayerList
        state={list}
        me={join.status === 'JOINED' ? join.me : null}
        onRetryTapped={() => sendToList({ type: 'retry tapped' })}
      />
    </main>
  )
}

export default Lobby
