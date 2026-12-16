# Breaks localization

Source: `features/breaks/index.html`, generated from `scripts/breaks-feature-page.mjs`.

All 17 additional site languages are translated: de, es, pt-BR, tr, fr, pt-PT, ko, zh-Hans, ja, hi, ru, it, vi, id, uk, fil, pl.
The copy was authored directly for each language without an external translation service. Brazilian and European Portuguese have separate editorial wording.

The 175 page fields include metadata, headings, body copy, image alt text, captions, overlay titles, accessibility labels, research references, FAQ, and structured-data text. Shared navigation, footer, carousel controls and the eight AskAI questions reuse existing dictionaries, including the app's question wording.

Translations preserve the recorded-time limitations, BRS weighting and nonmedical meaning, the numeric settings, research caveats, indefinite local history until user deletion, and the original study links. Pixel text inside shared screenshots and videos stays as supplied.

The Features catalog contains the Breaks artwork in both Dock and Notch categories. Card headlines are localized. Search shows a repeated feature only once and restores both category cards when cleared. Distinct cards sharing a destination remain separate.

Owner-confirmed Russian terminology: Features = «Функции», Feature = «Функция». The shared Russian dictionary and glossary follow this terminology, including PRO labels, search counts and feature details.

## SEO and review state

Localized content uses the existing renderer: native page language and Open Graph locale, one H1, localized title/description/schema text, self-canonical and locale-aware internal links. English has a sitemap entry for Breaks. On publication, the renderer supplies reciprocal hreflang, x-default and localized sitemap entries through the existing publication gates.

Breaks resources are `translated`, not falsely marked as native-reviewed or published. The local preview is noindex and deliberately does not advertise draft hreflang or draft sitemap URLs. No deployment was performed.

```sh
python3 scripts/localization/prepare.py
python3 scripts/localization/build.py --validate --include-translated
python3 scripts/localization/build.py --include-translated --page features/breaks/index.html --page features/index.html --output .localization-work/breaks-preview
python3 scripts/localization/validate_output.py --output .localization-work/breaks-preview
python3 -m unittest discover -s scripts/localization -p 'test_breaks.py'
node scripts/test-features-search.mjs
```

Browser checks at 390 px covered all 17 Breaks pages: no horizontal page or heading overflow after styles loaded, one H1, eight AskAI questions and ten detail slides each. Russian catalog search showed one Breaks result and restored both cards after clearing. Russian and French mobile previews were visually inspected.
