---
name: site-speed-pass
description: Make a marketing site load faster, with Lighthouse numbers before and after. Covers Next.js and plain HTML sites - self-hosted fonts, no layout shift at font swap, video that loads near the screen, third-party CSS after paint, resized images and no fade on the headline. Use for "site speed", "Lighthouse score", "LCP", "CLS", "render blocking" or "make the site faster".
---

# Site speed pass

Results on two marketing sites (phone preset, Nov and Dec 2026): score 76 to 95 with Largest Contentful Paint (LCP) 4.9 s to 2.5 s on a Next.js site, and score 79 to 100 with LCP 3.1 s to 1.4 s on a plain HTML site. Your numbers will differ.

## 1. Measure first
Measure the deployed address, because a dev server is slower.
```bash
npx -y lighthouse@12 https://example.com --only-categories=performance --output=json --output-path=mobile.json --chrome-flags="--headless=new"
npx -y lighthouse@12 https://example.com --only-categories=performance --preset=desktop --output=json --output-path=desktop.json --chrome-flags="--headless=new"
```
Run each preset three times and use the medians. Run nothing else on the machine. Note the LCP element, the render-blocking requests and the largest files.

## 2. Fix, in this order
1. **Self-host the fonts.** In Next.js use `next/font`. On a plain site, serve the woff2 file yourself, preload it and add `font-display: swap`. Delete the font stylesheet link.
2. **Stop the shift at font swap.** Add a fallback `@font-face` on a local font with `size-adjust`, `ascent-override` and `descent-override` set to match the web font. Change `max-width` values in `ch` to `em`, because `ch` changes with the font.
3. **Show the headline at once.** Remove the entrance animation from the LCP element.
4. **Load video near the screen.** Set `src` from an IntersectionObserver with a margin of about 400px.
5. **Move third-party CSS and scripts after paint.** Do this only for things that open on a click, such as a booking pop-up.
6. **Resize images.** Serve about twice the display size in WebP. Give every `<img>` a `width` and `height`. Add `loading="lazy"` below the first screen.
7. **Load animation libraries on idle or at the first scroll.** Skip them under `prefers-reduced-motion`. The page must read correctly without them.
8. **Set cache headers.** One year and `immutable` for files with a version in the name.

## 3. Check
1. Build, deploy to a preview and compare screenshots under reduced motion. The page must look the same.
2. Run Lighthouse again the same way. Report the medians before and after.
3. Targets: phone LCP of 2.5 s or lower, layout shift under 0.1, no render-blocking requests.

## Pitfalls
- The score moves a few points between runs. Compare the metrics.
- Field data can differ from Lighthouse. Check Core Web Vitals in Search Console when the site has enough visits.
- `loading="lazy"` inside a moving logo strip makes logos appear one at a time. Load the strip together.
- Check a font's licence before you host it.
