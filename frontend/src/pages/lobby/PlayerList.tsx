import type { AddedPlayer, ApiError, Player } from '../../api/players'
import { initialOf } from './initialOf'
import type { PlayerListState } from './playerListMachine'

const SEATS = 5

function isMe(player: Player, me: AddedPlayer | null) {
  return me !== null && String(player.user_id) === me.id
}

function Seats({ players, me }: { players: Player[]; me: AddedPlayer | null }) {
  const openSeats = Math.max(SEATS - players.length, 0)
  return (
    <ul className="players__list">
      {players.map((player) => (
        <li key={player.user_id} className="seat seat--filled">
          <span className="seat__initial" aria-hidden="true">
            {initialOf(player.game_tag)}
          </span>
          <span className="seat__text">{player.game_tag}</span>
          {player.is_host === 1 && <span className="chip chip--host">Host</span>}
          {isMe(player, me) && <span className="chip chip--you">You</span>}
        </li>
      ))}
      {Array.from({ length: openSeats }, (_, i) => (
        <li key={`open-${i}`} className="seat seat--open">
          <span className="seat__initial" aria-hidden="true" />
          <span className="seat__text">
            {players.length === 0 && i === 0 ? 'Join first to become the host' : 'Open seat'}
          </span>
        </li>
      ))}
    </ul>
  )
}

function LoadingSeats() {
  return (
    <ul className="players__list" aria-busy="true">
      {Array.from({ length: SEATS }, (_, i) => (
        <li key={i} className="seat seat--open">
          <span className="seat__initial" aria-hidden="true" />
          <span className="seat__text">{i === 0 ? 'Loading players…' : ''}</span>
        </li>
      ))}
    </ul>
  )
}

function LoadFailed({ error, onRetryTapped }: { error: ApiError; onRetryTapped: () => void }) {
  return (
    <div className="players__failed">
      <p role="alert" className="players__error">
        {error.message}
      </p>
      <button type="button" className="button-secondary" onClick={onRetryTapped}>
        Try again
      </button>
    </div>
  )
}

type PlayerListProps = {
  state: PlayerListState
  me: AddedPlayer | null
  onRetryTapped: () => void
}

function PlayerList({ state, me, onRetryTapped }: PlayerListProps) {
  return (
    <section className="players">
      <div className="players__head">
        <h2 className="players__title">In the lobby</h2>
        {state.status === 'LIST_SHOWN' && (
          <span className="chip chip--count">
            {state.players.length} of {SEATS}
          </span>
        )}
      </div>
      {state.status === 'LOADING' && <LoadingSeats />}
      {state.status === 'LIST_SHOWN' && <Seats players={state.players} me={me} />}
      {state.status === 'LIST_FAILED' && <LoadFailed error={state.error} onRetryTapped={onRetryTapped} />}
    </section>
  )
}

export default PlayerList
