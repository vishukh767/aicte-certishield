---
name: Compliance Scrutiny System
colors:
  surface: '#f8f9ff'
  surface-dim: '#cbdbf5'
  surface-bright: '#f8f9ff'
  surface-container-lowest: '#ffffff'
  surface-container-low: '#eff4ff'
  surface-container: '#e5eeff'
  surface-container-high: '#dce9ff'
  surface-container-highest: '#d3e4fe'
  on-surface: '#0b1c30'
  on-surface-variant: '#45464d'
  inverse-surface: '#213145'
  inverse-on-surface: '#eaf1ff'
  outline: '#76777d'
  outline-variant: '#c6c6cd'
  surface-tint: '#565e74'
  primary: '#000000'
  on-primary: '#ffffff'
  primary-container: '#131b2e'
  on-primary-container: '#7c839b'
  inverse-primary: '#bec6e0'
  secondary: '#4059aa'
  on-secondary: '#ffffff'
  secondary-container: '#8fa7fe'
  on-secondary-container: '#1d3989'
  tertiary: '#000000'
  on-tertiary: '#ffffff'
  tertiary-container: '#002114'
  on-tertiary-container: '#069669'
  error: '#ba1a1a'
  on-error: '#ffffff'
  error-container: '#ffdad6'
  on-error-container: '#93000a'
  primary-fixed: '#dae2fd'
  primary-fixed-dim: '#bec6e0'
  on-primary-fixed: '#131b2e'
  on-primary-fixed-variant: '#3f465c'
  secondary-fixed: '#dce1ff'
  secondary-fixed-dim: '#b6c4ff'
  on-secondary-fixed: '#00164e'
  on-secondary-fixed-variant: '#264191'
  tertiary-fixed: '#85f8c4'
  tertiary-fixed-dim: '#68dba9'
  on-tertiary-fixed: '#002114'
  on-tertiary-fixed-variant: '#005137'
  background: '#f8f9ff'
  on-background: '#0b1c30'
  surface-variant: '#d3e4fe'
  severity-critical: '#e11d48'
  severity-high: '#f43f5e'
  severity-medium: '#d97706'
  severity-low: '#64748b'
  severity-info: '#94a3b8'
  status-verified: '#059669'
  status-unverified: '#d97706'
  status-rejected: '#be123c'
  surface-canvas: '#f8fafc'
  surface-panel: '#ffffff'
  border-grid: '#e2e8f0'
  border-subtle: '#cbd5e1'
typography:
  display:
    fontFamily: Inter
    fontSize: 30px
    fontWeight: '700'
    lineHeight: 36px
    letterSpacing: -0.025em
  headline-lg:
    fontFamily: Inter
    fontSize: 24px
    fontWeight: '600'
    lineHeight: 32px
    letterSpacing: -0.02em
  headline-lg-mobile:
    fontFamily: Inter
    fontSize: 20px
    fontWeight: '600'
    lineHeight: 28px
    letterSpacing: -0.015em
  headline-md:
    fontFamily: Inter
    fontSize: 18px
    fontWeight: '600'
    lineHeight: 24px
    letterSpacing: -0.015em
  headline-sm:
    fontFamily: Inter
    fontSize: 15px
    fontWeight: '600'
    lineHeight: 20px
    letterSpacing: -0.01em
  body-lg:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: '400'
    lineHeight: 22px
  body-md:
    fontFamily: Inter
    fontSize: 13px
    fontWeight: '400'
    lineHeight: 18px
  body-sm:
    fontFamily: Inter
    fontSize: 12px
    fontWeight: '400'
    lineHeight: 16px
  label-lg:
    fontFamily: Inter
    fontSize: 13px
    fontWeight: '500'
    lineHeight: 18px
  label-md:
    fontFamily: Inter
    fontSize: 11px
    fontWeight: '600'
    lineHeight: 14px
    letterSpacing: 0.03em
  label-sm:
    fontFamily: Inter
    fontSize: 10px
    fontWeight: '600'
    lineHeight: 12px
    letterSpacing: 0.05em
  code-tabular:
    fontFamily: JetBrains Mono
    fontSize: 12px
    fontWeight: '400'
    lineHeight: 16px
rounded:
  sm: 0.125rem
  DEFAULT: 0.25rem
  md: 0.375rem
  lg: 0.5rem
  xl: 0.75rem
  full: 9999px
spacing:
  gutter: 1rem
  gutter-dense: 0.5rem
  margin: 1.5rem
  margin-mobile: 0.75rem
  space-xs: 0.25rem
  space-sm: 0.5rem
  space-md: 0.75rem
  space-lg: 1rem
  space-xl: 1.5rem
---

## Brand & Style

This design system serves regulatory scrutiny officers, compliance evaluators, and academic institutional heads navigating high-stakes validation pipelines. The aesthetic is strictly rooted in **Institutional Precision & Dense Utility**, combining the ergonomic data-density of modern developer-first interfaces with the unimpeachable authority of apex regulatory infrastructure.

### Guiding Tenets
- **Evidence Over Assertion:** Visual hierarchy enforces verifiable truth. High-contrast indicators and coordinate bounding paths direct attention immediately to discrepancies without sensationalist rhetoric.
- **Calm, High-Density Ergonomics:** Scrutiny officers process hundreds of dense multi-page folios daily. Interfaces avoid theatrical elevation, neon saturation, or floating cards in favor of structured data lattices, crisp divider lines, and compact typographic pacing.
- **Structural Integrity:** Hard rule discrepancies and unverified citations are explicitly separated from probabilistic forensic metrics via stroke grammar (solid vs. dashed framing).

## Colors

The system uses a calibrated chromatic architecture built on clean zinc/slate structural backgrounds paired with deep navy authority elements and an uncompromising functional severity palette.

### Role Assignments
- **Primary (`#0f172a`):** Dark slate anchor for navigational hierarchy, active tab states, and authoritative structural headers.
- **Secondary (`#1e3a8a`):** Deep institutional navy, used for primary action triggers, contextual active states, and formal reference metadata.
- **Tertiary (`#059669`):** Confirmed compliance green, dedicated exclusively to verified credentials, valid rules, and clean validation states.
- **Neutral (`#64748b`):** Balanced slate mid-tone providing low-fatigue structural framing, subtle cell dividers, and inactive icons.

### Severity & State Semantics
- **Critical / High (`#e11d48` / `#f43f5e`):** Explicit rule breaches, document tampering, cross-application reuse hits, and signature mismatch alerts.
- **Medium (`#d97706`):** Ambiguities requiring scrutiny officer intervention, unverified citations, and low-confidence OCR extractions.
- **Low (`#64748b`):** Format non-conformities, slight alignment drifts, or cosmetic discrepancies.
- **Info (`#94a3b8`):** Informational metadata notes, historical audit timestamps, and system extraction details.

Color must never be used as the single identifier; every severity state must combine the designated chromatic token with a dedicated stroke style, glyph icon, and explicit text designation.

## Typography

Typography prioritizes extreme clarity and information density. All interfaces utilize **Inter** with fallbacks through system sans and **Noto Sans Devanagari** to guarantee pristine, unclipped rendering of regional names, legal acts, and bilingual verification documents.

### Typographic Disciplines
- **Tabular Figures:** All numeric fields, queue IDs, OCR scores, geographic coordinates, and currency sums must activate CSS `font-variant-numeric: tabular-nums` to ensure strict vertical column alignment across data grids.
- **Monospaced Utility:** Unique hashes, bounding box coordinates, extraction tokens, and citation IDs utilize `JetBrains Mono` (`code-tabular`) for unambiguous character delineation.
- **Label Formatting:** Small status badges and sub-tier column headers use uppercase `label-md` and `label-sm` with slight positive tracking (+0.03em to +0.05em) for scanability at reduced optical sizes.

## Layout & Spacing

The portal relies on a **fixed-edge viewport layout** engineered for data-heavy split-pane workflows. Instead of loose expansive margins, viewport space is maximized for evidence evaluation.

### Hero Layout Grid
- **Document Review Console:** Employs an asymmetrical split view locked to the viewport boundary:
  - **Left Workstation (60% width):** Scaled document canvas with vector overlay layers, sticky pagination, and dynamic panning.
  - **Right Inspector Panel (40% width):** High-density review notebook housing severity-grouped discrepancy feeds, extracted key-value comparison grids, and compliance citation drawers.
  - **Bottom Dock:** A fixed-height utility dock anchored across the bottom workspace for instantaneous validation triggers (`Accept`, `Resubmit`, `Reject`) and requisite justification notes.

### Spacing Philosophy
- Base components conform to a rigid 4px rhythmic scale.
- Padding inside data cells is clamped to `space-xs` (vertical) and `space-sm` (horizontal) to allow up to 24 table rows within standard inspection viewports without scroll pagination.

## Elevation & Depth

To sustain a crisp, forensic scrutiny environment, visual depth is constructed via **low-contrast borders and tonal surface nesting** rather than floating drop-shadows.

### Structural Layering
- **Canvas Level (`#f8fafc`):** Base stage behind tool panels and split canvases.
- **Surface Level (`#ffffff`):** Foreground panels, data cards, and inspection workspaces.
- **Container Tiers (`#f1f5f9`):** Subdued field-diff tables, metadata badges, and nested inspection containers.
- **Ghost Outlines:** Panels and discrete elements are divided using crisp 1px borders in `#e2e8f0` (`slate-200`). Floating components (dropdowns, tooltips, flyout popovers) employ a minimal `0 1px 3px rgba(15, 23, 42, 0.08)` perimeter shadow bordered by `#cbd5e1`.

### Forensic Vector Overlays
- **Hard Findings:** Placed directly on the canvas preview with a solid 2px stroke in `#e11d48` (`severity-critical`) and a 12% translucent background tint.
- **Soft Forensic Signals (ELA, Metadata):** Rendered with a dashed 1.5px stroke (`stroke-dasharray: 4, 3`) in `#d97706` or `#64748b` accompanied by a floating micro-pill detailing algorithmic confidence.

## Shapes

The portal adopts an authoritative **Soft (`1`)** shape profile. Curves are restrained to project structure, reliability, and precision.

### Geometric Rules
- **Base Surfaces & Cards:** Standardized to `0.25rem` (4px). Clean, razor-sharp junctions prevent the interface from appearing playful or casual.
- **Badges, Tags, & Chips:** Maintained at `0.25rem` (4px) with crisp 1px perimeter borders. Full pill roundedness (`9999px`) is strictly forbidden for regulatory labels, reserved solely for document viewer zoom floats and live pipeline status indicators.
- **Input Fields & Action Controls:** Set to `0.25rem` (4px) corner radii to align seamlessly with tabular cell lines.

## Components

### Buttons & Action Controls
- **Primary Actions:** Solid `#0f172a` with white text, 4px border radius, 32px height for micro-density, and subtle hover state (`#1e293b`).
- **Verdict Triggers:**
  - *Verify / Approve:* `#059669` fill, white text, sharp interaction transition.
  - *Reject / Fraud Alert:* `#e11d48` fill, white text.
  - *Resubmission / Flag:* Bordered `#d97706` on transparent background with `#fef3c7` hover tint.
- **Keyboard Shortcuts:** Each action button displays a right-aligned monospaced glyph badge (e.g., `[A]`, `[R]`, `[X]`).

### Verification & Severity Badges
- **Structure:** 18px height, 1px border, 4px corner radius, flex alignment with an SVG icon, label in `label-sm` uppercase, and tabular confidence percentage.
- **Hard Findings:** Solid `#e11d48` border with 10% translucent red surface.
- **Unverified Citation Chip:** Outlined in `#d97706` with a dashed internal border pattern, indicating handbook citation requires validation.

### Field-Diff Matrix
- Alternating tabular layout displaying extracted OCR values alongside applicant-submitted form values.
- Mismatched fields highlight the delta inline: red strike-through for missing or diverged data, green highlight for exact compliance.
- Direct link button on every row that repositions the document canvas to the exact source bounding box coordinates.

### Document Viewer Overlay Layer
- High-performance SVG bounding layer pinned to server-rendered page assets.
- Visual layer toggle controls for Error Level Analysis (ELA) heatmaps, clone detection vectors, and field extractions.
- Bounding boxes feature an anchor badge displaying the finding index (`#01`, `#02`) navigable via `j` and `k` keyboard strokes.

### Pipeline Stepper
- Compact inline processing ribbon displaying validation phases: *Ingest → Metadata → OCR → Extraction → Forensics → Rules → Score*.
- Active states feature a micro-spinner and real-time elapsed timer (`code-tabular`). Completed stages resolve to clean emerald check indicators.