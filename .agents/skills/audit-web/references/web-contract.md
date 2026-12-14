# Web app standard

This file is the standard for a web application's accessibility, data fetching, client state, and performance. A project cites it from `AGENTS.md` and states only its own routes, budgets, and exceptions.

Where modules live follows `../../audit-source-structure/references/source-structure.md`. Tests follow `../../audit-tests/references/testing-contract.md`. Auth, cookies, and CSP follow `../../audit-security/references/security-contract.md`. This file does not repeat those.

The scaffold is Next.js App Router. Adapt the file names when the project uses another framework that still ships HTML to a browser. A rule marked conditional applies when the profile stack `web` is not `none`. A project with no web app records that under `## Exceptions`.

| Id | Severity | Rule |
|----|----------|------|
| W1 | conditional | `AGENTS.md` names the web root, the public routes a person can open, the performance budgets, and any accessibility exception with a review date. A route or budget missing from that list is a finding. |
| W2 | conditional | Pages use one `h1`, heading levels that do not skip, and landmark regions (`main`, `nav`, `header`, `footer`) so a screen reader can move by structure. Decorative wrappers are not landmarks. |
| W3 | conditional | Every control a person can activate has an accessible name: visible text, `aria-label`, or a `<label>` whose `for` matches the control. Icon-only controls name the action, not the glyph. |
| W4 | conditional | Everything a pointer can do is reachable from the keyboard. Focus order follows the reading order. A custom control shows a visible focus ring. A modal traps focus while open and returns it on close. |
| W5 | conditional | Meaning is not carried by colour alone. Text and essential icons meet a contrast of at least 4.5:1 against their background (3:1 for large text and UI chrome). Forced-colours and high-contrast modes still leave controls usable. |
| W6 | conditional | An informative image has `alt` that states its purpose. A decorative image has empty `alt`. A chart or complex image has a text equivalent nearby. Background images that convey information have a text fallback. |
| W7 | conditional | Form fields have persistent labels, associate errors with `aria-describedby` or an equivalent, and do not rely on placeholder alone. A required field is marked in text, not only by colour. Submitting a form moves focus to the first error. |
| W8 | conditional | An async result the user must notice (save failed, item added, session expired) is announced through a polite or assertive live region, or by moving focus to the message. Spinners that never resolve are a finding. |
| W9 | conditional | A page, layout, and any module that does not need state, effects, or a browser API stays a server component. `"use client"` is the first line only of a file that needs those. A client leaf is preferred over a client page. |
| W10 | conditional | Browser code loads data through one module (`src/lib/api.ts` or the name `AGENTS.md` records). Components and hooks do not call `fetch`, the backend origin, or a third-party host directly. Route handlers under `src/app/api` are the browser's only path to the API. |
| W11 | conditional | Every data dependency has a loading UI, an error UI with a recovery action, and an empty UI when zero results is valid. A failure shows a safe message and a correlation id when the API provides one, never a stack or vendor body. |
| W12 | conditional | Client stores hold UI state only (open panels, wizard step, unsaved draft). They do not copy lists or records the server already returned. Server data is read from the fetch result, a cache the framework owns, or props from a server parent. |
| W13 | conditional | Each fetch names its cache policy: revalidate interval, tag, or `no-store`. A user-specific response is not placed in a shared cache. Mutations revalidate the tags the next read needs, or the UI refetches the slice it changed. |
| W14 | conditional | `AGENTS.md` records numeric budgets for LCP, INP, CLS, and the gzipped JS weight of the largest route. A route that exceeds a budget is a finding unless an exception names why and a review date. Measure on the local production build, not only in dev. |
| W15 | conditional | Images use the framework image component (or an equivalent that sets dimensions and modern formats). Width and height, or an aspect-ratio box, are set so the layout does not shift. Above-the-fold images are prioritised; below-the-fold images are lazy. |
| W16 | conditional | Fonts are loaded without a flash of invisible or unstyled text that shifts layout: `size-adjust` or `font-display: swap` with fallback metrics, and no late injection of a larger face. Third-party scripts that block first paint are a finding. |
| W17 | conditional | A dependency that runs in the client is justified by a user interaction on that route. Heavy libraries load behind a dynamic import on the route that needs them. An unused client import, a whole-icon pack import, and a polyfill the runtime already provides are findings. |
| W18 | conditional | Prefer streaming and Suspense boundaries for slow server data over blocking the whole page. Avoid client waterfalls: data needed to render is fetched on the server in parallel, not in nested `useEffect` chains after paint. |

## Evidence

W1: the `## Web` section. W2 to W8: the route markup or component, and a keyboard pass on that route. W9: the `"use client"` files against what they use. W10: `src/lib/api.ts` (or the named module) and the absence of `fetch` in components. W11: loading, error, and empty UI for one list and one detail route. W12: the store modules. W13: the fetch options or route segment config. W14: the budgets and the local production-build measurement. W15 and W16: image and font tags in the layout. W17: the client bundle list for the heaviest route. W18: the server fetch sites and Suspense boundaries.

An evidence line names the file and line. It never prints a secret or personal data.
