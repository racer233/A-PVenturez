## 2024-05-22 - External CDN Reliance
**Learning:** This static site relies entirely on external CDNs (Tailwind Play, FontAwesome, Google Fonts) for critical rendering path resources. This makes connection latency to these 3rd parties a major bottleneck for First Contentful Paint (FCP).
**Action:** Always prioritize resource hints (`preconnect`/`dns-prefetch`) for these specific domains in this project to mitigate the lack of local asset hosting.
