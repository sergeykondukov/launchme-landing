# ChatGPT Plugin localization

The English source is `features/chatgpt-plugin/index.html`, generated from `scripts/chatgpt-plugin-feature-page.mjs`.

Directly authored translations cover all 17 additional site languages: de, es, pt-BR, tr, fr, pt-PT, ko, zh-Hans, ja, hi, ru, it, vi, id, uk, fil, pl. No external machine translation service was used. Brazilian and European Portuguese use separate regional wording.

The page has 137 localized fields, including metadata, headings, instructions, prompt examples, image descriptions, captions, accessibility labels and structured data. Existing shared translations are reused. The new AI category description, MCP card label, both headline lines and accessible destination label are localized in Features. Product names and @LaunchMe remain intact. Button names in instructions match the supplied interface screenshots.

The localized search intent is creating custom Mac app icons with ChatGPT. Related sections address coordinated icon sets, photo-to-icon creation, background removal, connecting ChatGPT and resetting icons. Titles and descriptions are written naturally for each language, without invented keyword-volume claims. Illustrations are shared original assets; text embedded inside screenshots is unchanged.

Translations preserve the current-Space scope, sequential installation, stopping on a Space switch, on-request local background removal, unchanged system app packages, PRO/trial requirements and desktop-only connection. Installation is described as coming from the website. Direct is not used as a marketing product label. New copy contains no em dashes.

## SEO and review status

The existing renderer supplies locale URLs, HTML language and Open Graph locale, localized metadata/schema, self-canonical URLs and links to available localized equivalents. FAQ schema answers match visible answers. Published output uses reciprocal hreflang, x-default and language sitemaps through existing publication gates.

New plugin page resources are `translated`, without claiming native-speaker review or publication. Existing Features publication states are preserved by the standard preparation workflow. The local review build is noindex and does not advertise draft hreflang or sitemap entries. No deployment was performed.

## Validation

- All 17 plugin resources and Features resources are complete and match current source hashes.
- The selected preview includes 54 pages: English and 17 translations of ChatGPT Plugin, Features and Breaks.
- Output validation checked canonical URLs, metadata, dependencies and preview indexing rules.
- All 17 plugin pages have one H1 and five matching visible/schema FAQ answers.
- Mobile browser checks at 390 px found no page or heading overflow in any plugin locale.
- Russian Features search for ChatGPT returned one localized card linking to the Russian plugin page.

```sh
python3 scripts/localization/prepare.py
python3 -m unittest discover -s scripts/localization -p 'test_chatgpt_plugin.py'
python3 scripts/localization/build.py --include-translated --page features/breaks/index.html --page features/chatgpt-plugin/index.html --page features/index.html --output .localization-work/breaks-preview
python3 scripts/localization/validate_output.py --output .localization-work/breaks-preview
```

The MacBook hero uses `chatgpt-macbook-image.png`. The six Feature details images use `slides/chatgpt-plugin-slide-1.png` through `-6.png` in numeric order. Slider images keep their supplied 1240 × 866 aspect ratio without cropping.
