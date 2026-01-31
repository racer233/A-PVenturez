## 2026-01-31 - Production Use of Tailwind Play CDN
**Learning:** The project relies on the Tailwind Play CDN (`cdn.tailwindcss.com`) for styling. This is a significant performance bottleneck because it requires runtime CSS compilation, blocking the main thread.
**Action:** While this cannot be changed without an architectural shift (adding a build step), future optimizations should prioritize resource hints (preconnect/dns-prefetch) to mitigate network latency, as the script itself must remain render-blocking to prevent FOUC.
