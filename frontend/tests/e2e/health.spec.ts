import { test, expect } from '@playwright/test';

test.describe('System Health', () => {
  test('Backend health endpoint works', async ({ request }) => {
    const response = await request.get('/api/v1/health');
    expect(response.ok()).toBeTruthy();
    
    const data = await response.json();
    expect(data.status).toBe('healthy');
    expect(data.version).toBe('2.0.0');
  });

  test('System metrics endpoint works', async ({ request }) => {
    const response = await request.get('/api/v1/metrics');
    expect(response.ok()).toBeTruthy();
    
    const text = await response.text();
    expect(text).toContain('# HELP');
    expect(text).toContain('agripulse');
  });

  test('API docs are accessible', async ({ request }) => {
    const response = await request.get('/api/v1/docs');
    expect(response.ok()).toBeTruthy();
  });
});

test.describe('Error Handling', () => {
  test('Returns 401 for invalid API key', async ({ request }) => {
    const response = await request.get('/api/v1/health', {
      headers: { 'X-API-Key': 'invalid-key' },
    });
    expect(response.status()).toBe(401);
  });

  test('Returns 413 for file too large', async ({ request }) => {
    const response = await request.post('/api/v1/analyze/leaf', {
      data: { file: 'large-file.bin' },
    });
    expect(response.status()).toBe(413);
  });
});

test.describe('Performance', () => {
  test('Response time is acceptable', async ({ request }) => {
    const start = Date.now();
    await request.get('/api/v1/health');
    const duration = Date.now() - start;
    
    expect(duration).toBeLessThan(1000); // Should respond in under 1 second
  });
});