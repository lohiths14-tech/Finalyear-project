# Frontend: React Lazy Loading Configuration
# Add to your main application entry point (e.g., frontend/src/App.tsx or frontend/src/main.tsx)

import { lazy } from 'react';

// Lazy load heavy components
const OverviewTab = lazy(() => import('./components/tabs/OverviewTab'));
const FieldMapTab = lazy(() => import('./components/tabs/FieldMapTab'));
const LeafScanTab = lazy(() => import('./components/tabs/LeafScanTab'));
const SpectralTab = lazy(() => import('./components/tabs/SpectralTab'));
const HistoryTab = lazy(() => import('./components/tabs/HistoryTab'));

// Lazy load heavy pages
const LandingPage = lazy(() => import('./components/landing/LandingPage'));
const AdminPanel = lazy(() => import('./components/admin/AdminPanel'));
const SettingsPage = lazy(() => import('./components/settings/SettingsPage'));

// Lazy load utility components
const WeatherWidget = lazy(() => import('./components/WeatherWidget'));
const HealthSentinel = lazy(() => import('./components/ui/HealthSentinel'));
const QrCodeModal = lazy(() => import('./components/ui/QrCodeModal'));

// Lazy load chart components
const MetricsChart = lazy(() => import('./components/charts/MetricsChart'));
const Heatmap = lazy(() => import('./components/charts/Heatmap'));
const TimelineChart = lazy(() => import('./components/charts/TimelineChart'));

// Lazy load modals
const ScanDetailsModal = lazy(() => import('./components/modals/ScanDetailsModal'));
const ExportModal = lazy(() => import('./components/modals/ExportModal'));
const HelpModal = lazy(() => import('./components/modals/HelpModal'));

// Lazy load services
const apiClient = lazy(() => import('./services/api'));
const authService = lazy(() => import('./services/auth'));

// Lazy load types
import type { LazyLoadOptions } from './types';

// ─────────────────────────────────────────────────────────────────────────────
// Suspense Wrapper
// ─────────────────────────────────────────────────────────────────────────────

interface SuspenseWrapperProps {
  children: React.ReactNode;
  fallback?: React.ReactNode;
}

export function SuspenseWrapper({ children, fallback = null }: SuspenseWrapperProps) {
  return (
    <React.Suspense fallback={fallback}>
      {children}
    </React.Suspense>
  );
}

// ─────────────────────────────────────────────────────────────────────────────
// Preload Helper
// ─────────────────────────────────────────────────────────────────────────────

export function preloadComponent(modulePromise: Promise<any>) {
  modulePromise.then(() => {}).catch(() => {});
}

export function preloadComponents(components: Promise<any>[]) {
  components.forEach(component => {
    component.then(() => {}).catch(() => {});
  });
}

// ─────────────────────────────────────────────────────────────────────────────
// Dynamic Import Helper
// ─────────────────────────────────────────────────────────────────────────────

export async function dynamicImport(modulePath: string) {
  try {
    return await import(modulePath);
  } catch (error) {
    console.error(`Failed to load module ${modulePath}:`, error);
    throw error;
  }
}