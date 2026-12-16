# Web app standard

This file is the standard for a web application's accessibility, data fetching, client state, and performance.

Where modules live follows `../../audit-source-structure/references/source-structure.md`. Tests follow `../../audit-tests/references/testing-contract.md`. Auth, cookies, and CSP follow `../../audit-security/references/security-contract.md`. This file does not repeat those.

The scaffold is Next.js App Router. Adapt the file names when the project uses another framework that still ships HTML to a browser. These rules apply when the repository ships a web app.

| Id | Severity | Rule |
|----|----------|------|
| WEB1 | recommended | The project states its performance budgets and any accessibility exception with a review date. Until it does, use LCP 2.5 s, INP 200 ms, and CLS 0.1 at the 75th percentile and say that these are defaults. |
| WEB2 | mandatory | Pages use one `h1`, heading levels that do not skip, and landmark regions (`main`, `nav`, `header`, `footer`) so a screen reader can move by structure. Decorative wrappers are not landmarks. |
| WEB3 | mandatory | Every control a person can activate has an accessible name: visible text, `aria-label`, or a `<label>` whose `for` matches the control. Icon-only controls name the action, not the glyph. |
| WEB4 | mandatory | Everything a pointer can do is reachable from the keyboard. Focus order follows the reading order. A custom control shows a visible focus ring. A modal traps focus while open and returns it on close. |
| WEB5 | mandatory | Meaning is not carried by colour alone. Text and essential icons meet a contrast of at least 4.5:1 against their background (3:1 for large text and UI chrome). Forced-colours and high-contrast modes still leave controls usable. |
| WEB6 | mandatory | An informative image has `alt` that states its purpose. A decorative image has empty `alt`. A chart or complex image has a text equivalent nearby. Background images that convey information have a text fallback. |
| WEB7 | mandatory | Form fields have persistent labels, associate errors with `aria-describedby` or an equivalent, and do not rely on placeholder alone. A required field is marked in text, not only by colour. Submitting a form moves focus to the first error. |
| WEB8 | mandatory | An async result the user must notice (save failed, item added, session expired) is announced through a polite or assertive live region, or by moving focus to the message. Spinners that never resolve are a finding. |
| WEB9 | recommended | A page, layout, and any module that does not need state, effects, or a browser API stays a server component. `"use client"` is the first line only of a file that needs those. A client leaf is preferred over a client page. |
| WEB10 | recommended | Browser code loads data through one client module. Components do not call `fetch` or a third-party host directly. Whether the browser reaches the API directly or through route handlers is one documented choice, applied everywhere. A credential never reaches the browser bundle. |
| WEB11 | mandatory | Every data dependency has a loading UI, an error UI with a recovery action, and an empty UI when zero results is valid. A failure shows a safe message and a correlation id when the API provides one, never a stack or vendor body. |
| WEB12 | recommended | Client stores hold UI state only (open panels, wizard step, unsaved draft). They do not copy lists or records the server already returned. Server data is read from the fetch result, a cache the framework owns, or props from a server parent. |
| WEB13 | recommended | Each fetch names its cache policy: revalidate interval, tag, or `no-store`. A user-specific response is not placed in a shared cache. Mutations revalidate the tags the next read needs, or the UI refetches the slice it changed. |
| WEB14 | recommended | A route that exceeds its budget (WEB1) is a finding. Measure on a local production build, and report field data separately when the project has it. The gzipped JS of the largest route is recorded so growth is visible. |
| WEB15 | recommended | Images use the framework image component (or an equivalent that sets dimensions and modern formats). Width and height, or an aspect-ratio box, are set so the layout does not shift. Above-the-fold images are prioritised; below-the-fold images are lazy. |
| WEB16 | recommended | Fonts are loaded without a flash of invisible or unstyled text that shifts layout: `size-adjust` or `font-display: swap` with fallback metrics, and no late injection of a larger face. Third-party scripts that block first paint are a finding. |
| WEB17 | recommended | A dependency that runs in the client is justified by a user interaction on that route. Heavy libraries load behind a dynamic import on the route that needs them. An unused client import, a whole-icon pack import, and a polyfill the runtime already provides are findings. |
| WEB18 | recommended | Prefer streaming and Suspense boundaries for slow server data over blocking the whole page. Avoid client waterfalls: data needed to render is fetched on the server in parallel, not in nested `useEffect` chains after paint. |

## Evidence

WEB1: the stated budgets, or the defaults used. WEB2 to WEB8: the route markup or component, and a keyboard pass on that route. WEB9: the `"use client"` files against what they use. WEB10: the client module and the absence of `fetch` in components. WEB11: loading, error, and empty UI for one list and one detail route. WEB12: the store modules. WEB13: the fetch options or route segment config. WEB14: the budgets and the local production-build measurement. WEB15 and WEB16: image and font tags in the layout. WEB17: the client bundle list for the heaviest route. WEB18: the server fetch sites and Suspense boundaries.

An evidence line names the file and line. It never prints a secret or personal data.
