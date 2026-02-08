'use client';

import { AuthProvider as BetterAuthProvider } from 'better-auth/react';

export function AuthProvider({ children }: { children: React.ReactNode }) {
  return (
    <BetterAuthProvider
      config={{
        baseURL: process.env.NEXT_PUBLIC_BETTER_AUTH_URL || 'http://localhost:3000',
      }}
    >
      {children}
    </BetterAuthProvider>
  );
}