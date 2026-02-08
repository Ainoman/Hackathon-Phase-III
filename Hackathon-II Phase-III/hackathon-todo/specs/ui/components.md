# Todo Application - UI Components Spec

## Purpose
Define the reusable UI components for the todo application using React, TypeScript, and Tailwind CSS.

## Component Architecture

### 1. Component Categories
- **UI Components**: Reusable primitive components (buttons, inputs, modals)
- **Auth Components**: Authentication-related components (forms, providers)
- **Task Components**: Task management components (lists, items, forms)
- **Layout Components**: Structural components (navigation, headers, footers)

### 2. Component Hierarchy
```
App
├── Layout
│   ├── Header
│   ├── Navigation
│   └── Footer
├── Auth Components
│   ├── LoginForm
│   ├── SignupForm
│   └── AuthProvider
├── Task Components
│   ├── TaskList
│   ├── TaskItem
│   ├── TaskForm
│   └── TaskFilter
└── UI Components
    ├── Button
    ├── Input
    ├── Modal
    ├── Card
    └── Spinner
```

## UI Components

### 1. Button Component
- **Purpose**: Reusable button with different variants
- **Props**:
  - `variant`: "primary" | "secondary" | "danger" | "outline"
  - `size`: "sm" | "md" | "lg"
  - `loading`: boolean
  - `disabled`: boolean
  - `children`: ReactNode
  - `onClick`: () => void
- **Styling**: Tailwind classes for consistent appearance
- **Accessibility**: Proper aria attributes, keyboard navigation

### 2. Input Component
- **Purpose**: Reusable input field with validation
- **Props**:
  - `label`: string (optional)
  - `placeholder`: string
  - `error`: string (optional)
  - `type`: "text" | "email" | "password" | "number"
  - `value`: string
  - `onChange`: (value: string) => void
- **Features**: Label, placeholder, error display, validation
- **Accessibility**: Associated labels, proper input types

### 3. Modal Component
- **Purpose**: Reusable modal dialog
- **Props**:
  - `isOpen`: boolean
  - `onClose`: () => void
  - `title`: string
  - `children`: ReactNode
- **Features**: Overlay, close button, backdrop click to close
- **Accessibility**: Focus trap, escape to close, ARIA roles

### 4. Card Component
- **Purpose**: Container with consistent styling
- **Props**:
  - `className`: string (optional additional classes)
  - `children`: ReactNode
- **Features**: Shadow, padding, border-radius
- **Variants**: Different styles for different contexts

### 5. Spinner Component
- **Purpose**: Loading indicator
- **Props**:
  - `size`: "sm" | "md" | "lg"
  - `color`: "primary" | "secondary"
- **Features**: Animated loading spinner
- **Accessibility**: ARIA live region for screen readers

## Auth Components

### 1. LoginForm Component
- **Purpose**: User login form
- **Props**: None
- **State**: email, password, loading, error
- **Features**: Form validation, submission handling, error display
- **UI Elements**: Email input, password input, submit button, links to signup

### 2. SignupForm Component
- **Purpose**: User registration form
- **Props**: None
- **State**: email, password, name, loading, error
- **Features**: Form validation, submission handling, error display
- **UI Elements**: Name input, email input, password input, submit button, links to login

### 3. AuthProvider Component
- **Purpose**: Context provider for authentication state
- **Props**: children
- **Context Value**: user, loading, signIn, signOut, signUp
- **Features**: Manage authentication state globally
- **Integration**: Better Auth integration

## Task Components

### 1. TaskList Component
- **Purpose**: Display list of tasks
- **Props**: tasks: Task[]
- **State**: filteredTasks, loading, error
- **Features**: Render multiple TaskItem components
- **Empty State**: Display message when no tasks
- **Loading State**: Display spinner when loading

### 2. TaskItem Component
- **Purpose**: Display individual task with actions
- **Props**: task: Task, onUpdate: (task: Task) => void, onDelete: (taskId: number) => void
- **State**: editing, tempTitle, tempDescription
- **Features**: Completion toggle, edit mode, delete confirmation
- **UI Elements**: Checkbox, title, description, action buttons

### 3. TaskForm Component
- **Purpose**: Create or edit task
- **Props**: task?: Task, onSubmit: (task: Task) => void, onCancel: () => void
- **State**: title, description, completed, error
- **Features**: Form validation, submission handling
- **UI Elements**: Title input, description textarea, completion checkbox

### 4. TaskFilter Component
- **Purpose**: Filter tasks by completion status
- **Props**: activeFilter: "all" | "active" | "completed", onFilterChange: (filter: "all" | "active" | "completed") => void
- **State**: activeFilter
- **Features**: Filter buttons, active state highlighting
- **UI Elements**: All/Active/Completed filter buttons

## Layout Components

### 1. Header Component
- **Purpose**: Application header with navigation
- **Props**: None
- **Features**: Logo, navigation links, user menu
- **Responsive**: Collapsible on mobile

### 2. Navigation Component
- **Purpose**: Main navigation menu
- **Props**: None
- **Features**: Active link highlighting, accessibility
- **Items**: Dashboard, Tasks, Profile, Settings

### 3. Footer Component
- **Purpose**: Application footer
- **Props**: None
- **Content**: Copyright, links, contact information

## Styling Guidelines

### 1. Color Palette
- **Primary**: Blue shades (#3B82F6, #1E40AF, #1E3A8A)
- **Secondary**: Gray shades (#6B7280, #9CA3AF, #D1D5DB)
- **Success**: Green (#10B981)
- **Danger**: Red (#EF4444)
- **Warning**: Yellow (#F59E0B)
- **Background**: White (#FFFFFF), Light gray (#F9FAFB)

### 2. Typography
- **Font Family**: System font stack (Tailwind default)
- **Heading Sizes**: h1: 2rem, h2: 1.5rem, h3: 1.25rem
- **Body Text**: 1rem, line-height 1.5
- **Font Weights**: Normal (400), Semibold (600), Bold (700)

### 3. Spacing
- **Scale**: 0.25rem increments (Tailwind default)
- **Common Spacing**: 1rem (4), 1.5rem (6), 2rem (8)
- **Container Padding**: 1rem on mobile, 2rem on desktop

### 4. Breakpoints
- **Mobile**: <640px
- **Tablet**: 640px - 1023px
- **Desktop**: ≥1024px

## Responsive Design

### 1. Mobile-First Approach
- Start with mobile styles
- Add responsive modifiers for larger screens
- Touch-friendly targets (minimum 44px)

### 2. Responsive Behaviors
- **Navigation**: Collapsible hamburger menu on mobile
- **Forms**: Stack vertically on mobile, side-by-side on desktop
- **Lists**: Single column on mobile, multi-column on desktop
- **Buttons**: Full width on mobile, compact on desktop

## Accessibility

### 1. Keyboard Navigation
- All interactive elements focusable
- Logical tab order
- Visual focus indicators
- Skip links for main content

### 2. Screen Reader Support
- Proper heading hierarchy (h1, h2, h3)
- ARIA labels for icons and controls
- Descriptive alt text for images
- Live regions for dynamic content

### 3. Color Accessibility
- Sufficient contrast ratios (4.5:1 for normal text)
- Color not sole indicator of state
- High contrast mode support

## Performance Considerations

### 1. Component Optimization
- Memoization for expensive renders
- Lazy loading for non-critical components
- Code splitting for large components
- Virtual scrolling for long lists

### 2. Image Optimization
- Use next/image for optimized delivery
- Proper sizing and formats
- Lazy loading for off-screen images

## State Management

### 1. Component State
- Use React useState for local state
- Use React useEffect for side effects
- Custom hooks for reusable logic

### 2. Global State
- Context API for authentication state
- Minimal global state (prefer props)
- Performance considerations for context updates

## Internationalization
- Plan for translation support
- Use semantic markup
- Right-to-left layout support (if needed)

## Testing Guidelines

### 1. Component Testing
- Unit tests for individual components
- Integration tests for component combinations
- Accessibility testing
- Responsive behavior testing

### 2. Visual Regression
- Snapshot testing for component appearance
- Storybook for visual documentation
- Automated visual regression testing