# Incremental production build

GitHub Pages runs `pnpm run build:ci`. The normal `pnpm run build` command remains
available for regenerating English authoring sources.

The CI command generates the production site once. On a cold cache it runs unit
checks first, builds the site, and runs publication contract tests against that
same production output through `LOCALIZATION_TEST_BUILD`. Those tests no longer
create a second complete localized site in CI.

## What is reused

Disposable results live in `.site-cache/`, which is ignored by Git and excluded
from the public artifact. GitHub Actions restores the previous successful build
cache and saves the next cache only after the build and checks succeed.

Each localized page depends on:

- The actual English HTML after static generators finish.
- Its own translation entry, publication status and review flags.
- Locale configuration and the languages available for that page.
- The translated shared footer when the page uses it.
- The localized runtime assets used by that page.
- Availability of the internal routes it links to, including structured data.

Translation dictionaries are not treated as one dependency of every page.
Adding a changelog message does not invalidate pages that never use that message.
Changing a single published translation normally renders one page. Changing an
English article and its translations renders that article's language variants.
A publication-status change also updates incoming localized links and hreflang.

The blog index depends on its locale's article outputs. Features search depends
on the pages linked by its feature cards. These derived results start from raw
page output, so repeated builds do not append search text or duplicate cards.

Static generators use conservative groups. A DMG/appcast change runs the download
builder; a changelog change runs the changelog generator and shared HTML
normalizers only for that page; article changes also update the blog catalog.
`SITE_BUILD_PAGES` limits shared normalizers to affected English files, so a
partial build cannot rewrite unrelated feature pages while adjusting tag order. Broader marketing,
help, template or generator changes rerun the relevant conservative generator
group. Localized HTML still reuses results when those generators produce the same
inputs. Changes to Python build/validation code, workflow or runtime versions
invalidate the cache. Node generator changes rerun generators and unit checks;
their actual resulting HTML determines which locale pages need rendering.

Account and Paddle browser configuration is generated on every run with the
current environment. These files and the versioned/stable DMG payloads are never
stored in the build cache. The stable download is recreated and checked against
the current appcast every time.

## Checks that still run

Existing unit and corpus checks have separate input signatures. Tests of required
pages, translation facts, native-review rules, footers and runtime translations
rerun when their actual source pages, translation entries or messages change.
Unknown test modules conservatively depend on the complete input inventory.
Changing build code or using a cold cache runs every test again.
Small publication contract tests also run every time, including robots.txt
sitemap references, sitemap files, protected routes and representative SEO tags.

Every build checks the complete canonical/hreflang graph, sitemap uniqueness and
target existence, required public dependencies, publication policy, blog catalog
coverage and the Pages artifact size budget. Unchanged page metadata is reused
only when the HTML and referenced JS/CSS dependencies still match their checksums.
Changed or deleted dependencies force checks of their consuming pages.

Packaging reuses normalized HTML and media-reference scans for unchanged files.
It still computes the complete public file set, prunes unused media, copies the
current payloads and enforces the overall size budget. GitHub Pages receives a
complete artifact, not a patch containing only changed files.

Input discovery and checksum comparisons still inspect the repository. They are
needed to detect edits, additions and deletions; they do not rerender or repeatedly
parse every translated page.

## Failure and full rebuild behavior

A missing, invalid or incompatible cache falls back to a full build. Every cached
blob is checked before reuse. A missing/damaged page blob regenerates that page;
a damaged generator output reruns the conservative generator group. Deleted
source files are never restored over an intentional source deletion. Old generated
pages are removed through the output manifest.

Failed builds do not save a new successful baseline. Shared graph checks and
artifact-budget checks also run on warm builds. Protected legal and checkout
routes remain English-only. Outdated published translation hashes fail the CI
preflight instead of silently removing those translations from the release.

To force all generation and checks:

```sh
python3 scripts/build_incremental.py --full
```

The Actions manual workflow also has a `full_rebuild` checkbox. Local benchmarking
can use `--no-package` and `--no-tests`; page and graph validation still run, and a
cache without successful unit checks cannot bypass those checks in normal CI.

The summary log and `.site-cache/report.json` record generator selection, rendered
and reused pages, detailed/reused validations, packaging normalization counts and
elapsed time. Regression checks are available through `pnpm run test:incremental`.
