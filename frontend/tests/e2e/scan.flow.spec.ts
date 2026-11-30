import { test, expect } from '@playwright/test';

test.describe('Scan Workflow', () => {
  test.beforeEach(async ({ page }) => {
    await page.goto('/scan');
  });

  test('User can upload and analyze a leaf image', async ({ page }) => {
    await page.setInputFiles('input[type="file"]', 'test-data/leaf.png');
    await page.click('button:has-text("Analyze")');
    
    await expect(page.getByText('Analysis Complete')).toBeVisible();
    await expect(page.getByText('Disease Type')).toBeVisible();
  });

  test('User can view scan history', async ({ page }) => {
    await page.goto('/history');
    await expect(page.getByRole('table')).toBeVisible();
  });

  test('User can switch between leaf and field tabs', async ({ page }) => {
    await page.click('button:has-text("Leaf Scan")');
    await expect(page.locator('.leaf-scan-form')).toBeVisible();
    
    await page.click('button:has-text("Field Analysis")');
    await expect(page.locator('.field-scan-form')).toBeVisible();
  });
});

test.describe('Farmer Mode', () => {
  test('Farmer mode is accessible', async ({ page }) => {
    await page.goto('/');
    await page.click('button:has-text("Farmer Mode")');
    await expect(page.getByText('ರೈತ ಸೇವೆ')).toBeVisible();
  });

  test('Multilingual support works', async ({ page }) => {
    await page.goto('/farmer');
    
    // Check for Kannada language
    await expect(page.getByText(/ Kannada/)).toBeVisible();
    
    // Check for Hindi language
    await expect(page.getByText(/ हिन्दी/)).toBeVisible();
  });
});

test.describe('Responsive Design', () => {
  test('Mobile view works', async ({ page }) => {
    await page.setViewportSize({ width: 375, height: 667 });
    await page.goto('/');
    await expect(page.getByRole('navigation')).toBeVisible();
  });
});