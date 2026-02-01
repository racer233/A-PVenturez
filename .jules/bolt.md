## 2024-05-23 - Tailwind Play CDN Bottleneck
**Learning:** This project relies on the Tailwind Play CDN for runtime CSS compilation (`cdn.tailwindcss.com`). This is a significant render-blocking bottleneck. Standard optimizations like `defer` cannot be applied without causing FOUC.
**Action:** Future optimizations are limited to connection speedups (preconnect) unless an architectural change (local build) is authorized.
