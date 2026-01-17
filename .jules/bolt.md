## 2026-01-17 - Tailwind Play CDN Bottleneck
**Learning:** The project relies on the Tailwind Play CDN for styling, which compiles CSS in the browser at runtime. This blocks rendering and increases TTI.
**Action:** While resource hints were added to speed up the connection, the ultimate fix is replacing the CDN with a build-time CSS generation process when architectural changes are allowed.
