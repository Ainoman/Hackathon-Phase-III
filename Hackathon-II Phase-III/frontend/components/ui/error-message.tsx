import { cn } from '@/lib/utils';
import * as React from 'react';

interface ErrorMessageProps {
  message?: string;
  className?: string;
}

const ErrorMessage = ({ message, className }: ErrorMessageProps) => {
  if (!message) return null;

  return (
    <div className={cn('text-sm text-red-600 mt-1', className)}>
      {message}
    </div>
  );
};

export { ErrorMessage };