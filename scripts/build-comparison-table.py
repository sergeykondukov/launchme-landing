#!/usr/bin/env python3
"""Build the full static comparison table for a "LaunchMe vs X" blog article.

Sources:
  docs/launchme-features.md         every LaunchMe feature with its Free / Pro plan
  docs/comparisons/features-en.json English labels, descriptions and group names
  docs/comparisons/<competitor>.json the competitor column (anything missing = red "No")

The table is written into the article between
  <!-- comparison-table:start --> and <!-- comparison-table:end -->
and a one-line count between
  <!-- comparison-summary:start --> and <!-- comparison-summary:end -->.

Static HTML (not JS) so search engines and AI crawlers can read it.

Usage: python3 scripts/build-comparison-table.py macos-apps

Translations: feature rows, section stripes and table words are translated once
for every locale in docs/comparisons/i18n/<locale>.json. After adding features,
run scripts/localization/comparison_i18n.py export / missing / merge / apply.
Only the article's prose and its competitor notes need translating per article.
"""
import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FEATURES_MD = ROOT / "docs" / "launchme-features.md"
FEATURES_EN = ROOT / "docs" / "comparisons" / "features-en.json"

ROW_RE = re.compile(r"^\| ([A-E]\d+[a-z]?) \| (.+?) \| (.*?) \| (.*?) \|\s*$")
GROUP_RE = re.compile(r"^## ([A-E]\d+)\. ")


def parse_features():
    """Return [(group_key, [(id, name, plan), ...]), ...] in document order."""
    groups, current = [], None
    for line in FEATURES_MD.read_text(encoding="utf-8").splitlines():
        if line.startswith("# F."):
            break  # "not built yet" and helper sections follow
        if line.startswith("# E."):
            current = ("E", [])
            groups.append(current)
            continue
        m = GROUP_RE.match(line)
        if m:
            current = (m.group(1), [])
            groups.append(current)
            continue
        m = ROW_RE.match(line)
        if m and current:
            current[1].append((m.group(1), m.group(2).strip(), m.group(4).strip()))
    return groups


# Category stripes and their order. One continuous list per category; the
# smaller groups from the .md (A1, A2, ...) only set the order inside it.
# A competitor JSON can override this with "sections" (e.g. a Dock app
# comparison would put Dock first).
DEFAULT_SECTIONS = [
    {"title": "Launcher", "groups": ["A1", "A2", "A3", "A4", "A5", "A6", "A7", "A8", "A9", "A11", "A12"]},
    {"title": "Dock", "groups": ["B1", "B2", "B3", "B4", "B5", "B6", "B7"]},
    {"title": "Notch and Dynamic Island", "groups": ["C1", "C2", "C3", "C4", "C5", "C6", "C7", "C8", "C9", "C10", "C11"]},
    {"title": "Music player", "groups": ["A10"]},
    {"title": "Business widgets", "groups": ["D1", "D2", "D3"]},
    {"title": "Platform", "groups": ["E"]},
]


def launchme_plan(fid, plan):
    """Normalize the plan column to Free / Pro / Yes."""
    if plan.startswith("Free"):
        return "Free", None
    if plan.startswith("Pro") or plan == "":
        return "Pro", None  # empty = Business metrics, all Pro
    return "Yes", None


ICON_TEXT = {"yes": "Yes", "no": "No", "partial": "Partly", "unknown": "Not confirmed"}


def icon(state):
    """Round status icon; the word stays in the HTML for screen readers and crawlers."""
    return (f'<span class="cmp-icon cmp-icon--{state}" aria-hidden="true"></span>'
            f'<span class="visually-hidden">{ICON_TEXT[state]}</span>')


def chip(label):
    return f'<span class="cmp-chip cmp-chip--{label.lower()}">{label}</span>'


def plan_cell(label, title=None):
    """LaunchMe column: check + Free / Pro chips, red cross for No, or a short note."""
    t = f' title="{html.escape(title)}"' if title else ""
    if label == "No":
        return f'<td><span class="cmp-cell">{icon("no")}</span></td>'
    if label in ("Free", "Pro", "Free / Pro", "Yes"):
        chips = "".join(chip(c) for c in label.split(" / ") if c in ("Free", "Pro"))
        return f'<td><span class="cmp-cell"{t}>{icon("yes")}{chips}</span></td>'
    return f'<td><span class="cmp-cell cmp-cell--stacked">{icon("partial")}<span class="cmp-note">{html.escape(label)}</span></span></td>'


def competitor_cell(value):
    """Competitor column: icon, an optional Free / Pro chip ("plan"), and a short note."""
    state = value.get("state", "no")
    text = value.get("text")
    plan = value.get("plan")
    if plan and plan not in ("Free", "Pro"):
        raise SystemExit(f"plan must be Free or Pro, got {plan!r}")
    head = icon(state) + (chip(plan) if plan and state in ("yes", "partial") else "")
    if state in ("partial", "unknown") and not text and not value.get("paid"):
        text = ICON_TEXT[state]
    if not text:
        return f'<td><span class="cmp-cell">{head}</span></td>'
    if head != icon(state):
        head = f'<span class="cmp-cell__head">{head}</span>'
    # Note goes under the icon so the icon stays centered like in other rows.
    return (f'<td><span class="cmp-cell cmp-cell--stacked">{head}'
            f'<span class="cmp-note">{html.escape(text)}</span></span></td>')


def feature_th(label, desc):
    d = f'<span class="cmp-desc">{html.escape(desc)}</span>' if desc else ""
    return f'<th scope="row"><span class="cmp-feature">{html.escape(label)}</span>{d}</th>'


def sync_faq_schema(page):
    """Copy the visible FAQ (h3 + p inside .blog-faq) into the FAQPage JSON-LD,
    so the schema always matches the text on the page."""
    faq = re.search(r'<section class="blog-faq">(.*?)</section>', page, re.S)
    ld = re.search(r'(<script type="application/ld\+json">)(.*?)(</script>)', page, re.S)
    if not faq or not ld:
        return page
    strip = lambda t: html.unescape(re.sub(r"<[^>]+>", "", t)).strip()
    pairs = re.findall(r"<h3>(.*?)</h3>\s*<p>(.*?)</p>", faq.group(1), re.S)
    data = json.loads(ld.group(2))
    nodes = data.get("@graph", [data])
    for node in nodes:
        if node.get("@type") == "FAQPage":
            node["mainEntity"] = [
                {"@type": "Question", "name": strip(q),
                 "acceptedAnswer": {"@type": "Answer", "text": strip(a)}}
                for q, a in pairs
            ]
    body = json.dumps(data, ensure_ascii=False, indent=2)
    body = "\n" + "\n".join("    " + line for line in body.splitlines()) + "\n    "
    return page[:ld.start(2)] + body + page[ld.end(2):]


def build(slug):
    comp = json.loads((ROOT / "docs" / "comparisons" / f"{slug}.json").read_text(encoding="utf-8"))
    en = json.loads(FEATURES_EN.read_text(encoding="utf-8"))
    # "hide" in features-en.json drops rows from every article, "exclude" only from this one.
    exclude = set(comp.get("exclude", [])) | set(en.get("hide", []))
    values = comp.get("values", {})

    groups = dict(parse_features())
    sections = comp.get("sections", DEFAULT_SECTIONS)
    placed = {g for sec in sections for g in sec["groups"]}
    unplaced = [g for g in groups if g not in placed]
    if unplaced:
        sys.exit(f"Groups not placed in any section: {', '.join(unplaced)}")

    def stripe(title):
        return f'<tbody>\n<tr class="cmp-section"><th colspan="3" scope="colgroup">{html.escape(title)}</th></tr>'

    out, total, free, comp_has, missing_en = [], 0, 0, 0, []
    # Features the competitor gets from somewhere else (e.g. Spotlight or the
    # system Dock for Apps) are counted apart, so the summary stays honest.
    elsewhere = {}
    for sec in sections:
        rows = [r for g in sec["groups"] for r in groups.get(g, []) if r[0] not in exclude]
        if not rows:
            continue
        out.append(stripe(sec["title"]))
        for fid, name, plan in rows:
            info = en["features"].get(fid)
            if info is None:
                missing_en.append(fid)
                info = {}
            label = info.get("label", name)
            plan_label, plan_title = launchme_plan(fid, plan)
            value = values.get(fid, {"state": "no"})
            # Paid for them but free in LaunchMe: orange, not green.
            if value.get("state") == "yes" and value.get("plan") == "Pro" and plan_label == "Free":
                value = {**value, "state": "partial", "paid": True}
            total += 1
            free += plan_label == "Free"
            if value.get("state") in ("yes", "partial"):
                if value.get("where"):
                    elsewhere[value["where"]] = elsewhere.get(value["where"], 0) + 1
                else:
                    comp_has += 1
            out.append(f'<tr id="f-{fid.lower()}">{feature_th(label, info.get("desc", ""))}'
                       f'{competitor_cell(value)}{plan_cell(plan_label, plan_title)}</tr>')
        out.append("</tbody>")

    extra = comp.get("extra")
    if extra:
        out.append(stripe(extra["group"]))
        for r in extra["rows"]:
            out.append(f'<tr>{feature_th(r["label"], r.get("desc", ""))}{competitor_cell(r["competitor"])}{plan_cell(r["launchme"])}</tr>')
        out.append("</tbody>")

    name = comp["name"]
    table = (
        '<div class="blog-comparison-table-wrap">\n'
        '<table class="blog-comparison-table blog-comparison-table--full">\n'
        f'<caption>Every LaunchMe feature compared with {html.escape(name)}</caption>\n'
        f'<thead><tr><th scope="col">Feature</th><th scope="col">{html.escape(comp["column"])}</th><th scope="col">LaunchMe</th></tr></thead>\n'
        + "\n".join(out) + "\n</table>\n</div>"
    )
    # One plain sentence (no inline tags) so it translates as a single unit.
    summary = (f"The table lists {total} LaunchMe features, and {free} of them are free. "
               f"{html.escape(name)} itself has {comp_has} of them, fully or in part.")
    if elsewhere:
        names = comp.get("elsewhere", {})
        parts = [f"{n} in {html.escape(names.get(w, w))}" for w, n in elsewhere.items()]
        joined = parts[0] if len(parts) == 1 else ", ".join(parts[:-1]) + " and " + parts[-1]
        summary += f" Another {sum(elsewhere.values())} are built into other parts of macOS: {joined}."
        

    article = ROOT / comp["article"]
    page = article.read_text(encoding="utf-8")
    for marker, content in (("comparison-table", table), ("comparison-summary", summary)):
        pat = re.compile(rf"(<!-- {marker}:start -->)(.*?)(<!-- {marker}:end -->)", re.S)
        if not pat.search(page):
            sys.exit(f"Marker <!-- {marker}:start/end --> not found in {article}")
        page = pat.sub(lambda m: f"{m.group(1)}\n{content}\n{m.group(3)}", page)
    page = sync_faq_schema(page)
    article.write_text(page, encoding="utf-8")

    print(f"{article.relative_to(ROOT)}: {total} features, {free} free, {name} has {comp_has}, elsewhere {elsewhere}")
    if missing_en:
        print("No English text in features-en.json for:", ", ".join(missing_en))


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    build(sys.argv[1])
