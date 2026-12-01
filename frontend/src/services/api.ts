// AgriPulse 2.0 API Client with Error Interceptors

import axios, { AxiosInstance, AxiosResponse, AxiosError } from 'axios';
import type { FieldResult, LeafResult, ScanHistoryItem } from '../types';

// ─────────────────────────────────────────────────────────────────────────────
// Configuration
// ─────────────────────────────────────────────────────────────────────────────

const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000';
const API_TIMEOUT = 30000; // 30 seconds

// ─────────────────────────────────────────────────────────────────────────────
// Axios Instance
// ─────────────────────────────────────────────────────────────────────────────

const apiClient: AxiosInstance = axios.create({
  baseURL: API_BASE_URL,
  timeout: API_TIMEOUT,
  headers: {
    'Content-Type': 'application/json',
    'Accept': 'application/json',
  },
});

// ─────────────────────────────────────────────────────────────────────────────
// Request Interceptor
// ─────────────────────────────────────────────────────────────────────────────

apiClient.interceptors.request.use(
  (config) => {
    // Add X-API-Key if available
    const apiKey = localStorage.getItem('apiKey');
    if (apiKey) {
      config.headers['X-API-Key'] = apiKey;
    }

    // Add CSRF token if available
    const csrfToken = sessionStorage.getItem('csrfToken');
    if (csrfToken) {
      config.headers['X-CSRF-Token'] = csrfToken;
    }

    // Add request ID for tracing
    const requestId = sessionStorage.getItem('requestId') || crypto.randomUUID();
    sessionStorage.setItem('requestId', requestId);
    config.headers['X-Request-ID'] = requestId;

    return config;
  },
  (error: AxiosError) => {
    console.error('Request error:', error);
    return Promise.reject(error);
  }
);

// ─────────────────────────────────────────────────────────────────────────────
// Response Interceptor
// ─────────────────────────────────────────────────────────────────────────────

apiClient.interceptors.response.use(
  (response: AxiosResponse) => {
    return response;
  },
  async (error: AxiosError) => {
    const originalRequest = error.config as any;

    // Handle 401 Unauthorized
    if (error.response?.status === 401 && !originalRequest._retry) {
      originalRequest._retry = true;

      // Try to refresh token
      try {
        const refreshToken = localStorage.getItem('refreshToken');
        if (refreshToken) {
          // Refresh logic here
          // const response = await axios.post(`${API_BASE_URL}/refresh`, { refresh_token: refreshToken });
          // localStorage.setItem('accessToken', response.data.access_token);
        }
      } catch {
        // Clear session on auth failure
        localStorage.clear();
        sessionStorage.clear();
        window.location.href = '/';
        return Promise.reject(error);
      }
    }

    // Handle 429 Too Many Requests
    if (error.response?.status === 429) {
      const retryAfter = error.response.headers['retry-after'] || 5;
      await new Promise(resolve => setTimeout(resolve, retryAfter * 1000));
      return apiClient(originalRequest);
    }

    // Handle 503 Service Unavailable
    if (error.response?.status === 503) {
      console.warn('Service temporarily unavailable, retrying...');
      await new Promise(resolve => setTimeout(resolve, 1000));
      return apiClient(originalRequest);
    }

    console.error('API Error:', {
      status: error.response?.status,
      message: error.message,
      data: error.response?.data,
    });

    return Promise.reject(error);
  }
);

// ─────────────────────────────────────────────────────────────────────────────
// API Methods - Leaf Analysis
// ─────────────────────────────────────────────────────────────────────────────

export const analyzeLeaf = async (file: File): Promise<LeafResult> => {
  const formData = new FormData();
  formData.append('file', file);

  const response = await apiClient.post<LeafResult>('/api/v1/analyze/leaf', formData, {
    headers: {
      'Content-Type': 'multipart/form-data',
    },
  });
  return response.data;
};

export const getLeafHistory = async (
  page: number = 1,
  limit: number = 20,
  scanType: string = 'leaf'
): Promise<{ items: ScanHistoryItem[]; total: number }> => {
  const response = await apiClient.get<{
    items: ScanHistoryItem[];
    total: number;
  }>('/api/v1/history', {
    params: { page, limit, scan_type: scanType },
  });
  return response.data;
};

// ─────────────────────────────────────────────────────────────────────────────
// API Methods - Field Analysis
// ─────────────────────────────────────────────────────────────────────────────

export const analyzeField = async (
  file: File,
  plotId?: string
): Promise<FieldResult> => {
  const formData = new FormData();
  formData.append('file', file);
  if (plotId) formData.append('plot_id', plotId);

  const response = await apiClient.post<FieldResult>('/api/v1/analyze/field', formData, {
    headers: {
      'Content-Type': 'multipart/form-data',
    },
  });
  return response.data;
};

export const getFieldHistory = async (
  plotId: string,
  page: number = 1,
  limit: number = 50
): Promise<{ items: ScanResult[]; total: number }> => {
  const response = await apiClient.get<{
    items: ScanResult[];
    total: number;
  }>('/api/v1/history', {
    params: { plot_id: plotId, page, limit },
  });
  return response.data;
};

// ─────────────────────────────────────────────────────────────────────────────
// API Methods - History
// ─────────────────────────────────────────────────────────────────────────────

export const getScanDetail = async (scanId: string): Promise<ScanResult> => {
  const response = await apiClient.get<ScanResult>(`/api/v1/history/${scanId}`);
  return response.data;
};

export const deleteScan = async (scanId: string): Promise<void> => {
  await apiClient.delete(`/api/v1/history/${scanId}`);
};

// ─────────────────────────────────────────────────────────────────────────────
// API Methods - Health & Status
// ─────────────────────────────────────────────────────────────────────────────

export const getHealth = async (): Promise<{ status: string; version: string }> => {
  const response = await apiClient.get<{ status: string; version: string }>('/api/v1/health');
  return response.data;
};

export const getMetrics = async (): Promise<string> => {
  const response = await apiClient.get<string>('/api/v1/metrics', {
    headers: { 'Accept': 'text/plain' },
  });
  return response.data;
};

export const getSystemInfo = async (): Promise<{
  status: string;
  version: string;
  device: string;
  models_loaded: boolean;
}> => {
  const response = await apiClient.get('/api/v1/system/info');
  return response.data;
};

// ─────────────────────────────────────────────────────────────────────────────
// API Methods - Agronomy
// ─────────────────────────────────────────────────────────────────────────────

export const getAgronomicAdvice = async (
  diseaseType: string,
  question: string
): Promise<{ answer: string; evidence: string[] }> => {
  const response = await apiClient.post<{
    answer: string;
    evidence: string[];
  }>('/api/v1/analyze/consult', {
    disease_type: diseaseType,
    question,
  });
  return response.data;
};

export const calculateDosage = async (
  diseaseType: string,
  areaAcres: number
): Promise<{ chemical: string; dosage_g_per_l: number; water_volume_liters: number }> => {
  const response = await apiClient.post<{
    chemical: string;
    dosage_g_per_l: number;
    water_volume_liters: number;
  }>('/api/v1/agronomy/calculate-dosage', {
    disease_type: diseaseType,
    land_area_acres: areaAcres,
  });
  return response.data;
};

// ─────────────────────────────────────────────────────────────────────────────
// API Methods - Environment
// ─────────────────────────────────────────────────────────────────────────────

export const getWeather = async (
  latitude: number,
  longitude: number
): Promise<{
  temperature: number;
  humidity: number;
  precipitation: number;
  wind_speed: number;
}> => {
  const response = await apiClient.get<{
    temperature: number;
    humidity: number;
    precipitation: number;
    wind_speed: number;
  }>('/api/v1/environment/weather', {
    params: { lat: latitude, lon: longitude },
  });
  return response.data;
};

// ─────────────────────────────────────────────────────────────────────────────
// Utility Functions
// ─────────────────────────────────────────────────────────────────────────────

export const generateCsrfToken = (): string => {
  const array = new Uint8Array(32);
  window.crypto.getRandomValues(array);
  const token = Array.from(array, byte => byte.toString(16).padStart(2, '0')).join('');
  sessionStorage.setItem('csrfToken', token);
  return token;
};

export const getCsrfToken = (): string | null => {
  let token = sessionStorage.getItem('csrfToken');
  if (!token) {
    token = generateCsrfToken();
  }
  return token;
};

export const clearSession = (): void => {
  localStorage.clear();
  sessionStorage.clear();
};

export const saveApiKey = (apiKey: string): void => {
  localStorage.setItem('apiKey', apiKey);
};

export const getApiKey = (): string | null => {
  return localStorage.getItem('apiKey');
};

// ─────────────────────────────────────────────────────────────────────────────
// Export Default
// ─────────────────────────────────────────────────────────────────────────────

export default apiClient;

// ─────────────────────────────────────────────────────────────────────────────
// Additional exports used by FieldMapTab / OverviewTab
// ─────────────────────────────────────────────────────────────────────────────

export type FieldStreamProgress = {
  stage: string;
  progress: number;
  percent: number;
  message: string;
};

export type ScanResult = ScanHistoryItem;

/** Alias for analyzeField with an optional progress callback */
export const analyzeFieldStream = async (
  formData: FormData,
  onProgress?: (p: FieldStreamProgress) => void
): Promise<FieldResult> => {
  if (onProgress) onProgress({ stage: 'uploading', progress: 10, percent: 10, message: 'Uploading image...' });
  const file = formData.get('file') as File;
  const plotId = formData.get('plot_id') as string | undefined;
  if (onProgress) onProgress({ stage: 'analyzing', progress: 50, percent: 50, message: 'Analyzing field...' });
  // Let errors propagate — do not catch or retry here
  const result = await analyzeField(file, plotId ?? undefined);
  if (onProgress) onProgress({ stage: 'done', progress: 100, percent: 100, message: 'Complete' });
  return result;
};

export const consultField = async (
  payload: import('../types').FieldConsultPayload
): Promise<import('../types').FieldConsultResponse> => {
  const response = await apiClient.post<import('../types').FieldConsultResponse>(
    '/api/v1/analyze/field-consult',
    payload
  );
  return response.data;
};

export const getAiStatus = async (): Promise<import('../types').AiProviderStatus> => {
  const response = await apiClient.get('/api/v1/ai/status');
  return response.data;
};