# Localized social previews

Eleven page families have dedicated JPEG previews in `images/social-previews/<locale>/<slug>.jpg`: Breaks, ChatGPT Plugin, Paddle, Polar, Stripe, Dodo Payments, RevenueCat, AskAI, Notch, Dock and Music. Eighteen languages produce 198 images. Every image is 1200 × 630, matching the existing homepage social preview.

Images were captured from the rendered local page in its actual language with the header, download button and their upper spacing removed. Screenshot-only framing fits the opening content into the horizontal canvas. The temporary CSS was removed after capture; regular website layout is unchanged. The capture report records the language and visible heading for each page. Text embedded in product screenshots remains the supplied artwork.

`node scripts/build-social-previews.mjs` installs English Open Graph and Twitter image URLs, dimensions and alt text. It runs at the end of the normal site build after the page generators. The localization renderer replaces the English image-directory segment with the resource locale ID. Titles, descriptions, canonical URLs, hreflang, commercial links and review/publication gates continue through the existing workflow.

Run `node scripts/test-social-previews.mjs` to verify image dimensions, language coverage and English metadata. Localized output validation also checked all 198 image destinations against the generated pages. The selected preview build has 234 pages, including the homepage and Features catalogue. No deployment was performed.

The original homepage preview remains unchanged. These static images should be recaptured when their page opening or translations change substantially. Before a manual rebuild of a single page generator, rerun `build-social-previews.mjs` to refresh its metadata.
