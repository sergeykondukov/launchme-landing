#!/usr/bin/env python3
"""Shared translations for the "LaunchMe vs X" comparison tables.

Every comparison article prints the same LaunchMe feature rows, section stripes
and table words. They are translated once and kept per locale in
  docs/comparisons/i18n/<locale>.json
so a new article only needs its own prose and competitor notes translated.

The table text is resolved through the shared dictionary
(localization/messages/<locale>.json → "messages", English → translation),
so `apply` copies these files there. It never overwrites an existing message.

Usage:
  python3 scripts/localization/comparison_i18n.py export          # build/refresh the i18n files from the dictionaries
  python3 scripts/localization/comparison_i18n.py missing [loc]   # untranslated strings, as {"loc": {"English": ""}}
  python3 scripts/localization/comparison_i18n.py merge FILE      # add {"loc": {"English": "translation"}} to the i18n files
  python3 scripts/localization/comparison_i18n.py apply           # copy the i18n files into the shared dictionaries
"""
import importlib.util
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
I18N = ROOT / "docs" / "comparisons" / "i18n"
FEATURES_EN = ROOT / "docs" / "comparisons" / "features-en.json"
MESSAGES = ROOT / "localization" / "messages"

_spec = importlib.util.spec_from_file_location("cmp_table", ROOT / "scripts" / "build-comparison-table.py")
cmp_table = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(cmp_table)

# Words the generator prints in every table (header, chips, screen-reader text).
UI = ["Feature", "Free", "Pro", *cmp_table.ICON_TEXT.values()]
# Competitor notes reused across articles ("where" a macOS feature lives).
NOTES = ["In Apps", "In Spotlight", "In system Dock"]


def locales():
    data = json.loads((ROOT / "localization" / "locales.json").read_text(encoding="utf-8"))
    items = data["locales"] if isinstance(data, dict) else data
    codes = [x if isinstance(x, str) else x.get("id") or x.get("locale") or x.get("lang") for x in items]
    return [c for c in codes if c and c != "en"]


def feature_strings():
    """{fid: {"label": English, "desc": English}} for every row a table can show."""
    en = json.loads(FEATURES_EN.read_text(encoding="utf-8"))
    hide = set(en.get("hide", []))
    out = {}
    for _, rows in cmp_table.parse_features():
        for fid, name, _plan in rows:
            if fid in hide:
                continue
            info = en["features"].get(fid, {})
            out[fid] = {"label": info.get("label", name), "desc": info.get("desc", "")}
    return out


def sections():
    return [s["title"] for s in cmp_table.DEFAULT_SECTIONS]


def english_strings():
    s = set(UI) | set(NOTES) | set(sections())
    for f in feature_strings().values():
        s.update(v for v in f.values() if v)
    return s


def load_messages(loc):
    return json.loads((MESSAGES / f"{loc}.json").read_text(encoding="utf-8"))


def i18n_path(loc):
    return I18N / f"{loc}.json"


def load_i18n(loc):
    p = i18n_path(loc)
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else {}


def flat(doc):
    """English → translation from an i18n file."""
    feats = feature_strings()
    out = {}
    for group in ("ui", "notes", "sections"):
        out.update({k: v for k, v in doc.get(group, {}).items() if v})
    for fid, tr in doc.get("features", {}).items():
        for key in ("label", "desc"):
            if tr.get(key) and fid in feats and feats[fid][key]:
                out[feats[fid][key]] = tr[key]
    return out


def build(loc, known):
    """Arrange English → translation pairs into the per-locale file layout."""
    tr = lambda s: known.get(s.strip(), "")
    feats = {}
    for fid, f in feature_strings().items():
        feats[fid] = {k: tr(v) for k, v in f.items() if v}
    doc = {
        "_about": "Translations of the LaunchMe comparison table. Built by scripts/localization/comparison_i18n.py; "
                  "edit here or merge new strings, then run `apply`. Feature ids match docs/launchme-features.md.",
        "locale": loc,
        "ui": {s: tr(s) for s in UI},
        "notes": {s: tr(s) for s in NOTES},
        "sections": {s: tr(s) for s in sections()},
        "features": feats,
    }
    I18N.mkdir(parents=True, exist_ok=True)
    i18n_path(loc).write_text(json.dumps(doc, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return doc


def cmd_export():
    for loc in locales():
        known = dict(load_messages(loc)["messages"])
        known.update(flat(load_i18n(loc)))  # keep translations added to the file before
        doc = build(loc, known)
        missing = [s for s in english_strings() if s not in flat(doc)]
        print(f"{loc}: {len(english_strings()) - len(missing)} translated, {len(missing)} missing")


def cmd_missing(only=None):
    out = {}
    for loc in [only] if only else locales():
        have = flat(load_i18n(loc))
        out[loc] = {s: "" for s in sorted(english_strings()) if s not in have}
    print(json.dumps(out, ensure_ascii=False, indent=1))


def cmd_merge(path):
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    for loc, pairs in data.items():
        known = flat(load_i18n(loc))
        known.update({k: v for k, v in pairs.items() if v})
        build(loc, known)
        print(f"{loc}: +{sum(1 for v in pairs.values() if v)}")


def cmd_apply():
    for loc in locales():
        path = MESSAGES / f"{loc}.json"
        doc = load_messages(loc)
        msgs = doc["messages"]
        added = conflicts = 0
        for en, tr in flat(load_i18n(loc)).items():
            key = en.strip()
            if key not in msgs:
                msgs[key] = tr
                added += 1
            elif msgs[key] != tr:
                conflicts += 1  # the dictionary wins; the page can override if needed
        path.write_text(json.dumps(doc, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"{loc}: +{added} added, {conflicts} kept as in the dictionary")


if __name__ == "__main__":
    args = sys.argv[1:]
    if not args:
        sys.exit(__doc__)
    if args[0] == "export":
        cmd_export()
    elif args[0] == "missing":
        cmd_missing(args[1] if len(args) > 1 else None)
    elif args[0] == "merge" and len(args) == 2:
        cmd_merge(args[1])
    elif args[0] == "apply":
        cmd_apply()
    else:
        sys.exit(__doc__)
