/**
 * Suspense Wrapper Component
 * 
 * Provides a consistent suspense boundary with custom fallback.
 * Use this to wrap lazy-loaded components.
 */

import { lazy, Suspense, ReactNode } from 'react';

interface SuspenseWrapperProps {
  children: ReactNode;
  fallback?: ReactNode;
}

export function SuspenseWrapper({ children, fallback = null }: SuspenseWrapperProps) {
  return (
    <Suspense fallback={fallback}>
      {children}
    </Suspense>
  );
}

// Default fallback component
const DefaultFallback = () => (
  <div className="flex items-center justify-center h-full min-h-[400px]">
    <div className="text-center">
      <div className="spinner mb-4 mx-auto" />
      <p className="text-gray-600">Loading...</p>
    </div>
  </div>
);

export default SuspenseWrapper;