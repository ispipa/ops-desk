import { test, expect } from '@playwright/test';

test.describe('Incidents E2E flow', () => {
  test.beforeEach(async ({ page }) => {
    await page.goto('/incidents');
    await page.waitForSelector('h2:has-text("Incidents")');
  });

  test('loads incidents list and shows empty state when no data', async ({ page }) => {
    await expect(page.locator('h2')).toHaveText('Incidents');
    // The component shows "No incidents found." when list is empty
    await expect(page.locator('.empty-state')).toContainText('No incidents found.');
  });

  test('creates a new incident and it appears in the list', async ({ page }) => {
    // Fill the form
    await page.fill('#title', 'E2E test incident');
    await page.fill('#description', 'Created by Playwright');
    await page.selectOption('#priority', 'high');
    await page.selectOption('#status', 'open');
    await page.fill('#category', 'e2e');

    // Submit
    await page.click('button.btn-primary');

    // Wait for the new incident to appear in the list
    await expect(page.locator('.incident-list li:has-text("E2E test incident")')).toBeVisible();

    // Verify fields are rendered
    await expect(page.locator('.incident-list li:has-text("E2E test incident") .badge.priority-high')).toHaveText('high');
    await expect(page.locator('.incident-list li:has-text("E2E test incident") .badge.status-open')).toHaveText('open');
  });

  test('visual regression: incidents list page', async ({ page }) => {
    // Create one incident first so the list is not empty
    await page.fill('#title', 'Visual test incident');
    await page.selectOption('#priority', 'medium');
    await page.selectOption('#status', 'open');
    await page.click('button.btn-primary');

    await expect(page.locator('.incident-list li:has-text("Visual test incident")')).toBeVisible();

    // Take a full-page screenshot and compare with baseline
    await expect(page).toHaveScreenshot('incidents-list.png', {
      fullPage: true,
      threshold: 0.05, // 5% pixel difference allowed
    });
  });
});
