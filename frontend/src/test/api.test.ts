import { AxiosError } from 'axios';
import { afterEach, describe, expect, it, vi } from 'vitest';
import apiClient, { analyzeFieldStream } from '../services/api';

const originalAdapter = apiClient.defaults.adapter;

afterEach(() => {
  apiClient.defaults.adapter = originalAdapter;
  vi.restoreAllMocks();
});

describe('analysis request reliability', () => {
  it('does not automatically retry a POST after a network failure', async () => {
    const adapter = vi.fn((config) =>
      Promise.reject(new AxiosError('Network Error', 'ERR_NETWORK', config))
    );
    apiClient.defaults.adapter = adapter;

    await expect(apiClient.post('/analyze/field', new FormData())).rejects.toThrow();
    expect(adapter).toHaveBeenCalledTimes(1);
  });

  it('does not replay a failed stream as a second field analysis', async () => {
    // Mock the axios post to reject — simulates a network failure through apiClient
    const post = vi.spyOn(apiClient, 'post').mockRejectedValue(
      new AxiosError('Network failure', 'ERR_NETWORK')
    );

    await expect(analyzeFieldStream(new FormData())).rejects.toThrow('Network failure');
    // Should only have been called once — no silent retry
    expect(post).toHaveBeenCalledTimes(1);
  });
});
