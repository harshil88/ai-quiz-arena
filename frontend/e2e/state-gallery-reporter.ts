import { mkdirSync, rmSync, writeFileSync } from 'node:fs'
import path from 'node:path'
import type { Reporter, TestCase, TestResult } from '@playwright/test/reporter'
import { STATE_ATTACHMENT_PREFIX, STATE_SEPARATOR } from './stateNames.ts'

type Shot = {
  screen: string
  state: string
  test: string
  passed: boolean
  file: string
}

const ESCAPES: Record<string, string> = { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }

function escapeHtml(text: string) {
  return text.replace(/[&<>"']/g, (char) => ESCAPES[char])
}

function groupBy<T>(items: T[], keyOf: (item: T) => string) {
  const groups = new Map<string, T[]>()
  for (const item of items) {
    const key = keyOf(item)
    groups.set(key, [...(groups.get(key) ?? []), item])
  }
  return groups
}

function renderShot(shot: Shot) {
  return `
    <figure class="shot">
      <a href="${shot.file}" target="_blank"><img src="${shot.file}" alt="${escapeHtml(shot.state)}" loading="lazy"></a>
      <figcaption>
        <span class="badge ${shot.passed ? 'pass' : 'fail'}">${shot.passed ? 'passed' : 'failed'}</span>
        <span class="test">${escapeHtml(shot.test)}</span>
      </figcaption>
    </figure>`
}

function renderState(state: string, shots: Shot[]) {
  return `
    <section class="state">
      <h3>${escapeHtml(state)}</h3>
      <div class="shots">${shots.map(renderShot).join('')}</div>
    </section>`
}

function renderScreen(screen: string, shots: Shot[]) {
  const states = [...groupBy(shots, (shot) => shot.state)]
  return `
    <section class="screen">
      <h2>${escapeHtml(screen)}</h2>
      ${states.map(([state, stateShots]) => renderState(state, stateShots)).join('')}
    </section>`
}

function renderGallery(shots: Shot[], passed: number, failed: number) {
  const screens = [...groupBy(shots, (shot) => shot.screen)]
  return `<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>UI states</title>
<style>
  :root { --paper: #FFF6E5; --card: #FFFFFF; --ink: #161616; --muted: #4A4A4A; --pass: #1F7A3A; --fail: #C8102E; }
  * { box-sizing: border-box; }
  body { margin: 0; padding: 32px 16px 64px; background: var(--paper); color: var(--ink); font: 15px/1.4 system-ui, sans-serif; }
  main { max-width: 1200px; margin: 0 auto; }
  h1 { margin: 0 0 4px; font-size: 32px; }
  .summary { margin: 0 0 32px; color: var(--muted); }
  .summary a { color: var(--ink); }
  h2 { margin: 40px 0 12px; font-size: 24px; border-bottom: 2px solid var(--ink); padding-bottom: 6px; }
  h3 { margin: 20px 0 10px; font: 600 14px/1.2 ui-monospace, monospace; letter-spacing: 0.02em; }
  .shots { display: flex; flex-wrap: wrap; gap: 16px; }
  .shot { margin: 0; width: 240px; background: var(--card); border: 2px solid var(--ink); border-radius: 10px; box-shadow: 4px 4px 0 var(--ink); overflow: hidden; }
  .shot img { display: block; width: 100%; border-bottom: 2px solid var(--ink); }
  figcaption { padding: 8px 10px; display: flex; flex-direction: column; gap: 4px; font-size: 13px; }
  .badge { align-self: flex-start; padding: 1px 8px; border-radius: 999px; color: #fff; font-weight: 600; font-size: 12px; }
  .pass { background: var(--pass); }
  .fail { background: var(--fail); }
  .test { color: var(--muted); }
</style>
</head>
<body>
<main>
  <h1>UI states</h1>
  <p class="summary">${passed} passed · ${failed} failed · ${shots.length} state screenshots ·
    <a href="playwright/index.html">full Playwright report</a></p>
  ${screens.map(([screen, screenShots]) => renderScreen(screen, screenShots)).join('')}
</main>
</body>
</html>
`
}

class StateGalleryReporter implements Reporter {
  private readonly outputFolder: string
  private readonly shots: Shot[] = []
  private passed = 0
  private failed = 0

  constructor(options: { outputFolder?: string } = {}) {
    this.outputFolder = path.resolve(options.outputFolder ?? 'ui-report')
  }

  onBegin() {
    rmSync(path.join(this.outputFolder, 'states'), { recursive: true, force: true })
    mkdirSync(path.join(this.outputFolder, 'states'), { recursive: true })
  }

  onTestEnd(test: TestCase, result: TestResult) {
    const passed = result.status === test.expectedStatus
    if (passed) this.passed += 1
    else this.failed += 1

    for (const attachment of result.attachments) {
      if (!attachment.name.startsWith(STATE_ATTACHMENT_PREFIX) || !attachment.body) continue
      const [screen, state] = attachment.name.slice(STATE_ATTACHMENT_PREFIX.length).split(STATE_SEPARATOR)
      const file = `states/${this.shots.length + 1}.png`
      writeFileSync(path.join(this.outputFolder, file), attachment.body)
      this.shots.push({ screen, state, test: test.title, passed, file })
    }
  }

  onEnd() {
    writeFileSync(path.join(this.outputFolder, 'index.html'), renderGallery(this.shots, this.passed, this.failed))
  }

  printsToStdio() {
    return false
  }
}

export default StateGalleryReporter
