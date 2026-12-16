# AskAi page

Route: `/ask-ai/`. English copy follows the Music / Notch / Dock marketing pages.
Source: `/Users/sergeykondukov/Documents/Appsss/LaunchpadApp/docs/ask-ai-features.md`.

## Editing and rebuilding

Edit `scripts/build-ask-ai.mjs` for copy, FAQ, structured data and media briefs; edit `css/ask-ai.css` for layout.
Run `pnpm run build:ask-ai` then `pnpm run build:headers` (both are included in the main build).
The shared navigation lives in `partials/header-marketing.html`.

## Search preparation

Primary search phrase hypothesis: “AI assistant for Mac”. Supporting topics: instant Mac answers, AI chat in the Mac Dock, AI in the MacBook Notch, on-device AI chat, business metrics assistant for Mac.
These are editorial hypotheses, not measured search-volume or ranking claims.

Implemented: indexable HTML, one H1, canonical, description, Open Graph and Twitter metadata, WebPage / BreadcrumbList / FAQPage JSON-LD, internal navigation, sitemap entry. FAQ schema is generated from the visible FAQ data. No invented ratings, prices or video schema. No hreflang until actual translations exist.

## Media handoff

11 grey placeholders have stable `data-media-slot` identifiers and Russian production briefs on the page:
hero, notch, dock, window, instant, business, models, files, images, history, setup.
Replace placeholders with actual images or videos, keeping the surrounding product copy.
Use descriptive English alt text based on the final screenshot; videos need a poster, accessible title and matching dimensions. Use demonstration business data.
The social card currently uses the existing generic LaunchMe image. Prepare a dedicated 1200 × 630 AskAi card, then update OG/Twitter fields. Do not add VideoObject until real videos and their metadata exist.

## Facts still unspecified in the product document

AskAi Free / Pro entitlement and the first downloadable release containing it are not specified, so the page does not invent them. Confirm before publication. The documented macOS 27+ / Apple Intelligence / website build requirements are shown prominently.

## December 15 design revision

Layout and copy are in `scripts/ask-ai-design.mjs`, based on AskAi.jpg. Hero uses the Paddle feature page MacBook frame and temporary Paddle video. Other new media slots are grey. The two Dock carousels and language section reuse Dock markup. Shared sections.js owns reveal and slider animation. ChatGPT Plugin learn-more text awaits a real destination URL.
