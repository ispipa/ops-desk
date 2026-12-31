/** Playwright test configuration for Ops Desk E2E tests. */
import { defineConfig } from '@playwright/test';

export default defineConfig({
  testDir: './qa/e2e',
  fullyParallel: true,
  workers: 4,
  reporter: [
    ['list'],
    ['blob'],
    ['html', { outputFolder: 'playwright-report' }],
  ],
  // Start a dev server before running the tests
  webServer: {
    command: 'npm run start',
    url: 'http://localhost:4200',
    reuseExistingServer: true,
    timeout: 120000,
    // The dev server proxies /api to localhost:8000 (backend)
    // via proxy.conf.json already present in the project.
  },
  use: {
    baseURL: 'http://localhost:4200',
    // Trace file to keep for debugging
    trace: 'on-first-retry',
    // Screenshot only on failure
    screenshot: 'only-on-failure',
  },
});
