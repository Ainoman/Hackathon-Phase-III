'use client';

import { useState } from 'react';
import { useSession, signOut } from 'better-auth/react';
import { Button } from '@/components/ui/button';
import { Card } from '@/components/ui/card';

export function Header() {
  const { data: session, isLoading } = useSession();
  const [isMenuOpen, setIsMenuOpen] = useState(false);

  const handleLogout = async () => {
    try {
      await signOut();
      // Redirection will be handled by the API client
    } catch (error) {
      console.error('Logout error:', error);
    }
  };

  const toggleMenu = () => {
    setIsMenuOpen(!isMenuOpen);
  };

  if (isLoading) {
    return null; // Don't show header while loading session
  }

  return (
    <header className="bg-white shadow-sm">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="flex justify-between h-16">
          <div className="flex items-center">
            <h1 className="text-xl font-semibold text-gray-900">Todo App</h1>
          </div>

          <div className="flex items-center">
            {session?.user ? (
              <div className="relative">
                <Button
                  type="button"
                  onClick={toggleMenu}
                  className="flex items-center text-sm rounded-full focus:outline-none"
                >
                  <span className="sr-only">Open user menu</span>
                  <span className="hidden md:inline-block mr-2">
                    {session.user.email?.split('@')[0]}
                  </span>
                  <div className="h-8 w-8 rounded-full bg-indigo-100 flex items-center justify-center">
                    <span className="text-indigo-800 font-medium">
                      {session.user.email?.charAt(0).toUpperCase()}
                    </span>
                  </div>
                </Button>

                {isMenuOpen && (
                  <Card className="absolute right-0 mt-2 w-48 origin-top-right rounded-md shadow-lg py-1 z-50">
                    <div className="px-4 py-2 text-sm text-gray-700">
                      Signed in as <br />
                      <span className="font-medium break-all">{session.user.email}</span>
                    </div>
                    <button
                      onClick={handleLogout}
                      className="block w-full text-left px-4 py-2 text-sm text-gray-700 hover:bg-gray-100 w-full text-left"
                    >
                      Sign out
                    </button>
                  </Card>
                )}
              </div>
            ) : (
              <div className="flex space-x-2">
                {/* For non-authenticated users, we'll show sign in/up links in the main pages */}
              </div>
            )}
          </div>
        </div>
      </div>
    </header>
  );
}