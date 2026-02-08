---
name: frontend-pages-and-components
description: Build responsive frontend pages and reusable UI components with clean layouts and modern styling.
---

# Frontend Pages & Components

## Instructions

1. **Page Structure**
   - Semantic HTML5 layout
   - Header, main, and footer sections
   - Clear content hierarchy

2. **Component Design**
   - Reusable UI components (buttons, cards, navbars)
   - Props-driven or class-based variations
   - Consistent spacing and sizing

3. **Layout System**
   - Flexbox and Grid for alignment
   - Responsive breakpoints
   - Mobile-first design approach

4. **Styling**
   - Modern CSS (Flexbox, Grid, variables)
   - Utility-first or component-scoped styles
   - Consistent color palette and typography

5. **Responsiveness**
   - Fluid layouts
   - Adaptive typography
   - Touch-friendly interactions

## Best Practices
- Use semantic HTML for accessibility
- Keep components small and focused
- Follow a design system or style guide
- Optimize for mobile before desktop
- Avoid inline styles unless necessary

## Example Structure
```html
<main class="page-container">
  <header class="site-header">
    <nav class="navbar">
      <h1 class="logo">Brand</h1>
      <ul class="nav-links">
        <li>Home</li>
        <li>About</li>
        <li>Contact</li>
      </ul>
    </nav>
  </header>

  <section class="content-grid">
    <article class="card">
      <h2>Component Title</h2>
      <p>Reusable component content goes here.</p>
      <button class="primary-button">Action</button>
    </article>
  </section>

  <footer class="site-footer">
    <p>© 2026 Your Company</p>
  </footer>
</main>