import { lazy } from 'react';

// Lazy load tab components
export const OverviewTab = lazy(() => import('./components/tabs/OverviewTab'));
export const FieldMapTab = lazy(() => import('./components/tabs/FieldMapTab'));
export const LeafScanTab = lazy(() => import('./components/tabs/LeafScanTab'));
export const SpectralTab = lazy(() => import('./components/tabs/SpectralTab'));
export const HistoryTab = lazy(() => import('./components/tabs/HistoryTab'));

// Lazy load heavy widgets
export const WeatherWidget = lazy(() => import('./components/WeatherWidget'));

// Preload a component on user intent (e.g. hover)
export function preloadComponent(modulePromise: Promise<unknown>) {
  modulePromise.then(() => {}).catch(() => {});
}
