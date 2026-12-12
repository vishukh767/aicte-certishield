# Front-End Checklist: All 386 Rules

Source: https://frontendchecklist.io/rules (MIT licensed, created by David Dias).

**How to use with design.md:** every rule below must be satisfied or explicitly marked N/A before a design is considered done. Work in priority order: Critical, then High, then Medium, then Low. Mark each `[ ]` as `[x]` when done.

**Priority legend:** Critical, High, Medium, Low.

| Category | Rules |
|---|---|
| Accessibility | 95 |
| CSS | 32 |
| HTML | 25 |
| i18n | 5 |
| Images | 25 |
| JavaScript | 26 |
| Performance | 44 |
| Privacy | 5 |
| Security | 22 |
| SEO | 94 |
| Testing | 13 |
| **Total** | **386** |

---

# 1. Accessibility (95)

## Animation (5)
- [ ] **Critical** · Prevent seizure-triggering flashing content: Content does not flash more than three times per second.
- [ ] **High** · Respect reduced motion preferences: Animations respect user motion preferences, avoid flashing, and include warnings for excessive motion.
- [ ] **Medium** · Provide alternatives to parallax effects: Parallax scrolling has reduced-motion alternatives or can be disabled.
- [ ] **Medium** · Avoid scrolljacking and custom scroll behavior: Natural scroll behavior is preserved; no custom scroll speeds, directions, or hijacked scroll events.
- [ ] **Low** · Provide instant anchor scroll option: Smooth scrolling on anchor links respects motion preferences or offers an instant alternative.

## ARIA (23)
- [ ] **Critical** · Do not use aria-hidden on the document body: Body must not be aria-hidden, which would hide the whole page from screen readers.
- [ ] **Critical** · Ensure all input fields have accessible names: Screen reader users must know what data each field expects.
- [ ] **High** · Provide accessible names for all interactive elements: Interactive elements have accessible names for clear navigation.
- [ ] **High** · Announce dynamic content with ARIA live regions: Dynamic updates are announced using appropriate live regions.
- [ ] **High** · Ensure ARIA roles contain required child roles: Roles that require children must contain them or the widget structure breaks.
- [ ] **High** · Ensure ARIA attributes are valid: All ARIA attributes exist in the WAI-ARIA specification.
- [ ] **High** · Use unique IDs for ARIA references: IDs referenced by ARIA attributes must be unique.
- [ ] **Medium** · Use only allowed ARIA attributes for each role: Attributes must be allowed on their elements for valid accessibility trees.
- [ ] **Medium** · Provide accessible names for ARIA command elements: Buttons and links acting as commands have accessible names.
- [ ] **Medium** · Avoid using deprecated ARIA roles: No deprecated or abstract ARIA roles.
- [ ] **Medium** · Ensure dialogs have an accessible name: Dialog elements have accessible names to orient screen reader users.
- [ ] **Medium** · Remove focusable elements from aria-hidden containers: Avoid "ghost" focus.
- [ ] **Medium** · Provide accessible names for meter elements: Gives context for measurements.
- [ ] **Medium** · Provide accessible names for progress bars: progressbar elements have accessible names.
- [ ] **Medium** · Include required ARIA attributes for roles: Elements have the attributes their roles require.
- [ ] **Medium** · Ensure ARIA roles are contained by required parent roles: Roles needing a parent role have it.
- [ ] **Medium** · Use valid ARIA role values: Only valid role values.
- [ ] **Medium** · Avoid focusable descendants in role="text" elements: role="text" elements have no focusable descendants.
- [ ] **Medium** · Provide accessible names for toggle fields: Checkbox, radio, and switch have accessible names.
- [ ] **Medium** · Provide accessible names for tooltips: Tooltip elements have accessible names.
- [ ] **Medium** · Provide accessible names for tree items: Every role="treeitem" has a descriptive accessible name.
- [ ] **Medium** · Use valid values for ARIA attributes: Attribute values are valid.
- [ ] **Medium** · Hide decorative elements from assistive technology: Decorative images and visuals use aria-hidden or empty alt.

## Components (6)
- [ ] **High** · Make modal dialogs keyboard accessible: Proper focus trapping, ARIA attributes, and keyboard dismissal.
- [ ] **High** · Make notifications accessible: Toasts and alerts are announced via live regions and appropriate roles.
- [ ] **Medium** · Create accessible tooltips: Usable by keyboard and screen readers with proper ARIA and focus handling.
- [ ] **Medium** · Make accordions keyboard navigable: Proper ARIA attributes and keyboard interactions.
- [ ] **Medium** · Make carousels accessible: Pause controls, keyboard navigation, and proper ARIA.
- [ ] **Medium** · Make tabs keyboard navigable: Implements the ARIA tabs pattern with roles, states, and keyboard navigation.

## Content (5)
- [ ] **High** · Use descriptive link text: Link text describes destination or purpose without relying on surrounding context.
- [ ] **High** · Avoid sensory-only instructions: Do not rely solely on color, shape, size, location, or sound.
- [ ] **Medium** · Fix empty and broken links: All links contain accessible text and lead to working destinations.
- [ ] **Medium** · Use inclusive language: Non-discriminatory language that welcomes all users.
- [ ] **Medium** · Write in plain language: Clear, simple language for users with cognitive disabilities and non-native speakers.

## Document Structure (16)
- [ ] **Critical** · Use logical heading hierarchy: Sequential h1 to h6 reflecting content hierarchy, no skipped levels. (Accessibility, HTML, SEO)
- [ ] **High** · Ensure content remains usable without CSS: Structure, instructions, and primary tasks stay understandable when author CSS is disabled or replaced.
- [ ] **High** · Use unique IDs for active elements: All focusable or active elements have a unique ID.
- [ ] **High** · Use navigation landmark regions: nav elements with ARIA labels to distinguish multiple navigation regions.
- [ ] **Medium** · Use semantic table markup for screen readers: Headers, captions, and scope attributes.
- [ ] **Medium** · Use correct definition list structure: dl contains only valid dt and dd elements.
- [ ] **Medium** · Wrap definition items in a definition list: dt and dd must be inside a dl.
- [ ] **Medium** · Ensure headings contain text: All h1-h6 have visible, descriptive content.
- [ ] **Medium** · Maintain logical heading order: Sequential, hierarchical heading levels.
- [ ] **Medium** · Use correct list structure: ul and ol contain only li elements.
- [ ] **Medium** · Place list items within list containers: li must be a direct child of ul, ol, or menu.
- [ ] **Medium** · Use semantic list elements: Related items use ul, ol, or dl so screen readers announce list context and count.
- [ ] **Medium** · Ensure tables have unique accessible names: Data tables have unique accessible names.
- [ ] **Medium** · Define proper table headers: Data tables have proper headers.
- [ ] **Medium** · Link table cells to headers using IDs: td headers attribute references valid th ids.
- [ ] **Medium** · Ensure table headers associate with data cells: Every header has associated data cells.

## Forms (8)
- [ ] **Critical** · Associate labels with form controls: Inputs have programmatically associated labels.
- [ ] **Critical** · Provide alt text for image buttons: input type="image" has a descriptive alt.
- [ ] **High** · Provide accessible authentication methods: Avoid unnecessary cognitive tests; support password managers, paste, OTP autofill, and passkeys.
- [ ] **High** · Avoid redundant entry in the same process: Info given earlier in a multi-step flow is auto-populated or selectable.
- [ ] **Medium** · Use a single label for each form field: Exactly one associated label per field.
- [ ] **Medium** · Align visible labels with accessible names: Accessible name contains the visible label text.
- [ ] **Medium** · Allow pasting into form inputs: Users can paste into fields.
- [ ] **Medium** · Provide accessible names for select elements: Every select has a label or accessible name.

## Interaction (3)
- [ ] **Critical** · Provide accessible names for buttons: All buttons have a discernible, descriptive accessible name.
- [ ] **High** · Prevent data loss from session timeouts: Warn before expiry, allow extension, and let users resume without losing entered data.
- [ ] **Medium** · Make drag and drop accessible: Keyboard alternatives and proper ARIA attributes.

## Keyboard (7)
- [ ] **Critical** · Enable keyboard navigation for all elements: All interactive elements reachable by keyboard, logical focus order, hidden elements excluded from tab sequence.
- [ ] **High** · Manage focus during dynamic interactions: Programmatic focus management for modals, page transitions, and content updates.
- [ ] **High** · Keep focused elements unobscured: Sticky headers, footers, banners, and overlays must not fully hide the focused element.
- [ ] **High** · Ensure logical focus order: Tab order follows visual layout and reading sequence.
- [ ] **High** · Include a skip navigation link: Lets keyboard users bypass repetitive content.
- [ ] **Medium** · Implement "Skip to Content" links: Bypass mechanism for keyboard navigation.
- [ ] **Low** · Avoid autofocus on form fields: autofocus can disorient screen reader users.

## Media (3)
- [ ] **High** · Avoid autoplaying media: No autoplay, or immediate pause/stop controls.
- [ ] **High** · Provide captions for video content: Synchronized captions for prerecorded video; real-time captions for live (WCAG 1.2.2, 1.2.4).
- [ ] **Medium** · Provide audio descriptions for video: Narrate important visual content for blind users.

## Navigation (1)
- [ ] **Medium** · Keep repeated help mechanisms in a consistent location: Help and support stay in the same relative order across pages in a flow.

## Screen Readers (1)
- [ ] **High** · Test with screen readers: Test with real software (NVDA, JAWS, VoiceOver, TalkBack) for announcements, focus order, and widget behavior.

## Visual (17)
- [ ] **Critical** · Support content reflow at 400% zoom: No horizontal scrolling or loss of functionality.
- [ ] **High** · Meet minimum color contrast ratios: Sufficient text/background contrast for low vision and color blindness.
- [ ] **High** · Support both portrait and landscape orientation: Unless a specific orientation is essential.
- [ ] **High** · Support text resizing to 200%: No loss of content or functionality using browser settings.
- [ ] **Medium** · Ensure accesskey values are unique: Avoid shortcut conflicts.
- [ ] **Medium** · Provide titles for iframes and frames: iframes and frames have a title attribute.
- [ ] **Medium** · Match lang and xml:lang attributes: Identical values on the html element.
- [ ] **Medium** · Ensure identical links have consistent destinations: Same link text means same destination, or distinguishable.
- [ ] **Medium** · Use exactly one main landmark: One and only one main per page.
- [ ] **Medium** · Use landmark regions correctly: main, nav, footer help navigation.
- [ ] **Medium** · Make links in text blocks visually distinguishable: Distinguishable by more than color alone.
- [ ] **Medium** · Avoid meta refresh redirects: They disorient users.
- [ ] **Medium** · Provide alternative text for objects: object elements contain alternative content.
- [ ] **Medium** · Use appropriate tabindex values: No inappropriate tabindex.
- [ ] **Medium** · Provide sufficient touch target size: Large enough for users with motor impairments.
- [ ] **Low** · Avoid redundant image alternative text: No words like "image" or "photo" in alt.
- [ ] **Low** · Avoid images of text: Use real text, except logos or when presentation is essential.

---

# 2. CSS (32)

## Animation (1)
- [ ] **Low** · Use the View Transitions API for smooth page and component transitions: Native cross-fade or custom animations between states without JS animation libraries.

## Best Practices (8)
- [ ] **High** · Avoid embedded and inline CSS: Except critical CSS and performance optimization.
- [ ] **High** · Keep CSS specificity low and flat: Avoid ID selectors and deep nesting so styles override cleanly without !important.
- [ ] **Medium** · Include a print stylesheet: Provided and optimized for printed pages.
- [ ] **Medium** · Use consistent CSS naming conventions: BEM, CUBE CSS, or a team-agreed pattern.
- [ ] **Medium** · Use a CSS reset or normalize stylesheet: Consistent styling across browsers.
- [ ] **Medium** · Lint CSS and SCSS files: Stylelint to detect errors and enforce standards.
- [ ] **Low** · Use @layer to manage CSS cascade order explicitly: Predictable specificity control, no !important fights.
- [ ] **Low** · Use :has() to style parent elements based on their descendants: Replaces JS DOM manipulation for many styling cases.

## Design Tokens (4)
- [ ] **High** · Use CSS custom properties for design tokens: Colors, spacing, and typography on :root for theming, dynamic updates, and dark mode.
- [ ] **Medium** · Support dark mode with prefers-color-scheme: Media query plus custom properties so the site adapts to system preference.
- [ ] **Low** · Use oklch() and oklab() for perceptually uniform colour palettes: Equal numeric steps give equal perceived lightness changes.
- [ ] **Low** · Register CSS custom properties with @property: Type, initial value, and inheritance control; enables animating custom properties.

## Keyboard (1)
- [ ] **High** · Provide visible custom focus indicators: Clearly visible focus on all interactive elements; never remove the default outline without a better alternative.

## Layout (4)
- [ ] **Medium** · Use CSS Grid for two-dimensional layouts: Page layouts, card grids, complex arrangements.
- [ ] **Medium** · Apply Flexbox best practices: One-dimensional layouts; avoid overusing flex:1, ignoring min-width:0, and misunderstanding flex-basis.
- [ ] **Medium** · Use CSS logical properties for i18n and RTL support: margin-inline, padding-block, border-inline-start instead of physical properties.
- [ ] **Low** · Use CSS subgrid to align nested grid items to parent tracks: Solves card-content alignment without JS height matching.

## Loading (3)
- [ ] **High** · Inline critical CSS for faster rendering: Above-the-fold CSS inlined in the head.
- [ ] **High** · Load CSS without blocking render: Non-critical CSS loaded asynchronously.
- [ ] **Medium** · Order CSS files correctly: CSS before JavaScript to prevent render blocking.

## Optimization (3)
- [ ] **High** · Minify all CSS files: Smaller files, faster loads.
- [ ] **High** · Remove unused CSS rules: Reduce bundle size.
- [ ] **Medium** · Optimize web font formats: WOFF2/WOFF with fallbacks and loading strategies.

## Performance (2)
- [ ] **High** · Use transform and opacity for animations: Compositor-friendly at 60fps; avoid top, left, width, height.
- [ ] **Medium** · Use CSS containment to limit repaint scope: The contain property on independent components.

## Responsive (6)
- [ ] **High** · Do not disable pinch zoom: No user-scalable=no or maximum-scale=1 (WCAG 1.4.4).
- [ ] **High** · Use relative units for responsive layouts: rem, em, %, vw, vh, clamp() instead of fixed px.
- [ ] **Medium** · Use container queries for component-level responsiveness: Components respond to their container, not the viewport.
- [ ] **Medium** · Use readable font sizes on mobile: Readable without zooming; relative units respect user preferences.
- [ ] **Medium** · Prevent horizontal scrolling: No horizontal scroll at standard viewport widths.
- [ ] **Medium** · Avoid intrusive interstitials: Full-screen pop-ups, overlays, and cookie banners blocking content on mobile are a ranking penalty and accessibility barrier.

---

# 3. HTML (25)

## Best Practices (2)
- [ ] **High** · Validate HTML against W3C standards: Cross-browser compatibility.
- [ ] **Medium** · Remove comments and debug code in production: Strip unnecessary code and debug elements before deploying.

## Components (2)
- [ ] **Medium** · Make custom elements and Web Components accessible: ARIA reflection via ElementInternals, keyboard interaction, and form association.
- [ ] **Medium** · Provide noscript fallback content: Fallback for users with JavaScript disabled.

## Document Structure (4)
- [ ] **Critical** · Use the HTML5 doctype: First line of every document to trigger standards mode.
- [ ] **High** · Ensure all IDs are unique: No duplicate IDs.
- [ ] **Medium** · Create a custom 404 error page: Helpful navigation options for lost users.
- [ ] **Medium** · Set text direction for RTL languages: Use the dir attribute for RTL or mixed content.

## Forms (4)
- [ ] **High** · Validate forms accessibly: Clear validation feedback, accessible error messages, proper ARIA.
- [ ] **High** · Use semantic input type attributes: Correct type triggers the right mobile keyboard, browser validation, and autofill.
- [ ] **Medium** · Make file uploads accessible: Proper labels, file type restrictions, progress feedback.
- [ ] **Medium** · Make search inputs accessible: Proper input type, label, role, and autocomplete suggestions.

## Media (2)
- [ ] **High** · Make videos accessible with captions: Captions, audio descriptions, transcripts, pause controls, no autoplay.
- [ ] **Medium** · Add thumbnail images to videos: Use the poster attribute on video elements.

## Meta (4)
- [ ] **Critical** · Declare UTF-8 character encoding: charset declared as the first element in head.
- [ ] **Critical** · Set the responsive viewport meta tag: Declared correctly for responsive design.
- [ ] **High** · Set the page lang attribute: Valid BCP 47 code on html.
- [ ] **Medium** · Implement favicons for all devices: Formats for browsers, devices, and PWA support.

## Navigation (2)
- [ ] **Medium** · Implement accessible breadcrumb navigation: Semantic markup and ARIA attributes.
- [ ] **Medium** · Make pagination accessible: ARIA labels, keyboard navigation, current page indication.

## Performance (1)
- [ ] **High** · Load scripts with defer, async, or type=module: Prevent blocking HTML parsing.

## Security (1)
- [ ] **High** · Add Subresource Integrity to external scripts: SRI hashes on CDN scripts and stylesheets.

## Semantics (1)
- [ ] **High** · Use semantic HTML elements: header, section, footer, main, article, aside, etc. used appropriately.

## Setup (2)
- [ ] **Medium** · Link a Web App Manifest for installability: manifest.json linked from head for PWA features.
- [ ] **Low** · Meet PWA installability criteria: Valid manifest, registered service worker, HTTPS, maskable icons.

---

# 4. i18n (5)

## Numbers (1)
- [ ] **Medium** · Use Intl APIs for currency, number, and date formatting: Intl.NumberFormat and Intl.DateTimeFormat instead of manual string manipulation.

## Pluralization (1)
- [ ] **Medium** · Handle plural forms with Intl.PluralRules or ICU MessageFormat: Correct plural category for every language.

## Text (3)
- [ ] **Medium** · Add hreflang tags for multilingual sites: Indicate language and regional variations. (i18n, SEO)
- [ ] **Medium** · Design UI components to accommodate text expansion from translation: Flexible sizing; translations can be 30-50% longer than English.
- [ ] **Low** · Use locale-neutral images and provide cultural overrides when needed: Culture-neutral icons and illustrations; locale-specific variants only when meaning differs.

---

# 5. Images (25)

## Accessibility (2)
- [ ] **Critical** · Provide meaningful alt text for images: Informative images get descriptive alt; decorative images use alt="".
- [ ] **Medium** · Use figure and figcaption for image captions: Semantic association between image and caption.

## Formats (5)
- [ ] **High** · Use modern image formats (WebP, AVIF): Instead of legacy JPEG/PNG where supported.
- [ ] **High** · Use picture with an img fallback: Every picture has an img fallback as its last child.
- [ ] **High** · Use WebP format with fallbacks: Fallbacks for older browsers.
- [ ] **Medium** · Use AVIF format for modern browsers: Superior compression with proper fallbacks.
- [ ] **Low** · Use progressive JPEG encoding: Better perceived loading performance.

## Loading (1)
- [ ] **High** · Prioritize loading critical images: Hero and above-the-fold images preloaded with high fetch priority for LCP.

## Optimization (10)
- [ ] **High** · Fix broken images: No 404s or broken-image icons.
- [ ] **High** · Serve images from a CDN: Automatic optimization, resizing, and format conversion.
- [ ] **High** · Compress images without quality loss: Reduce file sizes.
- [ ] **High** · Optimize all images for web: Appropriate formats, compression, and modern techniques.
- [ ] **High** · Optimise images for faster loading: Compressed and metadata-stripped before deployment.
- [ ] **Medium** · Manage inline SVG size and complexity: Extract large or complex inline SVGs to files or components.
- [ ] **Medium** · Optimize SVG files: Use SVGO to remove metadata and reduce size.
- [ ] **Low** · Handle image loading errors gracefully: Fallback images or placeholders.
- [ ] **Low** · Use descriptive image filenames: Lowercase, hyphen-separated, meaningful words.
- [ ] **Low** · Use image sprites where appropriate: Sprites or SVG for small images and icons.

## Performance (5)
- [ ] **High** · Set explicit width and height on images: Reserve space and prevent layout shift.
- [ ] **High** · Keep image file sizes within recommended limits: Avoid wasted bandwidth, especially on mobile.
- [ ] **High** · Lazy load offscreen images: loading="lazy" for images below the viewport.
- [ ] **High** · Serve images at the correct display size: No 2000px images in 400px containers.
- [ ] **High** · Use srcset for responsive images: Multiple resolution variants for images wider than 100px.

## Responsive (2)
- [ ] **High** · Implement responsive images with srcset: srcset and sizes for responsive delivery.
- [ ] **Medium** · Support high-DPI retina displays: 2x and 3x images.

---

# 6. JavaScript (26)

## Async (1)
- [ ] **Medium** · Use scheduler.yield() to keep the main thread responsive during long tasks: Break up tasks over 50 ms so input is never blocked.

## Best Practices (6)
- [ ] **High** · Implement proper error handling: try-catch and error boundaries for async operations and UI components.
- [ ] **High** · Avoid inline JavaScript: Keep JS in external files for caching and maintainability.
- [ ] **High** · Enable TypeScript strict mode in tsconfig.json: "strict": true.
- [ ] **Medium** · Remove console statements in production: Remove or disable console.log, console.debug, etc.
- [ ] **Medium** · Lint JavaScript code: ESLint.
- [ ] **Medium** · Write internationalisation-friendly translation strings: ICU message patterns, not string concatenation; handle plurals, gender, interpolation.

## Events (1)
- [ ] **Medium** · Use event delegation for dynamic content: Listeners on stable parents.

## Modules (2)
- [ ] **High** · Use ES modules (import/export): Instead of CommonJS require().
- [ ] **Low** · Use import type for type-only imports: Erased at compile time.

## Optimization (2)
- [ ] **High** · Debounce and throttle event handlers: For scroll, resize, and input.
- [ ] **High** · Minify all JavaScript files: Reduce size.

## Patterns (3)
- [ ] **High** · Validate external data at runtime with a schema library: Zod or Valibot for API responses, form inputs, localStorage, env variables.
- [ ] **Medium** · Prefer immutable data patterns: Spread, Object.assign, and non-mutating array methods.
- [ ] **Medium** · Use modern array and object methods: map, filter, reduce, find, flatMap, Object.entries, Object.fromEntries, structuredClone.

## Performance (3)
- [ ] **High** · Split large JavaScript bundles: Dynamic imports and route-based code splitting.
- [ ] **High** · Minimize costly DOM read/write operations: Batch reads and writes to avoid layout thrashing.
- [ ] **High** · Prevent common memory leak patterns: Forgotten listeners, retained DOM references, closures holding large objects, uncleared timers.

## Quality (4)
- [ ] **Medium** · Parse JSON safely with error handling: Wrap JSON.parse() in try/catch and validate structure.
- [ ] **Medium** · Avoid the any type: Use unknown, generics, or type guards.
- [ ] **Medium** · Enable noUncheckedIndexedAccess to catch out-of-bounds array bugs: Index access returns T | undefined.
- [ ] **Medium** · Avoid implicit type coercion: Use ===, explicit conversion, and Number/String/Boolean constructors.

## Security (2)
- [ ] **Critical** · Never use eval() or unsafe dynamic code execution: Avoid eval(), new Function(), string-argument setTimeout/setInterval, and innerHTML with untrusted content.
- [ ] **High** · Handle cross-origin requests securely: Correct CORS, validate postMessage origins, understand Same-Origin Policy.

## Storage (1)
- [ ] **Medium** · Use Web Storage API safely: Proper serialization, error handling, and quota awareness.

## Variables (1)
- [ ] **High** · Prefer const and let over var: Block-scoped declarations.

---

# 7. Performance (44)

## Assets (6)
- [ ] **High** · Enable text-based compression: Gzip or Brotli for HTML, CSS, JS.
- [ ] **High** · Minimize HTTP requests: Combine files, sprites, HTTP/2.
- [ ] **High** · Keep page weight under 1500KB: Ideally under 500KB.
- [ ] **High** · Optimize and compress web videos: Compressed, resized per device, efficient codecs (H.264, HEVC, VP9/AV1).
- [ ] **Medium** · Optimize CSS file size: Small files, no unused styles.
- [ ] **Medium** · Optimize JavaScript bundle size: Stay within recommended size limits.

## Caching (2)
- [ ] **High** · Enable browser caching: Cache-Control and ETag configured for static resources.
- [ ] **High** · Use a content delivery network: Static assets served from a CDN.

## Loading (11)
- [ ] **High** · Load non-critical code on user interaction: Defer JS modules, widgets, third-party code until click, focus, hover, etc.
- [ ] **High** · Load non-critical code when content approaches the viewport: Viewport-aware loading for components and embeds.
- [ ] **High** · Implement lazy loading for offscreen content: Images and heavy resources below the fold.
- [ ] **High** · Show loading indicators: Feedback during async operations.
- [ ] **High** · Use resource hints for faster loading: preload, prefetch, preconnect.
- [ ] **High** · Optimize third-party script loading: Load asynchronously.
- [ ] **Medium** · Use fetchpriority to hint resource loading priority: On critical images, scripts, and preload links.
- [ ] **Medium** · Disable lazy loading for above-the-fold content: Improves LCP.
- [ ] **Medium** · Register a service worker for caching and offline support: Cache critical assets, enable offline functionality.
- [ ] **Low** · Provide an offline fallback page: Custom page instead of the browser error screen.
- [ ] **Low** · Use the Speculation Rules API to prefetch and prerender navigations: Near-instant navigation.

## Metrics (17)
- [ ] **High** · Analyze performance with WebPageTest: Identify loading bottlenecks.
- [ ] **High** · Implement Google Consent Mode v2: Adjust Google Tag behavior based on consent.
- [ ] **High** · Minimize critical request chains: Reduce depth of dependent resource requests blocking render.
- [ ] **High** · Optimize web font loading: Efficient formats and strategies to prevent layout shifts and invisible text.
- [ ] **High** · Enable HTTP/2 or HTTP/3: Multiplexing and lower latency.
- [ ] **Medium** · Convert animated GIFs to video: MP4 or WebM.
- [ ] **Medium** · Perform browser-based performance audits: Full-browser runtime metrics and layout shifts.
- [ ] **Medium** · Reduce DOM size and complexity: Small, shallow DOM.
- [ ] **Medium** · Remove duplicate JavaScript libraries: Reduce bundle size and version conflicts.
- [ ] **Medium** · Optimize Google Tag Manager implementation: Minimize load and main-thread impact.
- [ ] **Medium** · Use secure and up-to-date JS libraries: No known vulnerabilities.
- [ ] **Medium** · Avoid JavaScript-based redirects: Reduce latency.
- [ ] **Medium** · Avoid serving legacy JavaScript to modern browsers: No ES5 polyfills or legacy code bloat.
- [ ] **Medium** · Use preconnect for critical third-party origins: Reduce connection latency.
- [ ] **Medium** · Eliminate render-blocking resources: No render-blocking CSS or JS.
- [ ] **Medium** · Provide source maps for production debugging: Available and configured.
- [ ] **Medium** · Reduce Time to First Byte (TTFB): Fast server response.

## Navigation (1)
- [ ] **High** · Optimize pages for back/forward cache: Avoid unload listeners and bfcache blockers; restore state correctly.

## Rendering (2)
- [ ] **High** · Virtualize long lists and tables: Render only the visible subset.
- [ ] **Medium** · Stream HTML to the browser before the full response is ready: Chunked transfer or renderToPipeableStream to improve TTFB and FCP.

## Web Vitals (5)
- [ ] **Critical** · Optimize largest contentful paint: LCP within 2.5 seconds.
- [ ] **High** · Minimize cumulative layout shift: CLS below 0.1.
- [ ] **High** · Optimize first contentful paint: FCP within 1.8 seconds.
- [ ] **High** · Optimize interaction to next paint: INP within 200ms.
- [ ] **High** · Keep page load time under 3 seconds: On a standard connection.

---

# 8. Privacy (5)

## Consent (1)
- [ ] **High** · Show a cookie consent notice: Prior, informed consent before non-essential cookies (GDPR, CCPA).

## Data Retention (1)
- [ ] **Medium** · Collect only the minimum personal data necessary: Data minimisation, GDPR Article 5(1)(c).

## Data Rights (2)
- [ ] **High** · Link to your privacy policy in the footer: Legal requirement under GDPR, CCPA, and most regulations. (Privacy, SEO)
- [ ] **Medium** · Implement a user-facing data deletion mechanism: Right to erasure, GDPR Article 17.

## Tracking (1)
- [ ] **Medium** · Avoid third-party cookies: Cross-site tracking; consent required under GDPR and CCPA.

---

# 9. Security (22)

## Authentication (2)
- [ ] **High** · Set Secure, HttpOnly, and SameSite flags on session cookies: Prevent interception, JS exfiltration, and CSRF.
- [ ] **High** · Store authentication tokens securely: httpOnly cookies, not localStorage or sessionStorage (OWASP A07).

## Data (3)
- [ ] **Critical** · Leaked Environment Variables: No exposed API keys, tokens, passwords, or secrets in HTML, JS bundles, or client-accessible files.
- [ ] **High** · Audit dependencies for known vulnerabilities: Automated scanning; fix critical findings before deployment.
- [ ] **High** · Prevent stack trace exposure in production error responses: No stack traces, file paths, or framework internals (OWASP A09).

## Forms (3)
- [ ] **Critical** · Submit forms over HTTPS: All form actions point to HTTPS URLs.
- [ ] **High** · Secure password input fields: Proper autocomplete, show/hide toggle, strength indicators.
- [ ] **Medium** · Protect public forms with CAPTCHA: Bot protection on unauthenticated forms.

## Headers (8)
- [ ] **High** · Implement a content security policy: Prevent XSS and control resource loading.
- [ ] **High** · Set an HSTS header: Strict-Transport-Security.
- [ ] **High** · Set X-Content-Type-Options: nosniff: Prevent MIME sniffing.
- [ ] **High** · Set an X-Frame-Options header: Prevent clickjacking.
- [ ] **Medium** · Use COOP, COEP, and CORP for cross-origin isolation when needed: Deliberate use, audit third-party embeds, verify in browser.
- [ ] **Medium** · External Link Security: target="_blank" links include rel="noopener noreferrer".
- [ ] **Medium** · Set a Permissions-Policy header: Restrict camera, microphone, geolocation, etc.
- [ ] **Medium** · Set a Referrer-Policy header: Control referrer information sent.

## Privacy (3)
- [ ] **Medium** · Link to your terms of service in the footer: On every page. (Security, SEO)
- [ ] **Low** · Blocked Tracking Links: Links/resources to tracking or ad domains may be blocked by adblockers, breaking navigation or functionality.
- [ ] **Low** · Adblock Element Hiding: Avoid HTML elements and CSS classes that common adblockers hide, causing layout breaks or missing functionality.

## Transport (3)
- [ ] **Critical** · Redirect HTTP to HTTPS: Permanent 301 redirect.
- [ ] **Critical** · Serve all pages over HTTPS: Every page and resource.
- [ ] **High** · Avoid mixed content on HTTPS pages: No HTTP resources on HTTPS pages.

---

# 10. SEO (94)

## Content (20)
- [ ] **High** · Publish high-quality content: LLM-based content quality analysis.
- [ ] **High** · Identify YMYL content on your site: Detect Your Money or Your Life content under elevated E-E-A-T standards.
- [ ] **Medium** · Create a dedicated About page: Meaningful content.
- [ ] **Medium** · Provide clear affiliate disclosures: Sponsored content transparency.
- [ ] **Medium** · Audit and refine AI-generated content: Review primarily AI-generated content for quality.
- [ ] **Medium** · Use descriptive anchor text: Context for users and search engines.
- [ ] **Medium** · Optimize article link density: Healthy internal/external link balance relative to length.
- [ ] **Medium** · Display clear author bylines: Visible author names on content pages.
- [ ] **Medium** · Highlight author credentials and expertise: Author bios and credentials.
- [ ] **Medium** · Cite authoritative external sources: Back up factual claims.
- [ ] **Medium** · Create a comprehensive Contact page: Multiple ways to reach out.
- [ ] **Medium** · Show published and updated dates: On content pages.
- [ ] **Medium** · Add disclaimers to sensitive content: Medical, legal, financial, and affiliate pages.
- [ ] **Medium** · Publish an editorial policy page: Site-wide trustworthiness.
- [ ] **Medium** · Show content freshness signals: Last-modified and published dates.
- [ ] **Medium** · Avoid keyword stuffing: No excessive keyword repetition in content, titles, or meta tags.
- [ ] **Medium** · Make content easy for LLMs to parse: Parseable and understandable by LLMs.
- [ ] **Medium** · Write at a clear reading level: Flesch-Kincaid readability.
- [ ] **Medium** · Show trust signals on key pages: Badges, certifications, client logos, testimonials, social proof.
- [ ] **Medium** · Avoid thin content on key pages: Adequate content length.

## Local SEO (5)
- [ ] **Medium** · Geo Meta Tags: Geographic meta tags for local or regional targeting.
- [ ] **Medium** · Add LocalBusiness schema markup: Valid LocalBusiness schema.
- [ ] **Medium** · Keep NAP details consistent: Name, Address, Phone consistent across the site.
- [ ] **Medium** · Display a physical business address: Visible address information.
- [ ] **Medium** · Service Area Pages: Properly structured service-area or location pages.

## Meta Tags (10)
- [ ] **High** · Write a meta description for each page: Presence and proper length.
- [ ] **High** · Meta Tags in Body: No meta tags in the document body.
- [ ] **High** · Write a descriptive page title: Presence and proper length.
- [ ] **High** · Set robots meta directives correctly: Valid indexing directives in head.
- [ ] **High** · Keep page titles unique: Unique title across all pages.
- [ ] **Medium** · Sync HTML canonical tags and Link headers: rel="canonical" matches the HTTP Link header.
- [ ] **Medium** · Avoid duplicate meta descriptions: Unique across the site.
- [ ] **Medium** · Add a favicon to every page: Present and correctly linked.
- [ ] **Medium** · Use a single descriptive H1: Exactly one H1 with a descriptive, keyword-relevant heading.
- [ ] **Medium** · Avoid nosnippet on important pages: Don't block snippets.

## Social (6)
- [ ] **Medium** · OG Image Size: og:image at recommended 1200x630.
- [ ] **Medium** · Open Graph Tags: Valid Open Graph meta tags.
- [ ] **Medium** · OG URL Match: og:url matches the canonical URL.
- [ ] **Medium** · Add Twitter Card meta tags: Correct card type, image dimensions, required fields.
- [ ] **Low** · Add share buttons to content pages: On articles, blog posts, shareable pages.
- [ ] **Low** · Link to active social profiles: Helps search engines connect the site to its social entity.

## Technical (53)
- [ ] **High** · Implement valid Article structured data: Correct Schema.org properties.
- [ ] **High** · Resolve internal broken links: Fix 404 and 5xx internal links.
- [ ] **High** · Set canonical URLs for all pages: Prevent duplicate content.
- [ ] **High** · Noindex in Sitemap: No noindexed pages in the sitemap.
- [ ] **High** · Avoid multi-hop redirect chains: Waste crawl budget.
- [ ] **High** · Robots Meta Conflict: No pages blocked by robots.txt that also carry noindex.
- [ ] **High** · Publish a robots.txt file: At the root, accessible, valid directives.
- [ ] **High** · Schema + Noindex Conflict: No rich result schema on pages blocked from indexing.
- [ ] **High** · 4XX Pages in Sitemap: No sitemap URLs returning 4XX.
- [ ] **High** · Keep XML sitemaps valid: Follow sitemaps.org protocol, URL limits, and encoding.
- [ ] **High** · Create and submit an XML sitemap: At /sitemap.xml with all important pages.
- [ ] **High** · Add structured data markup: Schema.org JSON-LD for rich results.
- [ ] **Medium** · Check for broken links: All links tested and working. (SEO, HTML, General)
- [ ] **Medium** · Audit all noindex pages: Ensure critical content is accessible.
- [ ] **Medium** · Implement comprehensive author markup: Structured data for authors.
- [ ] **Medium** · Implement valid BreadcrumbList schema: Site hierarchy in search.
- [ ] **Medium** · Fix or remove broken external links: Error codes or timeouts.
- [ ] **Medium** · Fix malformed HTML structure: Correctly nested and closed tags.
- [ ] **Medium** · Avoid redirect chains on canonical URLs: Canonicals point directly to the final URL.
- [ ] **Medium** · Add outgoing links to dead-end pages: Pages need outgoing internal links.
- [ ] **Medium** · Add relevant external links: To authoritative sources where appropriate.
- [ ] **Medium** · Add FAQPage schema markup: Valid FAQPage JSON-LD.
- [ ] **Medium** · Keep HTML documents under crawl limits: Within Googlebot limits.
- [ ] **Medium** · Do not link from HTTPS to HTTP: Mixed content warnings and lost ranking signals.
- [ ] **Medium** · Use hyphens in URLs: Not underscores or spaces.
- [ ] **Medium** · Avoid conflicting indexability signals: Consistent robots.txt, meta robots, X-Robots-Tag, canonicals.
- [ ] **Medium** · Make important pages indexable: Not blocked by noindex or robots.txt.
- [ ] **Medium** · Add internal links to key pages: Adequate internal links.
- [ ] **Medium** · Fix invalid links: No malformed, empty, or invalid link formats.
- [ ] **Medium** · Use valid JSON-LD structured data: Valid syntax, required properties, schema.org compliance.
- [ ] **Medium** · Keep URLs concise: Optimal length.
- [ ] **Medium** · Publish llms.txt for documentation-heavy sites: Optional index pointing AI tools to key docs, plus llms-full.txt when useful.
- [ ] **Medium** · Use lowercase URLs: All lowercase.
- [ ] **Medium** · MIME Type Validation: Content-Type matches file extensions.
- [ ] **Medium** · Avoid nofollow on internal links: No rel=nofollow internally.
- [ ] **Medium** · Add Organization schema markup: Brand presence.
- [ ] **Medium** · Add internal links to orphan pages: No pages without internal links.
- [ ] **Medium** · Use canonicals on paginated pages: Proper canonicals.
- [ ] **Medium** · Limit unnecessary URL parameters: Avoid excessive parameters.
- [ ] **Medium** · Keep linked PDFs under 60 MB: Googlebot truncation limit.
- [ ] **Medium** · Add Product schema markup: For e-commerce.
- [ ] **Medium** · Link directly to final destination URLs: No links pointing to redirects.
- [ ] **Medium** · Add Review schema markup: Review and AggregateRating for star-rating rich results.
- [ ] **Medium** · Include indexable pages in your sitemap: Canonical, indexable pages not missing.
- [ ] **Medium** · Keep sitemap URLs on the correct domain: Same domain and protocol as the sitemap.
- [ ] **Medium** · Include keywords in URL slugs: Descriptive words, not IDs or random strings.
- [ ] **Medium** · URL Special Characters: Avoid problematic characters in URL paths.
- [ ] **Medium** · Tel & Mailto Links: tel: for phones and mailto: for email.
- [ ] **Medium** · Use trailing slashes consistently: Avoid duplicate content and canonicalization issues.
- [ ] **Medium** · Add VideoObject schema to video pages: Video rich results. (SEO, HTML)
- [ ] **Medium** · Weak Internal Links: Pages need adequate dofollow internal links.
- [ ] **Low** · URL Stop Words: Avoid stop words in slugs.
- [ ] **Low** · WebSite Search Schema: WebSite schema with SearchAction for the Sitelinks Searchbox.

---

# 11. Testing (13)

## Best Practices (3)
- [ ] **High** · Integrate real-time error monitoring in production: Capture, group, and alert on unhandled exceptions and promise rejections.
- [ ] **Medium** · Use mutation testing to measure how well tests detect bugs: Stryker on critical business logic.
- [ ] **Medium** · Maintain test coverage thresholds: Set and enforce minimum coverage.

## E2E (2)
- [ ] **High** · Test across all major browsers: Chrome, Firefox, Safari, Edge.
- [ ] **High** · Implement end-to-end testing: Playwright or Cypress for critical user journeys.

## Integration (3)
- [ ] **High** · Include accessibility testing: Automate with axe-core, jest-axe, or Playwright. (Testing, Accessibility)
- [ ] **High** · Write integration tests for key workflows: API routes with DB queries, form submissions with validation, component trees with state.
- [ ] **Medium** · Implement consumer-driven contract testing for API boundaries: Pact contract tests between frontend and backend.

## Mobile (1)
- [ ] **High** · Test on real mobile devices and viewports: Real devices and DevTools emulation.

## Performance (1)
- [ ] **Medium** · Enforce performance budgets in CI: Fail builds when bundle size, Lighthouse, or Core Web Vitals thresholds are exceeded.

## Unit (2)
- [ ] **High** · Write unit tests: Critical functionality covered. (Testing, JavaScript)
- [ ] **Medium** · Follow mocking best practices: Mock strategically, avoid over-mocking.

## Visual (1)
- [ ] **Medium** · Use visual regression testing: Compare screenshots against approved baselines.
