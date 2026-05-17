---
name: Editorial Modernist
colors:
  surface: '#f9f9f9'
  surface-dim: '#dadada'
  surface-bright: '#f9f9f9'
  surface-container-lowest: '#ffffff'
  surface-container-low: '#f3f3f3'
  surface-container: '#eeeeee'
  surface-container-high: '#e8e8e8'
  surface-container-highest: '#e2e2e2'
  on-surface: '#1a1c1c'
  on-surface-variant: '#424752'
  inverse-surface: '#2f3131'
  inverse-on-surface: '#f1f1f1'
  outline: '#727783'
  outline-variant: '#c2c6d4'
  surface-tint: '#065db7'
  primary: '#00448a'
  on-primary: '#ffffff'
  primary-container: '#005bb5'
  on-primary-container: '#c2d6ff'
  inverse-primary: '#aac7ff'
  secondary: '#5f5e5e'
  on-secondary: '#ffffff'
  secondary-container: '#e2dfde'
  on-secondary-container: '#636262'
  tertiary: '#772f00'
  on-tertiary: '#ffffff'
  tertiary-container: '#9c4101'
  on-tertiary-container: '#ffcbb2'
  error: '#ba1a1a'
  on-error: '#ffffff'
  error-container: '#ffdad6'
  on-error-container: '#93000a'
  primary-fixed: '#d6e3ff'
  primary-fixed-dim: '#aac7ff'
  on-primary-fixed: '#001b3e'
  on-primary-fixed-variant: '#00458d'
  secondary-fixed: '#e5e2e1'
  secondary-fixed-dim: '#c8c6c5'
  on-secondary-fixed: '#1c1b1b'
  on-secondary-fixed-variant: '#474746'
  tertiary-fixed: '#ffdbcb'
  tertiary-fixed-dim: '#ffb692'
  on-tertiary-fixed: '#341100'
  on-tertiary-fixed-variant: '#793100'
  background: '#f9f9f9'
  on-background: '#1a1c1c'
  surface-variant: '#e2e2e2'
typography:
  h1:
    fontFamily: Newsreader
    fontSize: 48px
    fontWeight: '600'
    lineHeight: '1.2'
    letterSpacing: -0.02em
  h2:
    fontFamily: Newsreader
    fontSize: 36px
    fontWeight: '500'
    lineHeight: '1.3'
    letterSpacing: -0.01em
  h3:
    fontFamily: Newsreader
    fontSize: 28px
    fontWeight: '500'
    lineHeight: '1.4'
    letterSpacing: 0em
  body-lg:
    fontFamily: Inter
    fontSize: 20px
    fontWeight: '400'
    lineHeight: '1.7'
    letterSpacing: -0.01em
  body-md:
    fontFamily: Inter
    fontSize: 16px
    fontWeight: '400'
    lineHeight: '1.6'
    letterSpacing: 0em
  label-caps:
    fontFamily: Inter
    fontSize: 12px
    fontWeight: '600'
    lineHeight: '1'
    letterSpacing: 0.05em
  caption:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: '400'
    lineHeight: '1.4'
    letterSpacing: 0em
rounded:
  sm: 0.125rem
  DEFAULT: 0.25rem
  md: 0.375rem
  lg: 0.5rem
  xl: 0.75rem
  full: 9999px
spacing:
  unit: 8px
  container-max: 1200px
  article-max: 720px
  gutter: 24px
  margin-mobile: 16px
  stack-sm: 16px
  stack-md: 32px
  stack-lg: 64px
---

## Brand & Style

This design system is built for a premium blogging experience that prioritizes readability and intellectual authority. The brand personality is sophisticated, calm, and curated, evoking the feeling of a high-end digital broadsheet. It targets professional writers and discerning readers who value content over clutter.

The visual style follows a **Modern Minimalism** approach. It utilizes heavy whitespace to create "breathing room" for long-form text, combined with subtle depth through layered surfaces. The aesthetic is clean and professional, ensuring that the interface never competes with the author's imagery or prose. It aims to evoke a sense of trust, focus, and quiet elegance.

## Colors

The palette is anchored in a neutral, high-contrast spectrum to ensure maximum legibility and a classic editorial feel. 

- **Primary:** A deep Royal Blue serves as the singular vibrant accent. It is used sparingly for primary actions, text links, and active states to guide the user's eye without overwhelming the content.
- **Secondary/Surface:** Deep Charcoals and Rich Blacks are used for headings and primary body text to maintain a strong typographic hierarchy.
- **Neutrals:** A range of soft grays and off-whites are used for backgrounds and subtle borders. The main background is a very soft gray rather than a piercing pure white to reduce eye strain during long reading sessions.
- **Status:** Subtle tints of the primary color are used for soft highlights or "read" indicators.

## Typography

The typography system relies on a classic pairing of a serif for character and a sans-serif for utility.

- **Headlines:** Uses **Newsreader**. This typeface provides a literary, authoritative feel. Tracking is slightly tightened on larger sizes to maintain a cohesive visual block.
- **Body:** Uses **Inter**. Chosen for its exceptional legibility on digital screens. The line height for `body-lg` is intentionally generous (1.7) to facilitate comfortable long-form reading.
- **Labels & UI:** Uses **Inter** in semi-bold weights, often in all-caps for metadata (like categories or read time) to provide a clear distinction from narrative content.

## Layout & Spacing

This design system employs a **fixed grid** approach for content containment. 

- **Global Container:** Centered with a maximum width of 1200px for browsing views.
- **Article Reading View:** The central text column is restricted to a maximum width of 720px to maintain the ideal characters-per-line ratio for readability.
- **Spacing Rhythm:** Based on an 8px base unit. Generous vertical spacing (`stack-lg`) is used between major sections to emphasize the minimalist aesthetic.
- **Margins:** Sufficient breathing room is maintained at the edges of the viewport to ensure the "layered" components don't feel cramped.

## Elevation & Depth

Depth is conveyed through a combination of **Tonal Layers** and **Ambient Shadows**. 

The background is the lowest layer (Neutral Soft Gray). Surfaces, such as cards and navigation bars, sit on the middle layer (Pure White). 

Shadows are used sparingly. They should be extremely diffused (30px to 40px blur) with very low opacity (3-5%) and a slight neutral-cool tint. This creates a "soft lift" rather than a hard drop shadow. Subtle, 1px borders in a slightly darker neutral shade are used alongside shadows to define edges without adding visual weight.

## Shapes

The shape language is restrained and professional. 

A **Soft (0.25rem)** roundedness is the standard for most interactive elements. This prevents the interface from feeling "sharp" or aggressive while avoiding the overly casual nature of fully rounded shapes. Cards and large containers use `rounded-lg` (0.5rem) to provide a gentle containerized feel that complements the soft shadow system.

## Components

- **Cards:** Use a white background, a 1px soft gray border, and a subtle ambient shadow. Images within cards should have a top-only 0.5rem radius. Typography inside cards uses `h3` for titles and `caption` for metadata.
- **Buttons:** Primary buttons are solid Royal Blue with white text. Secondary buttons use a ghost style (1px neutral border) with Royal Blue text. Both use the standard 0.25rem corner radius.
- **Navigation:** A sticky top navigation bar with a backdrop-blur (glassmorphism) effect allows the content to peek through while maintaining legibility. Links use `label-caps` for a structured, clean look.
- **Forms:** Input fields use a subtle light-gray fill and a bottom-border-only focus state to mimic a traditional notepad. Focus states utilize the primary color for the border and a very soft blue outer glow.
- **Progressive Disclosure:** Use "Read More" links with a trailing arrow icon in the primary accent color to encourage exploration without cluttering the feed.