# Todo Application - JWT Security Implementation Spec

## Purpose
Define the security implementation for JWT tokens in the todo application to ensure proper authentication and authorization.

## Security Requirements

### 1. JWT Token Generation
- **Algorithm**: RS256 (RSA Signature with SHA-256)
- **Signing Method**: Private/Public key pair
- **Expiration**: 7 days (604800 seconds)
- **Claims**:
  - `sub`: User ID
  - `iat`: Issued at time
  - `exp`: Expiration time
  - `jti`: Unique token identifier (optional, for revocation)
  - `email`: User email (for validation)
  - `name`: User name (optional)

### 2. Token Storage
- **Frontend**: httpOnly cookies (preferred for security)
- **Fallback**: Secure localStorage with additional protections
- **Cookie Settings**:
  - `HttpOnly`: true
  - `Secure`: true (HTTPS only)
  - `SameSite`: strict
  - `Path`: /

### 3. Token Transmission
- Include JWT in `Authorization: Bearer <TOKEN>` header
- Use HTTPS for all API communications
- Implement CSRF protection for state-changing operations

## Authentication Flow

### 1. Login Process
```
1. User submits credentials to /api/auth/login
2. Better Auth validates credentials
3. Better Auth generates JWT with user claims
4. JWT stored in httpOnly cookie
5. Frontend receives success response
6. Subsequent API requests include JWT automatically
```

### 2. Request Processing
```
1. API request received with Authorization header
2. JWT middleware extracts token from header/cookie
3. Token signature verified against public key
4. Token expiration checked
5. User ID extracted from token
6. User ID compared with URL parameter
7. Request processed if all checks pass
```

## Authorization Mechanism

### 1. User ID Validation
- Extract user_id from JWT token payload
- Compare with user_id in URL parameter
- Return 403 if IDs don't match
- Allow request if IDs match

### 2. Permission Checks
- Verify JWT is properly signed
- Check token hasn't expired
- Validate user exists in database
- Ensure user account is active

## Implementation Details

### 1. JWT Middleware
- Intercept all protected API requests
- Extract JWT from Authorization header or cookie
- Verify token signature and validity
- Attach user info to request context
- Return 401/403 for invalid tokens

### 2. Token Refresh
- Implement refresh token mechanism
- Refresh tokens stored securely in database
- Automatic refresh before token expiration
- Refresh endpoints for manual refresh

### 3. Token Revocation
- Maintain revoked token blacklist
- Support for logout (invalidate current token)
- Blacklist tokens until expiration
- Clean up expired tokens periodically

## Security Measures

### 1. Prevention of Common Attacks
- XSS: Use httpOnly cookies to prevent JavaScript access
- CSRF: Implement double-submit cookie pattern
- Token Replay: Use jti claim and track used tokens
- Brute Force: Rate limit authentication attempts
- Token Tampering: Strong signature verification

### 2. Key Management
- Rotate signing keys periodically
- Store private keys securely (environment variables)
- Use different keys for dev/prod environments
- Implement key versioning for rotation

### 3. Additional Protections
- IP address binding (optional)
- User agent validation (optional)
- Session invalidation on password change
- Monitor for suspicious token usage patterns

## Error Handling

### 1. JWT Validation Errors
- **Invalid Signature (401)**: Token has been tampered with
- **Expired Token (401)**: Token has exceeded expiration time
- **Malformed Token (401)**: Token doesn't follow JWT format
- **Revoked Token (401)**: Token has been manually revoked
- **User Not Found (401)**: User in token doesn't exist

### 2. Authorization Errors
- **User ID Mismatch (403)**: JWT user_id ≠ URL user_id
- **Insufficient Permissions (403)**: User lacks required permissions
- **Account Disabled (401)**: User account has been disabled

## Configuration

### 1. Environment Variables
- `JWT_PUBLIC_KEY`: Public key for signature verification
- `JWT_PRIVATE_KEY`: Private key for token signing
- `JWT_EXPIRATION`: Token expiration time in seconds
- `JWT_ALGORITHM`: Algorithm used for signing (RS256)

### 2. Security Headers
- `X-Frame-Options`: DENY
- `X-Content-Type-Options`: nosniff
- `X-XSS-Protection`: 1; mode=block
- `Strict-Transport-Security`: max-age=31536000

## Compliance

### 1. Standards Compliance
- Follow RFC 7519 (JWT Specification)
- Use industry-standard algorithms (RS256)
- Implement proper key lengths (2048-bit RSA minimum)
- Follow OAuth 2.0 security best practices

### 2. Privacy Considerations
- Minimize PII in JWT payloads
- Encrypt sensitive claims if necessary
- Comply with applicable privacy regulations
- Implement proper data retention policies

## Testing Requirements

### 1. Security Tests
- Verify token signature validation
- Test expired token handling
- Test malformed token rejection
- Test user ID validation logic
- Test token revocation functionality

### 2. Penetration Testing
- Attempt JWT manipulation attacks
- Test cookie security measures
- Verify CSRF protection
- Validate rate limiting effectiveness

## Monitoring & Logging

### 1. Security Events
- Log all authentication attempts
- Track token validation failures
- Monitor for unusual token usage patterns
- Alert on potential security incidents

### 2. Audit Trail
- Record successful authentications
- Track token refresh operations
- Log authorization failures
- Maintain compliance records

## Performance Considerations

### 1. Token Validation
- Cache public keys to avoid repeated file I/O
- Implement efficient token lookup mechanisms
- Minimize overhead of validation process
- Use async operations where appropriate

### 2. Memory Management
- Properly clean up revoked token storage
- Avoid memory leaks in token validation
- Efficient session management
- Garbage collect expired tokens