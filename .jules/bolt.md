## 2026-01-20 - Tailwind Play CDN Blocking
**Learning:** The project relies on Tailwind Play CDN which performs runtime CSS compilation. This script must remain render-blocking to prevent FOUC, making it a primary bottleneck that limits optimization options (e.g., cannot defer).
**Action:** When optimizing this site, focus on connection setup optimization (resource hints) and other assets, as the main CSS generation path is locked.
