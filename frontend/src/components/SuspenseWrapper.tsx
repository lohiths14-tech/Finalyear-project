/**
 * Suspense Wrapper Component
 * 
 * Provides a consistent suspense boundary with custom fallback.
 * Use this to wrap lazy-loaded components.
 */

import { Suspense, ReactNode } from 'react';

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



export default SuspenseWrapper;