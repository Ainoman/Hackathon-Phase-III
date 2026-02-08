'use client';

import { useEffect, useState } from 'react';
import { useRouter } from 'next/navigation';
import { useSession } from 'better-auth/react';
import { Spinner } from '@/components/ui/spinner';

interface ProtectedRouteProps {
  children: React.ReactNode;
}

export function ProtectedRoute({ children }: ProtectedRouteProps) {
  const router = useRouter();
  const { data: session, isLoading } = useSession();
  const [hasCheckedAuth, setHasCheckedAuth] = useState(false);

  useEffect(() => {
    if (!isLoading) {
      if (!session) {
        // Redirect to sign in if not authenticated
        router.push('/signin');
      } else {
        setHasCheckedAuth(true);
      }
    }
  }, [session, isLoading, router]);

  // Show loading spinner while checking authentication status
  if (isLoading || !hasCheckedAuth) {
    return (
      <div className="flex justify-center items-center h-screen">
        <Spinner size="lg" />
      </div>
    );
  }

  // If user is authenticated, render the protected content
  return <>{children}</>;
}