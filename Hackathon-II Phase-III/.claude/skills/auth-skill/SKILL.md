---
name: auth-skill
description: Implement secure authentication systems including signup, signin, password hashing, JWT tokens, and Better Auth integration.
---

# Authentication Skill

## Instructions

1. **User Signup**
   - Validate user input (email, password)
   - Enforce strong password rules
   - Hash passwords before storage
   - Prevent duplicate accounts

2. **User Signin**
   - Verify credentials securely
   - Compare hashed passwords
   - Handle invalid login attempts
   - Return authenticated session or token

3. **Password Security**
   - Use industry-standard hashing (bcrypt, argon2)
   - Never store plaintext passwords
   - Apply salting automatically
   - Support password reset flows

4. **JWT Token Handling**
   - Generate access tokens on signin
   - Sign tokens with secure secrets
   - Set expiration and refresh strategy
   - Verify tokens on protected routes

5. **Better Auth Integration**
   - Configure Better Auth provider
   - Enable email/password authentication
   - Support OAuth (optional)
   - Centralize auth logic via Better Auth APIs

## Best Practices
- Always hash passwords with a slow hashing algorithm
- Store JWT secrets in environment variables
- Use HTTPS for all auth-related requests
- Implement rate limiting on auth endpoints
- Separate authentication from authorization logic
- Rotate secrets and tokens periodically

## Example Structure
```ts
// Signup
const hashedPassword = await bcrypt.hash(password, 10);
await db.user.create({
  email,
  password: hashedPassword,
});

// Signin
const isValid = await bcrypt.compare(password, user.password);
if (!isValid) throw new Error("Invalid credentials");

// JWT
const token = jwt.sign(
  { userId: user.id },
  process.env.JWT_SECRET!,
  { expiresIn: "15m" }
);