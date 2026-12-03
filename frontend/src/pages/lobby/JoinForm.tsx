import { useState } from 'react'
import type { AddedPlayer } from '../../api/players'
import { initialOf } from './initialOf'
import type { JoinFormState } from './joinFormMachine'

const MAX_TAG_LENGTH = 30

function ButtonLoader() {
  const open = 'M0 0 L6.89 -5.79 A9 9 0 1 0 6.89 5.79 Z'
  const closed = 'M0 0 L8.99 -0.31 A9 9 0 1 0 8.99 0.31 Z'
  const animate = !window.matchMedia?.('(prefers-reduced-motion: reduce)').matches
  return (
    <svg className="button-loader" width="56" height="24" viewBox="0 0 56 24" aria-hidden="true">
      <defs>
        <clipPath id="button-loader-clip">
          <rect x="10" y="0" width="46" height="24" />
        </clipPath>
      </defs>
      <g clipPath="url(#button-loader-clip)">
        <g>
          {[24, 34, 44, 54, 64].map((cx) => (
            <circle key={cx} cx={cx} cy="12" r="2.5" fill="currentColor" />
          ))}
          {animate && (
            <animateTransform
              attributeName="transform"
              type="translate"
              from="0 0"
              to="-10 0"
              dur="0.4s"
              repeatCount="indefinite"
            />
          )}
        </g>
      </g>
      <g transform="translate(10 12)">
        <path fill="currentColor" d={open}>
          {animate && (
            <animate
              attributeName="d"
              dur="0.4s"
              repeatCount="indefinite"
              values={`${open};${closed};${open}`}
            />
          )}
        </path>
      </g>
    </svg>
  )
}

function ErrorIcon() {
  return (
    <svg
      width="16"
      height="16"
      viewBox="0 0 24 24"
      fill="none"
      stroke="currentColor"
      strokeWidth="2.5"
      strokeLinecap="round"
      strokeLinejoin="round"
      aria-hidden="true"
    >
      <circle cx="12" cy="12" r="9" />
      <path d="M12 7.5v5" />
      <path d="M12 16.5h.01" />
    </svg>
  )
}

function JoinedCard({ me }: { me: AddedPlayer }) {
  return (
    <div role="status" className="card joined">
      <span className="joined__initial" aria-hidden="true">
        {initialOf(me.game_tag)}
      </span>
      <div className="joined__text">
        <p className="joined__label">You're in as</p>
        <p className="joined__tag">{me.game_tag}</p>
      </div>
      <span className="chip chip--you joined__you">You</span>
    </div>
  )
}

function StartGameButton() {
  return (
    <button type="button" className="button-primary">
      Start game
    </button>
  )
}

type JoinFormProps = {
  state: JoinFormState
  onJoinClicked: (tag: string) => void
}

function JoinForm({ state, onJoinClicked }: JoinFormProps) {
  const [tag, setTag] = useState('')

  if (state.status === 'JOINED') {
    return (
      <>
        <JoinedCard me={state.me} />
        {state.role === 'HOST' && <StartGameButton />}
      </>
    )
  }

  const joining = state.status === 'JOINING'
  const error = state.status === 'JOINING_FAILED' ? state.error : null
  const count = Array.from(tag).length

  function handleSubmit(e: React.FormEvent) {
    e.preventDefault()
    onJoinClicked(tag)
  }

  return (
    <form className="card join" onSubmit={handleSubmit}>
      <label htmlFor="join-tag" className="join__label">
        Your game tag
      </label>
      <input
        id="join-tag"
        className={error ? 'join__input join__input--error' : 'join__input'}
        type="text"
        autoComplete="off"
        placeholder="e.g. neon_fox"
        value={tag}
        disabled={joining}
        aria-invalid={error ? true : undefined}
        aria-describedby={error ? 'join-tag-error' : undefined}
        onChange={(e) => setTag(e.target.value)}
      />
      <div className="join__help">
        {error ? (
          <p id="join-tag-error" role="alert" className="join__error">
            <ErrorIcon />
            <span>{error.message}</span>
          </p>
        ) : (
          <span>Up to {MAX_TAG_LENGTH} characters</span>
        )}
        <span className="join__count">
          {count}/{MAX_TAG_LENGTH}
        </span>
      </div>
      <button type="submit" className="button-primary" aria-busy={joining} disabled={joining}>
        {joining ? (
          <>
            <ButtonLoader />
            <span>Joining</span>
          </>
        ) : (
          'Join lobby'
        )}
      </button>
    </form>
  )
}

export default JoinForm
