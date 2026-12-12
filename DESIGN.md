# AICTE CertiShield — Enterprise Frontend Design System & Technical Specification
**A Comprehensive Design Guide for Non-AI, Authentic Institutional GovTech Portals**

*Document Purpose: Frontend Architecture, Multi-Window Ergonomics, Design Tokens & Component Specifications*  
*Target Compliance: Digital India Design Guidelines, GIGW 3.0 (Government of India), AICTE APH 2024-25*

---

## 1. Executive Design Philosophy: The "Anti-AI" Mandate

Many modern hackathon and AI prototypes suffer from predictable design cliches: pitch-black backgrounds, high-saturation neon purples/cyans, glowing particle animations, and fake futuristic badges. In real-world enterprise and statutory governance, these aesthetics immediately signal an unverified "AI wrapper" and alienate technical government evaluators.

### Core Principles
1. **Administrative Authenticity:** The portal must look and feel like high-trust statutory regulatory software (similar to the UK Government Digital Service, US Web Design System, or NIC National Portals). 
2. **Light-Themed High Contrast:** Crisp white card surfaces (`#FFFFFF`) on subtle off-white canvas (`#F8FAFC`), deep navy typography (`#0F172A`), and clear 1px borders (`#E2E8F0`).
3. **Multi-Window Functional Density:** Rather than cramming everything into a single scrolling landing page, use a **Multi-Window Navigation Architecture** featuring a Command Center (Home Screen), a Document Scrutiny Cockpit, an Institutional Dossier, and an Enacted Legal Gazette.
4. **Subtle, Purposeful Forensics:** Error Level Analysis (ELA) is presented via a controlled compare slider over natural paper texture rather than chaotic neon heatmaps.

---

## 2. Design Token Palette & Color System

All colors are strictly non-neon, grounded in traditional regulatory and institutional design systems:

```
┌────────────────────────────────────────────────────────────────────────────────────────┐
│                               CERTISHIELD DESIGN TOKEN PALETTE                         │
├─────────────────────┬──────────────┬───────────────────────────────────────────────────┤
│ Token Name          │ Hex Value    │ Semantic Usage & Intent                           │
├─────────────────────┼──────────────┼───────────────────────────────────────────────────┤
│ `--bg-main`         │ `#F8FAFC`    │ Global viewport background (Slate-50)             │
│ `--bg-surface`      │ `#FFFFFF`    │ Card, modal, and drawer surface                   │
│ `--bg-subtle`       │ `#F1F5F9`    │ Secondary input and table header background       │
│ `--gov-navy-900`    │ `#0F2C59`    │ Official AICTE Header, Primary Action Buttons     │
│ `--gov-navy-800`    │ `#1A365D`    │ Button hover states, primary active navigation    │
│ `--text-main`       │ `#0F172A`    │ Primary typography (high legibility, Slate-900)   │
│ `--text-secondary`  │ `#475569`    │ Body copy, metadata labels, table secondary data  │
│ `--border-light`    │ `#E2E8F0`    │ Card outlines, divider rules                      │
│ `--border-medium`   │ `#CBD5E1`    │ Input borders, active table dividers              │
│ `--alert-red-700`   │ `#B91C1C`    │ Critical violations, tampered bounding boxes      │
│ `--alert-red-100`   │ `#FEE2E2`    │ Critical alert badge background                   │
│ `--alert-green-700` │ `#15803D`    │ Compliant status, verified statutory boxes        │
│ `--alert-green-100` │ `#DCFCE7`    │ Verified rule badge background                    │
│ `--alert-amber-700` │ `#B45309`    │ Needs human committee scrutiny warning            │
│ `--alert-amber-100` │ `#FEF3C7`    │ Warning badge background                          │
└─────────────────────┴──────────────┴───────────────────────────────────────────────────┘
```

---

## 3. Typography Hierarchy

* **Primary Font Family:** `Inter`, `-apple-system`, `BlinkMacSystemFont`, `"Segoe UI"`, `sans-serif`
* **Monospace / Numerical Font:** `JetBrains Mono`, `SFMono-Regular`, `Consolas`, `monospace` *(Used for Permanent IDs, area square-meter figures, dates, and SHA-256 hashes)*
* **Legal Gazette Font:** `Merriweather` or `Georgia`, `serif` *(Used strictly for the Section 63 BSA court evidence certificate)*

```
TYPOGRAPHY SCALE
========================================================================================
Level          Size / Line-Height    Weight     Token / Usage
----------------------------------------------------------------------------------------
Display Title  24px / 32px           Bold (700) Header Portal Title
Section Title  18px / 26px           Bold (700) Scrutiny Docket & Window Headers
Card Heading   14px / 20px           Semi (600) Widget Titles & Metric Cards
Body Regular   13px / 18px           Reg (400)  Default administrative text & explanations
Metadata / Tag 11px / 16px           Med (500)  Table subtext, timestamps, badge labels
Code / Digits  12px / 16px           Bold (600) Monetary figures, Area m², Hash digests
========================================================================================
```

---

## 4. Multi-Window Layout Architecture

```
┌──────────────────────────────────────────────────────────────────────────────────────┐
│ TOP BAR: Government of India &bull; Accessibility (A- A A+) &bull; Language Select   │
├──────────────────────────────────────────────────────────────────────────────────────┤
│ OFFICIAL HEADER: AICTE CertiShield Insignia | Officer Profile | Active EoA Session   │
├──────────────────────────────────────────────────────────────────────────────────────┤
│ TAB NAV: [1. Command Center] [2. Evidence View] [3. Dossier] [4. Gazette] [5. Lab]  │
├──────────────────────────────────────────────────────────────────────────────────────┤
│                                                                                      │
│  WINDOW 1: SCRUTINY COMMAND CENTER (HOME SCREEN)                                     │
│  ┌────────────────────────────────────────────────────────────────────────────────┐  │
│  │ 1. Executive Scrutiny Metric Counters (4-Card Grid)                            │  │
│  │    [Total: 10,482]  [Today: 342]  [Forgeries: 18 (CRIT)]  [Holds: 14]          │  │
│  ├────────────────────────────────────────────────────────────────────────────────┤  │
│  │ 2. Regional Scrutiny Docket (Extension of Approval Live Table)                 │  │
│  │    Permanent ID | Institution Name | Document Type | Integrity Index | Action  │  │
│  │    1-102938491  | Shri Chhatrapati | Fire Safety   | 5.0 / 100 (TAMPER)| Inspect│
│  │    1-304918274  | Saraswati Poly   | Land Deed     | 5.0 / 100 (DUPE)  | Inspect│
│  │    1-884910283  | Apex Institute   | Blueprint     | 35.0 / 100 (DEF)  | Inspect│
│  │    1-499102834  | Bharatiya Engg   | Fire NOC      | 100 / 100 (PASS)  | Dossier│
│  └────────────────────────────────────────────────────────────────────────────────┘  │
│                                                                                      │
└──────────────────────────────────────────────────────────────────────────────────────┘
```

---

## 5. Component Specifications

### 5.1 Document Viewport & SVG Bounding-Box Overlay Engine
* **Container:** Paper-textured viewport (`#E2E8F0`) with subtle inner shadow.
* **Document Sheet:** Crisp white canvas with 1px border (`#CBD5E1`) and a 12px drop shadow simulating physical paper on a desk.
* **Bounding Boxes:**
  * Must be rendered via SVG coordinate mapping over the underlying high-resolution scan.
  * **Violation Box:** `stroke: #DC2626`, `stroke-width: 2.5px`, `fill: rgba(220, 38, 38, 0.12)`.
  * **Verified Box:** `stroke: #16A34A`, `stroke-width: 2.0px`, `fill: rgba(22, 163, 74, 0.08)`.
  * **Hover Tooltip:** Floating card displaying exact clause violation and forensic explanation.
* **Error Level Analysis (ELA) Slider:**
  * Native range slider controlling the opacity of the differential quantization layer.
  * Layer blending: `mix-blend-mode: multiply` on light documents for natural contrast.

### 5.2 Statutory Discrepancy Matrix
* **Document Integrity Gauge:**
  * Circular progress ring with circumference $251.2$.
  * Smooth transition: `stroke-dashoffset 1s cubic-bezier(0.16, 1, 0.3, 1)`.
  * Colors: Emerald (`#15803D`) $\ge 85$, Amber (`#B45309`) $60-84$, Red (`#DC2626`) $< 60$.
* **Discrepancy Table:**
  * Compares Web Form entries against values stamped in physical drawings.
  * Highlight discrepancies in soft red text (`#991B1B`) with strike-through or underline.

### 5.3 Cross-Bureau Interlock Dispatcher
* Single click triggers an administrative freeze simulating multi-bureau webhook synchronization:
  1. `PS #4 (Approval Bureau)`: Application state locked at `HEARING_MANDATED`.
  2. `PS #1 (Finance Bureau)`: Security Deposit FDR lien release halted.
  3. `PS #2 (Complaint Radar)`: Institutional Risk Score incremented by $+45.0$.

### 5.4 Electronic Evidence Certificate (BSA Section 63)
* Printable official government affidavit format conforming strictly to **Section 63(4) of the Bharatiya Sakshya Adhiniyam, 2023**.
* Features SHA-256 cryptographic hash chaining, officer credentials, and an official digital stamp.

---

## 6. Frontend Developer Handoff Checklist

If handing this specification to an external frontend developer:
- [ ] Ensure **TailwindCSS** configuration uses the neutral `slate` color family instead of `zinc` or dark cyber palettes.
- [ ] Do **NOT** introduce dark mode or glowing neon CSS drop-shadows.
- [ ] Keep the **Multi-Window Navigation** persistent across application state.
- [ ] Verify that zooming and panning the document canvas recalculates SVG bounding box coordinates cleanly without aspect-ratio distortion.
- [ ] Connect the 4 preset buttons directly to the backend `/api/analyze/sample/{id}` endpoints.
