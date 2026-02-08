# Todo Application - Design System Spec

## Purpose
Define the design system for the todo application including colors, typography, spacing, and component styles.

## Color System

### 1. Primary Colors
- **Primary 50**: #EFF6FF (Lightest shade)
- **Primary 100**: #DBEAFE
- **Primary 200**: #BFDBFE
- **Primary 300**: #93C5FD
- **Primary 400**: #60A5FA
- **Primary 500**: #3B82F6 (Brand primary)
- **Primary 600**: #2563EB (Hover state)
- **Primary 700**: #1D4ED8 (Active state)
- **Primary 800**: #1E40AF (Dark variant)
- **Primary 900**: #1E3A8A (Darkest variant)

### 2. Secondary Colors
- **Secondary 50**: #F9FAFB (Background)
- **Secondary 100**: #F3F4F6
- **Secondary 200**: #E5E7EB
- **Secondary 300**: #D1D5DB
- **Secondary 400**: #9CA3AF
- **Secondary 500**: #6B7280 (Neutral text)
- **Secondary 600**: #4B5563
- **Secondary 700**: #374151
- **Secondary 800**: #1F2937 (Dark text)
- **Secondary 900**: #111827 (Darkest text)

### 3. Status Colors
- **Success 500**: #10B981 (Green for success)
- **Warning 500**: #F59E0B (Yellow for warnings)
- **Danger 500**: #EF4444 (Red for errors)
- **Info 500**: #3B82F6 (Blue for info)

### 4. Color Usage Guidelines
- **Primary**: Brand elements, CTAs, active states
- **Secondary**: Backgrounds, borders, secondary text
- **Success**: Positive actions, success messages
- **Warning**: Caution, warnings, validation
- **Danger**: Error states, destructive actions
- **Info**: Informational content, neutral states

## Typography System

### 1. Font Stack
```css
font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif, 'Apple Color Emoji', 'Segoe UI Emoji', 'Segoe UI Symbol';
```

### 2. Font Sizes
- **Display Large**: 2.5rem (40px) - Major headings
- **Display Medium**: 2rem (32px) - Section headings
- **Display Small**: 1.5rem (24px) - Subsection headings
- **Heading 1**: 1.5rem (24px) - Page titles
- **Heading 2**: 1.25rem (20px) - Section titles
- **Heading 3**: 1.125rem (18px) - Subsection titles
- **Body Large**: 1rem (16px) - Main body text
- **Body Medium**: 0.875rem (14px) - Secondary text
- **Body Small**: 0.75rem (12px) - Captions, helper text
- **Label**: 0.875rem (14px) - Form labels, button text

### 3. Font Weights
- **Regular**: 400 - Default body text
- **Medium**: 500 - Emphasized text
- **Semibold**: 600 - Headings, important text
- **Bold**: 700 - Strong emphasis, CTAs

### 4. Line Heights
- **Display**: 1.2 - For large headings
- **Headings**: 1.3 - For section titles
- **Body Tight**: 1.4 - For dense content
- **Body Standard**: 1.5 - For regular paragraphs
- **Body Loose**: 1.6 - For light reading

### 5. Letter Spacing
- **Normal**: 0 - Default spacing
- **Wide**: 0.025em - For uppercase text
- **Wider**: 0.05em - For display text

## Spacing System

### 1. Spacing Scale (using rem units)
- **Space 0**: 0rem (0px) - No spacing
- **Space 1**: 0.25rem (4px) - Micro adjustments
- **Space 2**: 0.5rem (8px) - Small gutters
- **Space 3**: 0.75rem (12px) - Tight spacing
- **Space 4**: 1rem (16px) - Standard spacing
- **Space 5**: 1.25rem (20px) - Comfortable spacing
- **Space 6**: 1.5rem (24px) - Generous spacing
- **Space 8**: 2rem (32px) - Section dividers
- **Space 10**: 2.5rem (40px) - Large sections
- **Space 12**: 3rem (48px) - Major divisions
- **Space 16**: 4rem (64px) - Page margins
- **Space 20**: 5rem (80px) - Large containers
- **Space 24**: 6rem (96px) - Maximum spacing

### 2. Spacing Usage
- **Space 1-2**: Between icon and text, small elements
- **Space 3-4**: Within components, form elements
- **Space 4-6**: Between components, section padding
- **Space 8-12**: Between major sections
- **Space 16+**: Page-level spacing, hero sections

## Component Styles

### 1. Buttons
- **Primary Button**:
  - Background: Primary 600
  - Text: White
  - Border: none
  - Padding: 0.5rem 1rem
  - Border-radius: 0.375rem
  - Font-weight: 600
  - Hover: Primary 700
  - Active: Primary 800
  - Focus: Ring Primary 300

- **Secondary Button**:
  - Background: Transparent
  - Text: Primary 600
  - Border: 1px solid Primary 300
  - Padding: 0.5rem 1rem
  - Border-radius: 0.375rem
  - Font-weight: 600
  - Hover: Primary 50
  - Active: Primary 100

- **Danger Button**:
  - Background: Danger 600
  - Text: White
  - Border: none
  - Padding: 0.5rem 1rem
  - Border-radius: 0.375rem
  - Font-weight: 600
  - Hover: Danger 700
  - Active: Danger 800

### 2. Input Fields
- **Text Input**:
  - Height: 2.5rem
  - Padding: 0.5rem 0.75rem
  - Border: 1px solid Secondary 300
  - Border-radius: 0.375rem
  - Background: White
  - Focus: Border-color Primary 500, ring Primary 300
  - Disabled: Background Secondary 100, Text Secondary 400

- **Textarea**:
  - Min-height: 8rem
  - Padding: 0.75rem
  - Border: 1px solid Secondary 300
  - Border-radius: 0.375rem
  - Background: White
  - Focus: Border-color Primary 500, ring Primary 300

### 3. Cards
- **Base Card**:
  - Background: White
  - Border: 1px solid Secondary 200
  - Border-radius: 0.5rem
  - Box-shadow: 0 1px 3px 0 rgba(0, 0, 0, 0.1), 0 1px 2px -1px rgba(0, 0, 0, 0.1)
  - Padding: 1.5rem
  - Margin-bottom: 1rem

- **Elevated Card**:
  - Background: White
  - Border: 1px solid Secondary 200
  - Border-radius: 0.5rem
  - Box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1), 0 2px 4px -2px rgba(0, 0, 0, 0.1)
  - Padding: 1.5rem
  - Margin-bottom: 1rem

### 4. Modals
- **Modal Background**:
  - Background: rgba(0, 0, 0, 0.5)
  - Position: Fixed
  - Top: 0
  - Left: 0
  - Width: 100%
  - Height: 100%

- **Modal Content**:
  - Background: White
  - Border-radius: 0.5rem
  - Max-width: 28rem
  - Width: 90%
  - Margin: 5vh auto
  - Box-shadow: 0 25px 50px -12px rgba(0, 0, 0, 0.25)

### 5. Lists
- **Unordered List**:
  - List-style-type: disc
  - Padding-left: 1.5rem
  - Margin-bottom: 1rem

- **Ordered List**:
  - List-style-type: decimal
  - Padding-left: 1.5rem
  - Margin-bottom: 1rem

- **Definition List**:
  - dt: Font-weight 600, Margin-top 1rem
  - dd: Margin-left 1rem, Margin-bottom 0.5rem

## Responsive Design

### 1. Breakpoints
- **Mobile**: 0px - 639px (max-width: 639px)
- **Tablet**: 640px - 767px (min-width: 640px and max-width: 767px)
- **Small Desktop**: 768px - 1023px (min-width: 768px and max-width: 1023px)
- **Large Desktop**: 1024px+ (min-width: 1024px)

### 2. Responsive Spacing
- **Mobile**: Use smaller spacing values
- **Desktop**: Use larger spacing values
- **Fluid Scaling**: Gradual increase between breakpoints

### 3. Component Responsiveness
- **Cards**: Full width on mobile, constrained on desktop
- **Grids**: Single column on mobile, multi-column on desktop
- **Navigation**: Horizontal on desktop, vertical on mobile

## Accessibility

### 1. Color Contrast
- **AA Standard**: 4.5:1 ratio for normal text
- **AAA Standard**: 7:1 ratio for enhanced accessibility
- **Focus States**: Visible focus indicators
- **Active States**: Clear visual feedback

### 2. Typography Accessibility
- **Minimum Size**: 16px for body text
- **Line Height**: Minimum 1.5 for readability
- **Letter Spacing**: Adequate for dyslexia support
- **Font Weight**: Sufficient for low vision users

### 3. Interactive Elements
- **Touch Targets**: Minimum 44px for mobile
- **Keyboard Navigation**: Logical tab order
- **Screen Readers**: Proper ARIA labels
- **Motion Sensitivity**: Respect reduced-motion preferences

## Animation Guidelines

### 1. Motion Principles
- **Subtle**: Animations should enhance, not distract
- **Purposeful**: Serve a functional purpose
- **Quick**: Under 300ms for micro-interactions
- **Smooth**: Ease-in-out timing functions

### 2. Animation Specifications
- **Transitions**: 150ms ease-in-out
- **Animations**: 300ms ease-in-out
- **Delays**: 50ms between sequential animations
- **Transforms**: Use transform and opacity for performance

### 3. Animation Types
- **Hover States**: Subtle color/border changes
- **Focus States**: Visible ring or outline
- **Loading**: Smooth spinners or skeleton screens
- **Transitions**: Page navigation or content updates

## Icons and Visual Elements

### 1. Icon Style
- **Stroke Width**: 2px for 24px icons
- **Corner Radius**: Rounded corners where appropriate
- **Consistency**: Same style across all icons
- **Accessibility**: Decorative icons hidden from screen readers

### 2. Illustrations
- **Style**: Simple, clean, vector-based
- **Color Palette**: Limited to brand colors
- **Consistency**: Same visual language
- **Responsiveness**: Adaptive to screen size

## Implementation

### 1. Tailwind Configuration
```javascript
module.exports = {
  theme: {
    extend: {
      colors: {
        primary: {
          50: '#EFF6FF',
          100: '#DBEAFE',
          // ... continue with all shades
        },
        secondary: {
          50: '#F9FAFB',
          100: '#F3F4F6',
          // ... continue with all shades
        },
      },
      spacing: {
        '1': '0.25rem',
        '2': '0.5rem',
        '3': '0.75rem',
        '4': '1rem',
        // ... continue with all spacing values
      },
    },
  },
};
```

### 2. Component Variants
- Create reusable component variants
- Use consistent naming conventions
- Document component usage
- Maintain design system documentation

This design system provides a comprehensive foundation for consistent UI development across the todo application.