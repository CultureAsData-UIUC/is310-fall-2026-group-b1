"""Validate the Greek myth dataset and audit it against Theoi.com.

Usage (from the project folder):
    python scripts/myth_audit.py            # validate, summarise, audit Theoi (uses cache)
    python scripts/myth_audit.py --offline  # skip Theoi; validate and summarise only
    python scripts/myth_audit.py --refresh  # re-download Theoi pages instead of using the cache

Outputs:
    output/validation_report.txt   problems found in the two CSV files 
    output/theoi_audit.csv         one row per version that has a Theoi page
    output/theoi_cache/            downloaded Theoi pages (so we only fetch each page once)
"""

import argparse
import csv
import html
import re
import time
import urllib.request
from collections import Counter, defaultdict
from pathlib import Path

try:
    from rich.console import Console
    from rich.table import Table
except ImportError:  # the script still works without rich, just less pretty
    Console = None
    Table = None

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
OUT = ROOT / "output"
CACHE = OUT / "theoi_cache"
THEOI = "https://www.theoi.com/"

# Controlled vocabularies. Changing these is an interpretive decision, so they live
# in one place and the README explains each value.
VOCAB = {
    "transgressor_status": {"mortal", "hero", "demigod", "titan", "giant", "nymph", "satyr"},
    "source_language": {"Greek", "Latin"},
    "period": {"archaic", "classical", "hellenistic", "roman_imperial"},
    "narrative_frame": {
        "poet_narration", "character_narration", "exemplum_in_speech", "lyric_narration",
        "choral_ode", "dramatic_plot", "philosophical_argument", "mythographic_summary",
        "local_tradition",
    },
    "locus_confidence": {"high", "medium", "low"},
    "function_code": {
        "RESPECT_GODS", "MORTAL_LIMITS", "XENIA", "JUSTICE", "GRATITUDE", "SELF_RESTRAINT",
        "SEXUAL_NORMS", "KINSHIP", "GENDER_ROLES", "WORK_ETHIC", "POLITICAL_ORDER",
        "EXPLAIN_SUFFERING", "ETIOLOGY", "CONSOLATION_PERSUASION", "DIVINE_ARBITRARINESS",
    },
    "evidence_type": {"explicit_in_text", "implied_in_text", "scholarly", "compiler_inference"},
    "confidence": {"high", "medium", "low"},
    "contested": {"yes", "no"},
}

VERSION_REQUIRED = [
    "version_id", "myth_id", "myth", "figures", "transgression", "transgressor_status",
    "punisher", "punishment", "source_author", "source_work", "source_locus",
    "source_language", "approx_date", "period", "genre", "narrative_frame", "locus_confidence",
]
CLAIM_REQUIRED = ["claim_id", "version_id", "function_code", "claim", "evidence_type",
                  "interpreter", "confidence", "contested"]

# How Theoi names the works we cite (Theoi often uses Latin or Greek titles).
WORK_ALIASES = {
    "Library": ["Bibliotheca", "Library"],
    "Library (Epitome)": ["Bibliotheca E", "Epitome", "Bibliotheca"],
    "Olympian 1": ["Olympian Ode 1", "Olympian 1"],
    "Pythian 2": ["Pythian Ode 2", "Pythian 2"],
    "Pythian 3": ["Pythian Ode 3", "Pythian 3"],
    "Isthmian 7": ["Isthmian Ode 7", "Isthmian 7"],
    "Ode 11": ["Fragment 11", "Ode 11", "Epinician 11"],
    "Hymn 6 (to Demeter)": ["Hymn 6", "Hymn to Demeter"],
    "Description of Greece": ["Description of Greece", "Guide to Greece"],
    "Histories": ["Histories"],
    "Oedipus Tyrannus": ["Oedipus the King", "Oedipus Tyrannus", "Oedipus Rex"],
}
AUTHOR_ALIASES = {
    "Apollodorus": ["Pseudo-Apollodorus", "Apollodorus"],
    "[Aeschylus]": ["Aeschylus"],
    "Antoninus Liberalis": ["Antoninus Liberalis"],
}

# The name each figure goes by on Theoi (Greek spellings), used to check whether the
# page actually discusses this myth and not just links to it from the menu.
THEOI_NAMES = {
    "M01": ["Prometheus"], "M02": ["Pandora"], "M05": ["Tityos"], "M07": ["Niobe"],
    "M08": ["Arakhne", "Arachne"], "M09": ["Lykaon", "Lycaon"], "M11": ["Polyphemos"],
    "M14": ["Aktaion", "Actaeon"], "M15": ["Pentheus"], "M16": ["Lykourgos"],
    "M17": ["Bellerophon"], "M18": ["Phaethon"], "M20": ["Marsyas"], "M21": ["Midas"],
    "M22": ["Salmoneus"], "M23": ["Aias", "Ajax"], "M25": ["Agamemnon"],
    "M26": ["Asklepios", "Asclepius"], "M27": ["Koronis", "Coronis"],
    "M28": ["Hippolytos", "Hippolytus"], "M30": ["Orion"], "M31": ["Erysikhthon"],
    "M32": ["Kassiepeia", "Cassiopeia", "Cassiope", "Cassiepi"], "M33": ["Oineus", "Meleagros"],
    "M36": ["Aloadai", "Otos", "Ephialtes"], "M37": ["cattle", "Kine", "kine"],
    "M39": ["Minos"], "M40": ["Admetos", "Admetus"], "M42": ["Io "], "M43": ["Kallisto"],
    "M44": ["Narkissos"], "M45": ["Minyad"], "M46": ["Proitid", "Proetid", "Proitos"],
    "M49": ["Aglauros"],
    # Myths with no linked page. These names are used to look for the story on other pages.
    "M03": ["Tantalos", "Tantalus"], "M04": ["Sisyphos", "Sisyphus"], "M06": ["Ixion"],
    "M10": ["Baucis", "Baukis", "Philemon"], "M12": ["suitors", "wooers"],
    "M13": ["Paris", "Alexandros"], "M19": ["Ikaros", "Icarus"], "M24": ["Aias", "Ajax"],
    "M29": ["Thamyris"], "M34": ["Laomedon"], "M35": ["Eurytos", "Eurytus"],
    "M38": ["Aigisthos", "Aegisthus"], "M41": ["Keyx", "Ceyx", "Alkyone", "Alcyone"],
    "M47": ["Pamphylian"], "M48": ["Oidipous", "Oedipus"], "M50": ["Thyestes"],
}

# Pages searched when a version has no page of its own: the Olympian gods' main pages,
# their "Wrath", "Myths" and "Loves" pages, and the Underworld pages. Theoi has no "Wrath of Zeus" page.
SEARCH_PAGES = [
    "Olympios/Zeus.html", "Olympios/ZeusLoves.html", "Olympios/ZeusLoves2.html",
    "Olympios/ZeusLoves3.html", "Olympios/Hera.html", "Olympios/HeraWrath.html",
    "Olympios/Apollon.html", "Olympios/Poseidon.html", "Olympios/Athena.html",
    "Olympios/AthenaWrath.html", "Olympios/Artemis.html", "Olympios/ArtemisWrath.html",
    "Olympios/ArtemisWrath2.html", "Olympios/ArtemisWrath3.html", "Olympios/Aphrodite.html",
    "Olympios/AphroditeWrath.html", "Olympios/AphroditeWrath2.html", "Olympios/Hermes.html",
    "Olympios/HermesWrath.html", "Olympios/Dionysos.html", "Olympios/DionysosWrath.html",
    "Olympios/DionysosWrath2.html", "Olympios/Demeter.html", "Khthonios/Haides.html",
    "Kosmos/Haides.html", "Kosmos/Haides2.html", "Kosmos/Tartaros.html",
] + [f"Olympios/{g}Myths{n}.html" for g, ns in [
    ("Hera", [""]), ("Athena", ["", "3"]), ("Hermes", ["", "2", "3"]), ("Artemis", ["", "2"]),
    ("Aphrodite", ["", "2", "3"]), ("Dionysos", ["", "2", "3"]), ("Demeter", ["", "2"]),
] for n in ns]  # Zeus, Poseidon and Apollon have no "Myths" pages on Theoi

# Coverage categories (see README section 8). "Not found" is never treated as "Theoi omits it".
COVERAGE = {
    "own_page_cites_source": "Linked page cites the same work",
    "own_page_omits_source": "Linked page exists but does not cite this work (check by hand)",
    "under_other_page": "No page of its own; told on another page that cites the same passage",
    "mentioned_unverified": "No page of its own; figure is named elsewhere but this source is not matched",
    "not_found_in_search": "No page found and not named on any searched page",
    "retrieval_failed": "The page could not be downloaded",
}

# Categories used in data/theoi_coverage_review.csv after reading each page by hand.
REVIEWED = {
    "own_page_cites_source": "Has its own page, which cites this source",
    "own_page_omits_source": "Has its own page, which tells the story from other sources",
    "told_on_other_page": "No page of its own; this source is quoted under another figure or god",
    "story_elsewhere_other_source": "No page of its own; figure appears elsewhere, but not this version",
    "no_page_found": "Not found on any searched page (automatic hits were other figures)",
    "needs_manual_check": "Still to be checked by hand",
    "retrieval_failed": "The page could not be downloaded",
}


def read_csv(name):
    with open(DATA / name, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def validate(versions, claims):
    """Return a list of human-readable problems. An empty list means the data is clean."""
    problems = []
    seen = set()
    for i, row in enumerate(versions, start=2):  # row 1 is the header
        vid = row.get("version_id", "?")
        for field in VERSION_REQUIRED:
            if not (row.get(field) or "").strip():
                problems.append(f"myth_versions.csv line {i} ({vid}): '{field}' is empty")
        if vid in seen:
            problems.append(f"myth_versions.csv line {i}: duplicate version_id {vid}")
        seen.add(vid)
        for field in ("transgressor_status", "source_language", "period",
                      "narrative_frame", "locus_confidence"):
            if row.get(field) and row[field] not in VOCAB[field]:
                problems.append(f"myth_versions.csv line {i} ({vid}): '{row[field]}' "
                                f"is not an allowed {field}")
    claim_ids = set()
    for i, row in enumerate(claims, start=2):
        cid = row.get("claim_id", "?")
        for field in CLAIM_REQUIRED:
            if not (row.get(field) or "").strip():
                problems.append(f"function_claims.csv line {i} ({cid}): '{field}' is empty")
        if cid in claim_ids:
            problems.append(f"function_claims.csv line {i}: duplicate claim_id {cid}")
        claim_ids.add(cid)
        if row.get("version_id") not in seen:
            problems.append(f"function_claims.csv line {i} ({cid}): version "
                            f"{row.get('version_id')} does not exist")
        for field in ("function_code", "evidence_type", "confidence", "contested"):
            if row.get(field) and row[field] not in VOCAB[field]:
                problems.append(f"function_claims.csv line {i} ({cid}): '{row[field]}' "
                                f"is not an allowed {field}")
        if row.get("evidence_type") in ("explicit_in_text", "implied_in_text", "scholarly") \
                and not (row.get("evidence_locus") or "").strip():
            problems.append(f"function_claims.csv line {i} ({cid}): evidence_type is "
                            f"{row['evidence_type']} but no evidence_locus is given")
        if row.get("contested") == "yes" and not (row.get("alternative_reading") or "").strip():
            problems.append(f"function_claims.csv line {i} ({cid}): marked contested "
                            f"but no alternative_reading")
    without_claims = seen - {c["version_id"] for c in claims}
    for vid in sorted(without_claims):
        problems.append(f"{vid} has no function claims")
    return problems


def fetch(page, refresh=False):
    """Download a Theoi page once and keep a local copy."""
    CACHE.mkdir(parents=True, exist_ok=True)
    local = CACHE / page.replace("/", "__")
    if local.exists() and not refresh:
        return local.read_text(encoding="utf-8")
    req = urllib.request.Request(THEOI + page, headers={"User-Agent": "Mozilla/5.0 (IS310 class project)"})
    try:
        text = urllib.request.urlopen(req, timeout=20).read().decode("utf-8", "ignore")
    except Exception as err:  # 404s and timeouts are audit findings, not crashes
        return f"__ERROR__ {err}"
    local.write_text(text, encoding="utf-8")
    time.sleep(1)  # be polite to a small volunteer-run site
    return text


def page_text(raw):
    raw = re.sub(r"(?s)<(script|style)[^>]*>.*?</\1>", " ", raw)
    return html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", raw)))


def first_numbers(locus):
    """'24.602–617' -> (24, 602); '507–616' -> (None, 507); '320c–322d' -> (None, 320)."""
    nums = [int(n) for n in re.findall(r"\d+", locus or "")]
    if "." in (locus or "") and len(nums) >= 2:
        return nums[0], nums[1]
    return (None, nums[0]) if nums else (None, None)


def audit_version(row, text):
    """Does Theoi cite the same author and work, near the same lines?"""
    authors = AUTHOR_ALIASES.get(row["source_author"], [row["source_author"]])
    works = WORK_ALIASES.get(row["source_work"], [row["source_work"]])
    cites = []
    for a in authors:
        for w in works:
            pattern = re.escape(a) + r"[^.;]{0,40}?" + re.escape(w) + r"\s*([\d.\s,a-e]{0,25})"
            cites += re.findall(pattern, text)
    author_cited = any(a in text for a in authors)
    book, line = first_numbers(row["source_locus"])
    locus_match = False
    for c in cites:
        nums = [int(n) for n in re.findall(r"\d+", c)]
        if not nums or line is None:
            continue
        if book is not None and len(nums) >= 2:
            locus_match |= nums[0] == book and abs(nums[1] - line) <= 40
        elif book is None:
            locus_match |= abs(nums[0] - line) <= 40
    names = THEOI_NAMES.get(row["myth_id"], [row["myth"]])
    mentions = sum(text.count(n) for n in names)
    return {
        "author_cited": "yes" if author_cited else "no",
        "work_cited": "yes" if cites else "no",
        "locus_match": "yes" if locus_match else ("n/a" if not cites else "no"),
        "myth_mentions": mentions,
        "cited_as": " | ".join(sorted({c.strip() for c in cites}))[:120],
    }


def coverage(versions, audit_by_version, refresh=False):
    """Give every version one coverage category, so absence and failure to find stay apart."""
    texts = {}
    for p in SEARCH_PAGES:
        raw = fetch(p, refresh=refresh)
        if not raw.startswith("__ERROR__"):
            texts[p] = page_text(raw)
    rows = []
    for v in versions:
        a = audit_by_version.get(v["version_id"])
        found_on, mentions = v.get("theoi_page", ""), 0
        if a is not None:
            mentions = a["myth_mentions"]
            if a["cited_as"].startswith("__ERROR__"):
                cat = "retrieval_failed"
            elif a["work_cited"] == "yes":
                cat = "own_page_cites_source"
            else:
                cat = "own_page_omits_source"
        else:
            names = THEOI_NAMES.get(v["myth_id"], [v["myth"]])
            best = None
            for p, t in texts.items():
                n = sum(t.count(x) for x in names)
                if n == 0:
                    continue
                hit = audit_version(v, t)
                score = (hit["locus_match"] == "yes", hit["work_cited"] == "yes", n)
                if best is None or score > best[0]:
                    best = (score, p, n, hit)
            if best is None:
                cat, found_on = "not_found_in_search", ""
            else:
                _, found_on, mentions, hit = best
                # Same work near the same lines: the story is told there. A name alone is not enough.
                cat = "under_other_page" if hit["locus_match"] == "yes" else "mentioned_unverified"
        rows.append({"version_id": v["version_id"], "myth": v["myth"],
                     "transgressor_status": v["transgressor_status"],
                     "source": f"{v['source_author']}, {v['source_work']} {v['source_locus']}",
                     "coverage": cat, "page": found_on, "mentions": mentions})
    return rows


def show(console, title, columns, rows):
    if console:
        t = Table(title=title)
        for c in columns:
            t.add_column(c)
        for r in rows:
            t.add_row(*[str(x) for x in r])
        console.print(t)
    else:
        print(f"\n== {title} ==")
        print(" | ".join(columns))
        for r in rows:
            print(" | ".join(str(x) for x in r))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--offline", action="store_true", help="skip the Theoi audit")
    ap.add_argument("--refresh", action="store_true", help="re-download Theoi pages")
    args = ap.parse_args()
    console = Console() if Console else None
    OUT.mkdir(exist_ok=True)

    versions, claims = read_csv("myth_versions.csv"), read_csv("function_claims.csv")

    problems = validate(versions, claims)
    (OUT / "validation_report.txt").write_text(
        "\n".join(problems) if problems else "No problems found.\n", encoding="utf-8")
    print(f"Validation: {len(problems)} problem(s). See output/validation_report.txt")
    for p in problems[:15]:
        print("  -", p)

    myths = {v["myth_id"] for v in versions}
    print(f"\n{len(versions)} versions of {len(myths)} myths; {len(claims)} function claims.")

    show(console, "Versions by period and language", ["period", "Greek", "Latin"],
         [(p, sum(v["period"] == p and v["source_language"] == "Greek" for v in versions),
           sum(v["period"] == p and v["source_language"] == "Latin" for v in versions))
          for p in ["archaic", "classical", "hellenistic", "roman_imperial"]])

    show(console, "How the source uses the story (narrative_frame)", ["frame", "versions"],
         Counter(v["narrative_frame"] for v in versions).most_common())

    by_code = defaultdict(Counter)
    for c in claims:
        by_code[c["function_code"]][c["evidence_type"]] += 1
    show(console, "What the stories are claimed to teach, by kind of evidence",
         ["function", "explicit", "implied", "scholarly", "my inference", "total"],
         sorted(((k, v["explicit_in_text"], v["implied_in_text"], v["scholarly"],
                  v["compiler_inference"], sum(v.values())) for k, v in by_code.items()),
                key=lambda r: -r[-1]))

    # Same myth, different uses: the core question of the dataset.
    codes_by_version = defaultdict(set)
    for c in claims:
        codes_by_version[c["version_id"]].add(c["function_code"])
    multi = []
    for mid in sorted(myths):
        vs = [v for v in versions if v["myth_id"] == mid]
        if len(vs) > 1:
            multi.append((vs[0]["myth"], len(vs),
                          ", ".join(sorted({v["narrative_frame"] for v in vs})),
                          ", ".join(sorted(set().union(*(codes_by_version[v["version_id"]] for v in vs))))))
    show(console, "Myths told in more than one source", ["myth", "versions", "frames", "functions"], multi)

    contested = sum(c["contested"] == "yes" for c in claims)
    print(f"\nContested claims: {contested} of {len(claims)}. "
          f"Claims resting only on my own inference: "
          f"{sum(c['evidence_type'] == 'compiler_inference' for c in claims)}.")

    if args.offline:
        return

    audit_rows = []
    no_page = [v for v in versions if not v.get("theoi_page")]
    for v in versions:
        if not v.get("theoi_page"):
            continue
        raw = fetch(v["theoi_page"], refresh=args.refresh)
        if raw.startswith("__ERROR__"):
            result = {"author_cited": "", "work_cited": "", "locus_match": "",
                      "myth_mentions": 0, "cited_as": raw}
        else:
            result = audit_version(v, page_text(raw))
        audit_rows.append({"version_id": v["version_id"], "myth": v["myth"],
                           "source": f"{v['source_author']}, {v['source_work']} {v['source_locus']}",
                           "theoi_page": v["theoi_page"], **result})

    with open(OUT / "theoi_audit.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(audit_rows[0].keys()))
        w.writeheader()
        w.writerows(audit_rows)

    show(console, "Theoi audit (does Theoi cite the same ancient source?)",
         ["version", "myth", "source", "author", "work", "lines", "mentions"],
         [(r["version_id"], r["myth"], r["source"], r["author_cited"], r["work_cited"],
           r["locus_match"], r["myth_mentions"]) for r in audit_rows])
    n = len(audit_rows)
    print(f"\nTheoi coverage: {n} of {len(versions)} versions have a Theoi page I could link; "
          f"{len(no_page)} have none.")
    print(f"Theoi cites the same work for {sum(r['work_cited'] == 'yes' for r in audit_rows)} of {n}; "
          f"near the same lines for {sum(r['locus_match'] == 'yes' for r in audit_rows)} of {n}.")
    print("Myths with no Theoi page: " + ", ".join(sorted({v['myth'] for v in no_page})))
    print("Full results: output/theoi_audit.csv")

    cov = coverage(versions, {r["version_id"]: r for r in audit_rows}, refresh=args.refresh)

    # My manual review of every version without a clean automatic match. Where I have not
    # reviewed a version, the automated category stands.
    review_file = DATA / "theoi_coverage_review.csv"
    review = {r["version_id"]: r for r in read_csv(review_file.name)} if review_file.exists() else {}
    for vid, r in review.items():
        if r["reviewed_coverage"] not in REVIEWED:
            print(f"  ! theoi_coverage_review.csv: {vid} has unknown category {r['reviewed_coverage']}")
    for r in cov:
        rv = review.get(r["version_id"])
        r["reviewed_coverage"] = rv["reviewed_coverage"] if rv else r["coverage"]
        r["review_note"] = rv["what_the_page_shows"] if rv else ""
    unreviewed = [r["version_id"] for r in cov
                  if r["coverage"] != "own_page_cites_source" and r["version_id"] not in review]
    if unreviewed:
        print("  ! Not yet reviewed by hand: " + ", ".join(unreviewed))

    with open(OUT / "theoi_coverage.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(cov[0].keys()))
        w.writeheader()
        w.writerows(cov)
    counts = Counter(r["coverage"] for r in cov)
    show(console, "Theoi coverage: automatic first pass", ["category", "meaning", "versions"],
         [(k, COVERAGE[k], counts[k]) for k in COVERAGE])
    reviewed = Counter(r["reviewed_coverage"] for r in cov)
    show(console, "Theoi coverage after manual review", ["category", "meaning", "versions"],
         [(k, REVIEWED[k], reviewed[k]) for k in REVIEWED])
    wrong = sum(r.get("automated_result_was_wrong") == "yes" for r in review.values())
    print(f"Manual review changed the automatic reading for {wrong} of {len(review)} reviewed versions.")

    punisher = {v["version_id"]: v["punisher"] for v in versions}
    groups = [("mortal", lambda s: s == "mortal"), ("hero", lambda s: s == "hero"),
              ("non-human (titan, giant, demigod, nymph, satyr)",
               lambda s: s not in ("mortal", "hero"))]
    show(console, "Versions with no Theoi page of their own, by transgressor_status",
         ["status", "versions", "no own page", "share", "of which: no page found at all"],
         [(name, n, len(none), f"{len(none) / n:.0%}",
           sum(r["reviewed_coverage"] == "no_page_found" for r in none))
          for name, test in groups
          for grp in [[r for r in cov if test(r["transgressor_status"])]]
          for n in [len(grp)]
          for none in [[r for r in grp if not r["reviewed_coverage"].startswith("own_page")]]])
    no_own = [r for r in cov if not r["reviewed_coverage"].startswith("own_page")]
    show(console, "Who punishes in the versions with no page of their own", ["punisher", "versions"],
         Counter(punisher[r["version_id"]] for r in no_own).most_common())
    print("Coverage results: output/theoi_coverage.csv")


if __name__ == "__main__":
    main()


