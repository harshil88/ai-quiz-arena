import { defineConfig, devices } from '@playwright/test'
import { API_URL, CLIENT_URL, VIEWPORT } from './e2e/urls.ts'

export default defineConfig({
  testDir: './e2e',
  testMatch: '**/*.e2e.ts',
  workers: 1,
  outputDir: './ui-report/test-results',
  snapshotPathTemplate: '{testDir}/__screenshots__/{testFileName}/{arg}{ext}',
  updateSnapshots: 'missing',
  reporter: [
    ['list'],
    ['html', { outputFolder: './ui-report/playwright', open: 'never' }],
    ['./e2e/state-gallery-reporter.ts', { outputFolder: './ui-report' }],
  ],
  use: {
    ...devices['Desktop Chrome'],
    baseURL: CLIENT_URL,
    viewport: VIEWPORT,
    reducedMotion: 'reduce',
    screenshot: 'on',
    video: 'on',
    trace: 'on',
  },
  webServer: [
    {
      command: '.venv/bin/python -m e2e.server',
      cwd: '../backend',
      url: `${API_URL}/players`,
      reuseExistingServer: false,
    },
    {
      command: 'npm run dev -- --host 127.0.0.1 --port 5174 --strictPort',
      url: CLIENT_URL,
      env: { API_URL },
      reuseExistingServer: false,
    },
  ],
})
