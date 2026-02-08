# Todo Application - Authentication Feature Spec

## Purpose
Define the authentication flow for the todo application including user signup, signin, and logout functionality.

## Functional Requirements

### 1. User Signup
- **Feature**: Allow new users to create an account
- **Input**: Email, password, name (optional)
- **Output**: User account created, JWT token returned
- **Success Criteria**: User can successfully register and receive a valid JWT token
- **Error Cases**:
  - Invalid email format → Return 400 error
  - Password too weak → Return 400 error
  - Email already exists → Return 409 error

### 2. User Signin
- **Feature**: Allow existing users to authenticate
- **Input**: Email, password
- **Output**: JWT token returned if credentials valid
- **Success Criteria**: User can successfully authenticate and receive a valid JWT token
- **Error Cases**:
  - Invalid credentials → Return 401 error
  - Account doesn't exist → Return 401 error

### 3. User Logout
- **Feature**: Allow authenticated users to end their session
- **Input**: Active JWT token
- **Output**: Session invalidated
- **Success Criteria**: User session is terminated and JWT token is invalidated
- **Error Cases**: None (logout should always succeed)

### 4. Session Management
- **Feature**: Maintain user session using JWT tokens
- **Behavior**: Store JWT token in httpOnly cookie for security
- **Token Expiration**: JWT tokens expire after 7 days
- **Success Criteria**: User stays logged in until token expires or manual logout

## Technical Requirements

### 1. Better Auth Configuration
- Use Better Auth with JWT plugin
- Configure JWT signing secret
- Set token expiration to 7 days
- Enable httpOnly cookies for security

### 2. Protected Routes
- All task-related routes require authentication
- Redirect unauthenticated users to signin page
- Verify JWT token on each request to protected endpoints

### 3. User Isolation
- Each user can only access their own tasks
- Backend validates JWT user_id matches URL parameter user_id
- Return 403 error if user tries to access another user's data

## API Contract

### Authentication Endpoints (handled by Better Auth)
- `POST /api/auth/signup` - User registration
- `POST /api/auth/signin` - User authentication
- `POST /api/auth/signout` - User logout

### Protected Endpoint Verification
- All task endpoints require `Authorization: Bearer <JWT>` header
- Backend middleware verifies JWT signature and user identity

## UI Requirements

### 1. Signup Page (`/signup`)
- Email input field
- Password input field
- Name input field (optional)
- Submit button
- Link to signin page
- Form validation errors display

### 2. Signin Page (`/signin`)
- Email input field
- Password input field
- Submit button
- Link to signup page
- Form validation errors display

### 3. Protected Route Wrapper
- Component that wraps protected pages
- Redirects unauthenticated users to signin
- Displays loading state while checking authentication

## Security Considerations
- Use httpOnly cookies to prevent XSS attacks
- Implement proper CSRF protection
- Enforce strong password requirements
- Rate limit authentication attempts
- Validate JWT tokens on each request
- Prevent user ID manipulation in URL parameters