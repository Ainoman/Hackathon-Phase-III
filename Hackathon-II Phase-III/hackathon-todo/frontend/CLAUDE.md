# Todo Application - Frontend CLAUDE.md

This file serves as the frontend-specific guide for the Todo Full-Stack Web Application.

## Frontend Overview

The frontend is built with:
- Next.js 16+ using App Router
- TypeScript for type safety
- Tailwind CSS for styling
- Better Auth for authentication
- React Server and Client Components

## Directory Structure
```
frontend/
├── app/
│   ├── layout.tsx              # Root layout
│   ├── page.tsx                # Task list page
│   ├── signin/
│   │   └── page.tsx            # Signin page
│   ├── signup/
│   │   └── page.tsx            # Signup page
│   └── globals.css             # Global styles
├── components/
│   ├── ui/                     # Reusable UI components
│   │   ├── Button.tsx
│   │   ├── Input.tsx
│   │   ├── Modal.tsx
│   │   └── Card.tsx
│   ├── auth/                   # Authentication components
│   │   ├── LoginForm.tsx
│   │   ├── SignupForm.tsx
│   │   └── AuthProvider.tsx
│   └── tasks/                  # Task management components
│       ├── TaskList.tsx
│       ├── TaskItem.tsx
│       ├── TaskForm.tsx
│       └── TaskFilter.tsx
├── lib/
│   ├── api.ts                  # API client with JWT
│   ├── auth.ts                 # Better Auth config
│   └── utils.ts                # Utility functions
├── types/
│   └── index.ts                # TypeScript interfaces
├── .env.local.example          # Example environment variables
├── package.json
├── tsconfig.json
└── tailwind.config.ts          # Tailwind configuration
```

## Technology Stack

### Core Technologies
- **Framework**: Next.js 16+ with App Router
- **Language**: TypeScript
- **Styling**: Tailwind CSS
- **Package Manager**: npm/yarn/pnpm

### Authentication
- **Library**: Better Auth
- **Token Storage**: httpOnly cookies
- **JWT Handling**: Automatic inclusion in API requests

### State Management
- **Global State**: React Context API
- **Local State**: React useState, useEffect
- **Client Cache**: React Query/SWR for API caching

## Development Workflow

### 1. Component Development
1. Identify component requirements from specs
2. Create component in appropriate directory
3. Implement with TypeScript interfaces
4. Add Tailwind classes following design system
5. Write unit tests
6. Document component usage

### 2. Page Development
1. Review page layout specs in `specs/ui/pages.md`
2. Create page component in `app/` directory
3. Implement layout with appropriate components
4. Connect to API using lib/api.ts
5. Add loading/error states
6. Test responsive behavior

### 3. Authentication Integration
1. Configure Better Auth following `specs/features/authentication.md`
2. Implement protected route wrapper
3. Create signin/signup pages
4. Add token management
5. Test user isolation

## Key Files and Their Purpose

### 1. App Router Files
- `app/layout.tsx`: Root layout with global providers
- `app/page.tsx`: Main dashboard/task list page
- `app/signin/page.tsx`: Authentication page
- `app/signup/page.tsx`: Registration page

### 2. API Client (`lib/api.ts`)
- Base URL configuration
- JWT token attachment to requests
- Error handling
- Request/response interceptors

### 3. Authentication (`lib/auth.ts`)
- Better Auth client configuration
- JWT token management
- Session handling
- User context provider

### 4. Type Definitions (`types/index.ts`)
- Task interface
- User interface
- API response types
- Component props interfaces

## Component Guidelines

### 1. UI Components (components/ui/)
- Reusable primitives
- Consistent styling with design system
- Accessible by default
- Well-documented props

### 2. Auth Components (components/auth/)
- Authentication forms
- Session management
- User state context
- Protected route wrappers

### 3. Task Components (components/tasks/)
- Task-specific UI elements
- Data fetching and mutation
- User interaction handlers
- Form management

## Styling Guidelines

### 1. Tailwind CSS
- Use utility classes from design system
- Create reusable component classes
- Follow responsive design principles
- Maintain consistent spacing and typography

### 2. Dark Mode Support
- Implement using Tailwind dark: prefix
- Follow WCAG accessibility guidelines
- Test contrast ratios
- Consider user preference

## Performance Optimization

### 1. Code Splitting
- Dynamic imports for non-critical components
- Route-based code splitting
- Component lazy loading

### 2. Image Optimization
- Use Next.js Image component
- Proper sizing and formats
- Lazy loading for off-screen images

### 3. Caching
- React Query for API response caching
- Memoization for expensive computations
- Static generation where appropriate

## Testing Strategy

### 1. Unit Tests
- Component rendering tests
- User interaction tests
- Prop validation tests
- Accessibility tests

### 2. Integration Tests
- API integration tests
- Authentication flow tests
- Form validation tests

## Environment Variables

### Required Variables
- `NEXT_PUBLIC_API_BASE_URL`: Backend API base URL
- `NEXT_PUBLIC_BETTER_AUTH_URL`: Better Auth URL
- `NEXT_PUBLIC_JWT_SECRET`: JWT verification secret (if needed)

### Example `.env.local`
```
NEXT_PUBLIC_API_BASE_URL=http://localhost:8000
NEXT_PUBLIC_BETTER_AUTH_URL=http://localhost:3000
```

## Common Patterns

### 1. Protected Routes
```tsx
const ProtectedRoute = ({ children }: { children: React.ReactNode }) => {
  const { user, isLoading } = useAuth();

  if (isLoading) return <Spinner />;
  if (!user) return <Navigate to="/signin" />;

  return children;
};
```

### 2. API Calls
```tsx
const createTask = async (userId: string, taskData: TaskData) => {
  const response = await apiClient.post(`/api/${userId}/tasks`, taskData);
  return response.data;
};
```

## Error Handling

### 1. Component-Level Errors
- Display user-friendly error messages
- Provide recovery options
- Log errors for debugging
- Graceful degradation

### 2. Network Errors
- Offline-friendly messaging
- Retry mechanisms
- Loading states
- Connection status indicators

## Accessibility

### 1. Keyboard Navigation
- Logical tab order
- Focus management
- Keyboard shortcuts
- Skip links

### 2. Screen Reader Support
- Semantic HTML
- ARIA labels
- Proper heading structure
- Live regions for dynamic content

This guide should help with frontend development following the established patterns and architecture.