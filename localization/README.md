# Localization infrastructure — implementation status

Current release audit (2026-12-16): see [SEO and localization audit](../docs/seo-release-audit-2026-12-16.md).
There are now 170 canonical English sources and 167 published entries per additional locale.
All 167 entries per locale are current, including the December 16 changelog release.
Ask AI, Breaks and ChatGPT plugin are published entries in all 17 target locales, with explicit owner waivers for native/layout review.
Publishing also generates `sitemaps/sitemap-en.xml` from the current canonical source inventory.
The older counts and stage descriptions below are historical milestones, not the current release verdict.

**Ready to publish (owner decision 2026-12-04):** 90 of 93 pages are published in each of the 17 target locales (1,530 localized pages).
Privacy Policy, Terms and Refunds stay English-only by decision, with no translated URLs. Translations were **not reviewed by native speakers**:
`linguisticReview` and `layoutReview` carry an explicit `owner-waived-…` marker (never `true`), to be replaced after review.
Nothing is deployed until the branch is pushed; CI generates the localized site on every deploy (see *Publishing*).
Approved English HTML, existing scripts, Paddle integration, account/recovery flows,
pricing, downloads, redirects, robots and production sitemap are unchanged.
Do not enable production output until the remaining work below is complete.

## Audit and decisions

- Static HTML/CSS/JavaScript, no application framework. Node build scripts, Python help/FAQ generators.
- GitHub Actions builds and deploys the repository to GitHub Pages on main.
- 111 HTML files; 93 canonical indexable public pages selected by existing canonical URLs.
- English routes remain at their current addresses; no `/en/` copies.
- Eighteen locales confirmed by owner on 2026-12-02; Chinese simplified (`zh-Hans`).
- Locale identifiers, native names, direction, fallback and prefixes: `locales.json`.
- Account, Paddle and Spaces catalog/application infrastructure are deliberately excluded
  from the content renderer. They need a dedicated runtime localization adapter later.
- Prices, checkout identifiers, DMG/App Store destinations and license business rules
  stay in original sources. No duplication into locale-specific business configuration.
- Existing Analytics code is untouched. Language switch event only runs when gtag exists;
  initialization, consent and cookie rules are not changed.
- No Search Console, field CWV, CDN/firewall or keyword research access was used.
- Current robots allows crawlers. No AI training policy changes.

## Commands

Run existing generators first in a configured development environment, then:

```sh
pnpm run localization:extract
pnpm run localization:prepare
pnpm run localization:validate
pnpm run test:localization
pnpm run localization:preview
python3 scripts/localization/validate_output.py
pnpm run localization:review
```

Extraction is read-only for English pages. `source.en.json` contains per-page source hashes,
text/attribute units and a list of scripts needing runtime review. Translation units are
plain text (entities are decoded by extraction), never HTML. Markup, scripts, IDs and data attributes
are not translated. Do not edit extracted English strings to change the approved copy.

Preview output is `.localization-build/`, excluded from Git. It is **not wired to the production
build or deployment**. It contains translated pages, English pages with equivalent alternate
links, and a candidate sitemap. Overlay it onto a disposable copy of the static site and
copy the new CSS/JS resources there to preview. Production integration remains pending.
Relative assets are resolved to root-relative paths, without a production-origin base.
Local navigation is rewritten only for available equivalent pages. Original assets are shared rather than duplicated.

## Translation lifecycle

Each target locale JSON has `locale` and `pages`. Each page key is the English source filename.
A page entry has `status`, `sourceHash`, and `units` matching its source catalog entry.
Statuses: missing, draft, translated, reviewed, published, outdated. Missing pages are implicit.
Published pages require all checks explicitly true:

- `linguisticReview`
- `runtimeReview`
- `structuredDataReview`
- `businessDataReview`
- `layoutReview`

Source changes invalidate publication by hash. Missing/extra/empty units, invalid Unicode
replacement characters and changed named interpolation and printf tokens fail publication. Drafts do not
get URLs, switcher entries, hreflang or sitemap entries. Current coverage: **1,530 / 1,581 complete draft target
page translations; 0 published** (93 pages × 17 additional locales; the 51 missing are the three legal pages, kept in English by decision). No native linguistic review performed.
English remains the fallback through existing URLs, never through fake translated pages.

Add a page: create it through the existing English generators with its real canonical, run
extraction, then translate its units. Add a locale: extend locale configuration and add its
empty JSON. The inventory automatically excludes all configured locale prefixes. An engineer should review config additions before previewing.

## Implemented preview behavior

- Static HTML translation via source spans; approved source files are never serialized.
- Localized HTML lang/dir, self-canonical, social page URL, reciprocal equivalent-page
  hreflang, self-reference and x-default. Candidate sitemap has no invented lastmod.
- Crawlable keyboard-accessible language links in the footer, current-language indication.
- Query/hash preservation on manual switch, optional saved preference, preferred alternative
  highlighted on English pages. No mandatory redirect, no IP detection, no language crawling
  special cases. Explicit localized URL wins.
- Only available equivalents are offered; English-only links remain functional.
- Shared sales/download/custom-protocol URLs remain unchanged.

## Safety and validation

`approved-source.sha256.json` freezes existing HTML, browser scripts, account source,
Paddle/account builders, redirects and public configuration. Tests compare exact bytes;
update this baseline only after reviewing an intentional approved change. CI runs checks
before the original build. This protects source integrity, **not a live Paddle transaction**.
No real purchase was attempted; no Paddle environment or token changed.

Tests cover source preservation, protected link/script integrity in translated output,
canonical/hreflang generation, navigation query/hash, missing/extra/empty translations,
stale source, review gates, draft exclusion, source offset accuracy and script exclusion.

## Remaining work required by the supplied specification

1. Translate all source pages and establish the multilingual terminology glossary using
   actual application terminology. No access to application strings was provided.
2. Extract/localize runtime messages (cookie consent, help search, generated content,
   account, checkout status UI) through dedicated adapters without altering checkout logic.
3. Translate/validate JSON-LD strings and page-specific URLs, social locale metadata,
   media text/captions and locale keyword hypotheses. JSON-LD text is now extracted and localized separately from executable scripts;
   content and schema still need editorial review before publication.
4. Add automated runtime-message completeness, structured-data validation, plural rules,
   placeholder types beyond `{{...}}`, internal-link graph and HTTP status checks.
5. Complete native and legal review, screenshot/mobile QA, runtime browser switching and
   consent/analytics QA, and before/after performance measurement. No performance gain claimed.
6. Validate candidate sitemap against actual deployed routes, integrate generated output
   after existing generators, stage without indexing, review and approve production release.
7. Extend sales regression testing to sandbox checkout and app callbacks in an authorized
   configured environment. Do not change checkout locale/currency or region from site language.

## Publishing

```sh
python3 scripts/localization/prepare.py --publish   # mark complete pages published (owner-waived reviews); also refreshes text from messages/
python3 scripts/localization/publish.py             # production build into .localization-publish/ (validated)
python3 scripts/localization/serve.py --production --port 3003   # serve it exactly as deployed (indexable, real robots.txt)
python3 scripts/localization/check_production.py --origin http://127.0.0.1:3003   # 200/canonical/hreflang/internal-link audit of every sitemap URL
```

- CI (`deploy-github-pages.yml`) runs `publish.py --into-site .` after `pnpm run build`, before uploading the Pages artifact. The generated files are never committed.
- Output: `/de/…`, … localized pages, English pages with hreflang + language switcher, shared-script copies in `localized-assets/`,
  and per-language sitemaps `/sitemaps/sitemap-<prefix>.xml` listed in `/sitemaps/index.xml` (referenced from `robots.txt`; the existing
  `/sitemap.xml` and help sitemap are unchanged). No invented `lastmod`.
- A published page whose English source changed is **skipped** (English fallback, no hreflang, no sitemap entry) with a CI warning;
  it never blocks a deploy. Re-run `prepare.py` after adding translations to refresh it.
- Edit a published translation: change `messages/<locale>.json` (or a `pageOverrides` entry) and run `prepare.py`. Once a native reviewer
  sets `linguisticReview: true` on a page, `prepare.py` stops overwriting that page — edit it in `<locale>.json` instead.
- The English generators change a few tracked files during `pnpm run build` (cookie-consent tag order, Spaces cards). Those regenerated
  files are committed so Git matches what CI deploys; if `build` changes tracked files again, commit them and re-run `catalog.py` + `prepare.py`.

## Translating pages in bulk

Day-to-day translation uses plain dictionaries (`messages/<locale>.json`, English string -> translation), shared between pages:

```sh
python3 scripts/localization/page_batch.py dump <page-prefix>          # untranslated strings, numbered once for all locales
python3 scripts/localization/page_batch.py merge <page-prefix> <json>   # {"de": {"1": "..."}, ...}; adds only absent messages
python3 scripts/localization/missing.py                                # what is still missing
python3 scripts/localization/prepare.py                                # rebuild coverage.json
```

`merge` validates placeholders and empty values and never overwrites an existing translation. Source strings are split around
inline code/labels; a translation must keep the same number of fragments as the source, otherwise later fragments shift.
Product and feature names (LaunchMe, Spaces, Workflows, Clipboard, Hot Corners, ...) stay in English.
**The preview builds once at start-up: restart `localization:review` (port 3001) after adding translations.**

## Blog comparison table

`js/comparison-table.js` renders the feature table from `blog/data/comparison-data.json` using absolute paths, so it also works under
`/<locale>/blog/`. On non-English pages it reads `blog/data/comparison-i18n.json` (caption, header, Yes/PAID labels and the
translated feature names for each locale, keyed by `<html lang>`) and falls back to English for missing keys.
Adding a feature row or locale means updating that file. English pages behave exactly as before.

## Analytics by language

- `content_language` is attached to the existing GA4 `config` call in each localized copy of `cookie-consent.js` (only after consent, as before).
  Language stays a separate dimension from country and currency, which GA derives itself.
- `language_switch` (`previous_language`, `target_language`) fires on manual switcher clicks when `gtag` exists.
- `locale_suggestion_shown` / `locale_suggestion_accepted` (`previous_language`, `target_language`) fire from a small dismissible banner.
  It appears only on English pages when the browser language (or saved choice) matches a published translation, is added by JS (no crawler-visible content),
  is written in the target language, never redirects, and remembers dismissal in `localStorage`. Country/IP is not used.
- Register `content_language` as a GA4 custom dimension to report by it. No purchase or checkout tracking was changed.

## Checkout

`/paddle/` and `/account/` are protected: they are never localized, stay English and keep working as today (the app opens them; no website page links to them).
Checkout language, currency and region are not derived from the site language.

## Official references consulted

- https://developers.google.com/search/docs/specialty/international/managing-multi-regional-sites
- https://developers.google.com/search/docs/specialty/international/localized-versions
- https://developers.google.com/search/docs/appearance/ai-features

Separate language URLs and reciprocal equivalents follow Google's guidance. No mandatory
language redirect is implemented. AI discovery uses ordinary accessible static content;
no special AI text, fake schema, llms.txt ranking claims or training policy changes.

## Stage 2 — shared translations and safe review

- Reusable dictionaries in `messages/<locale>.json`; `prepare.py` resolves complete pages,
  preserves surrounding whitespace and refuses to overwrite reviewed/published entries.
- Coherent entity extraction: `Apps &amp; files` is one decoded unit, not three fragments.
- Generated locale-specific cookie/menu scripts translate only known text surfaces.
  Source adapters fail if expected source text disappears. Approved original scripts stay intact.
- Original and 17 generated cookie scripts pass behavioral checks: no analytics before
  consent or after rejection, acceptance loads analytics, withdrawal disables it and reloads.
- Preview includes translated/reviewed drafts only with noindex; its sitemap is empty and
  no hreflang advertises drafts. Production selection still requires publication review gates.
- `localization:review` serves a local overlay at `127.0.0.1:3001`, sends X-Robots-Tag noindex,
  and blocks directory listings and private/source directories. No production files change.
- Browser check: German mobile menu open/close labels, German rejection of analytics,
  French switch preserving query/hash, self-canonical, HTML lang, no horizontal overflow
  at the browser's default viewport; zero analytics scripts after rejection.
- Still pending: remaining pages, native review, page-language analytics and production export.

## Stage 3 — Pricing pilot, structured data and commerce regression checks

- Complete Pricing drafts in German, French and Russian, retaining original amounts,
  currency, trial/refund terms, download destinations and all commerce code.
- Contextual message overrides distinguish the navigation label “Support” from the feature
  statement “Support 18 languages”; source matching invalidates stale overrides.
- JSON-LD text extraction supports nested objects/arrays and feature lists. JSON strings
  are encoded separately from HTML, including safe handling of script-closing text.
- Page/Article identities and language metadata localize without changing software,
  publisher or offer identities. Shared offer data is protected by regression signatures.
- Locale-specific Open Graph locale metadata; actual page title/description are translated.
- Every generated copy is compared against its English source for prices, protected
  destinations, inline executable scripts and structured offers. Mismatches fail the build.
- Candidate glossary: `glossary.json`, 23 terms. Application terminology remains unverified;
  missing translations are explicit null values, not invented terminology.
- 22 tests pass. HTTP verification checks all 22 current review pages and dependencies
  (66 URLs), noindex headers, and private/missing path 404 responses.
- Browser Pricing QA: Russian amounts and download links match source. Horizontal overflow
  at 390px was found and corrected using wrapping/flexible grids only on non-English pages.
  English appearance and approved source CSS are unchanged. German mobile Pricing also checked.
- Field performance, native/legal review, sandbox purchase and full application localization
  remain unverified. No published language URL or production deployment is claimed.

Next development batches: remaining Pricing locales; home/product pages; help articles;
blog/changelog; legal documents; account and checkout status adapters; release packaging,
full browser QA and performance measurement. The `coverage.json` report lists missing page
units per language. Neither commit nor local review constitutes production publication.

## Footer language picker

The language picker is now the last item of the footer Menu column, using native details/summary
and the existing flag assets. The full 18-language list uses native names, real links for
available equivalents, and disabled labels for missing translations. It closes on Escape
and outside click. All 93 canonical English pages receive the picker in generated output;
the approved source HTML remains byte-for-byte unchanged. Local review includes 113 pages
(93 English + 20 translated drafts). Placement, loaded flags and Escape were browser-verified.
Four additional tests cover placement, unavailable routes, assets and footerless fallback.

## Pricing locale completion

Support and Pricing now both have complete drafts for all 17 target locales (34 total).
The local overlay has 127 pages including 93 English originals with the footer picker.
All Pricing variants retain the existing currency, price amounts, 3-Mac limit,
14-day refund promise and 7-day trial wording where present in the original plan.
Automated factual checks cover those numbers and the declared interface counts.
Native review is still pending; no translations were marked published.

## Press assets and slider accessibility

Press Assets now has complete metadata, JSON-LD descriptions, captions, alt text and download
labels in all 17 target locales, with original PNG download assets retained. CollectionPage
schema receives its translated page URL and inLanguage while publisher identity is unchanged.
Source-derived shared slider scripts can now localize their generated slide labels without
changing the approved original JavaScript. Source phrase drift fails the adapter.
The review overlay currently has 144 HTML pages (93 English + 51 translated drafts).

## Music locale completion

Music now has complete drafts in all 17 locales, including metadata, image descriptions,
credits and all twelve widget-preview labels. The known Vinyl/Full Screen Art/Particles/
Glowing Beats style names and artist/track titles are preserved. Dedicated generated Music
scripts translate both playback states and numbered widget controls; original playback code
and assets remain unchanged. Browser QA verified Russian Play/Pause labels and all twelve
localized widget navigation buttons. Twenty-nine tests include syntax checks of generated
cookie/menu/slider/music scripts for all locales. Native and legal review remain pending.
Current overlay: 161 HTML pages (93 English + 68 target drafts), noindex only.

## Russian home page and FAQ consistency

Russian home page copy, all feature descriptions, language names/flags, metadata and the
sixteen existing FAQ answers are translated. Structured FAQ answers are derived from the
corresponding complete visible translations; incomplete answer text cannot silently create
a translated schema answer. This avoids maintaining an independent duplicate of long FAQ
translations. Other JSON-LD descriptions remain explicit translation units.

Generated Dock scripts localize See more/less and slideshow states while leaving original
source scripts intact. Browser checks verified Russian home navigation, FAQ expansion,
self-canonical, HTML lang, and no page/heading overflow at 390px with whole-word wrapping.
Current preview: 162 HTML pages; 69 complete translated drafts. No publication/native review.

## German and French home pages

Complete German and French home drafts include feature copy, all sixteen visible FAQ
answers, derived equivalent FAQ schema, metadata, alt text and supported-language names.
Generated Dock controls have localized state labels. Preview: 164 pages (93 English + 71
translated drafts). All tests pass; professional linguistic review is still pending.

## Spaces theme localization

Spaces Themes is translated for all 17 locales, including installation steps, metadata,
image descriptions and catalog labels. Original theme names, author names, file extensions,
Download attributes and actual download destinations remain unchanged. The commerce
regression signature now also rejects changed downloadable assets or filenames.
Preview has 181 pages (93 English + 88 translated drafts).

## One reusable footer across every generator

`partials/footer.html` is the only footer markup source. `scripts/shared-footer.mjs` reads
it and resolves the download URL from the existing site configuration. Both the marketing
footer generator and Python help generator now consume that same source. The marketing
generator discovers pages automatically instead of maintaining a 30-page allowlist.

Localization compiles the shared footer once per locale from the common message dictionary.
Per-page translation resources no longer contain copied footer strings. Internal links and
the current-page picker are supplied by the common renderer. Footer edits therefore do not
invalidate independently translated page copy; the page source hash excludes this component.
The original approved footer template has its own integrity hash.

Before migrating hashes, every original full-file safety hash was verified. All English
source pages, Paddle flows and redirects remain unchanged. Integration tests rebuild the
entire Direct Help Center in a temporary directory and compare every generated HTML file
byte-for-byte to the existing English output. Thirty-nine tests pass, including reuse,
source integrity, missing shared translations and automatic page discovery.

Commands: `node scripts/build-footers.mjs --check` checks all consumers; normal
`pnpm run build:footers` updates them from the one template. No manual page-level footer
editing is needed. Current preview: 183 HTML pages, 90 translated drafts.

## German/French Dock and Notch completion

Complete Dock and Notch drafts now exist in Russian, German and French. They include
metadata, feature text, accessible control labels, supported-language names and complete
FAQ answers with corresponding JSON-LD. The shared footer is reused unchanged.
Browser QA verified the German Dock slideshow state label and French Notch display picker.
Both tested pages have no horizontal page/heading overflow at 390px. Automated coverage
checks now require all eight initial public pages for these three priority locales.
Current preview: 187 HTML pages (93 English + 94 translated drafts).

## Page-by-page rollout: Dock in every locale

From this stage, finish each page across all 17 target locales before starting the next
page. Dock now has complete drafts in every supported locale, including all feature
sections, FAQ answers and matching JSON-LD, metadata, image descriptions, language names,
and runtime slideshow/expansion controls. Brazilian and European Portuguese have separate
copy. The shared footer is reused; all 18 Dock language choices are available in its Menu.

Coverage checks require a complete Dock resource and translated runtime controls in every
locale. Browser checks verified the Japanese slideshow pause/play state, the Japanese
desktop footer columns sharing one row, and the Hindi-to-Polish footer language transition.
Japanese, Hindi and Polish have no page or heading overflow at 390px. Forty localization
tests pass, including protected English source, Paddle, sale redirects and download data.

Current preview: 201 HTML pages (93 English + 108 translated drafts), available through
the running local review server at http://127.0.0.1:3001/. Preview remains noindex; no
production publication or native-speaker approval is implied. The next page package is
Notch across the remaining 14 target locales (Russian, German and French already exist).

## Notch in every locale

Notch now has complete drafts in all 17 target locales (the remaining 14 added to the
existing Russian, German and French), including metadata, feature copy, FAQ answers with
matching JSON-LD and runtime controls. Coverage tests require Dock and Notch for every
locale. Validation: 122 complete translated drafts; 40 tests pass. Still noindex preview
only; native review pending.


## Automatic blog catalogs

`pnpm run build:blog` discovers indexable canonical article pages directly in
`blog/*.html` and rebuilds the English cards and sidebar. It runs at the end of
`pnpm run build`. A page with `noindex` is excluded. Articles require a heading,
description, publication/update dates and visible date metadata. Titles use the
Article headline, falling back to the visible heading. Cover images use
Article structured data, Open Graph, the first main-content image or the shared
site preview, in that order. Articles sort by publication date, newest first.

Localization rebuilds each catalog from that locale's actual generated article
pages. Titles, descriptions and visible date/read-time labels reuse the article's
translations; the shell's read label remains translated separately. A missing or
unpublished translation is not linked as an English fallback. No browser-side
translation or JavaScript is needed to see the complete catalog.

`BLOG_CARDS` and `BLOG_SIDEBAR` comment regions are generated. They are excluded
from shell translation units and source hashes, so adding or translating an
article does not invalidate every blog index. Edit the article and its translation
resources, then build; do not manually edit catalog cards. The build validates
that both generated regions contain exactly one link to every available article.
Regression checks: `pnpm run test:blog` and the production localization tests.
