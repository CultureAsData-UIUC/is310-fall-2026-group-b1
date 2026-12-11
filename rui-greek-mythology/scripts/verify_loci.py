"""Check each version's source locus against the Greek or Latin text in the Perseus Scaife library.

Usage (from the project folder):
    python scripts/verify_loci.py

For every row in data/myth_versions.csv the script:
  1. turns the author, work and locus into a CTS passage reference (for example
     Homer, Iliad 24.602-617 -> urn:cts:greekLit:tlg0012.tlg001.perseus-grc2:24.602-24.617);
  2. downloads that passage in the original language from scaife.perseus.org (cached);
  3. checks whether the passage names the myth's main figure (accents removed).

It writes output/locus_check.csv with a stable Scaife link and the opening words of each
passage, so a reader can check the reference without trusting my summary.

What it can and cannot show: finding the name means the locus points to the right passage.
Not finding it means "check by hand": some passages tell the story without naming the
figure, and some works are numbered differently in Perseus than in the edition I cited.
"""

import csv
import json
import re
import time
import unicodedata
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA, OUT = ROOT / "data", ROOT / "output"
CACHE = OUT / "perseus_cache"
SCAIFE = "https://scaife.perseus.org"

# CTS work identifiers. A work missing here is reported as not_available.
WORKS = {
    ("Homer", "Iliad"): "greekLit:tlg0012.tlg001",
    ("Homer", "Odyssey"): "greekLit:tlg0012.tlg002",
    ("Hesiod", "Theogony"): "greekLit:tlg0020.tlg001",
    ("Hesiod", "Works and Days"): "greekLit:tlg0020.tlg002",
    ("[Aeschylus]", "Prometheus Bound"): "greekLit:tlg0085.tlg003",
    ("Aeschylus", "Agamemnon"): "greekLit:tlg0085.tlg005",
    ("Plato", "Protagoras"): "greekLit:tlg0059.tlg022",
    ("Plato", "Republic"): "greekLit:tlg0059.tlg030",
    ("Pindar", "Olympian 1"): "greekLit:tlg0033.tlg001",
    ("Pindar", "Pythian 2"): "greekLit:tlg0033.tlg002",
    ("Pindar", "Pythian 3"): "greekLit:tlg0033.tlg002",
    ("Pindar", "Isthmian 7"): "greekLit:tlg0033.tlg004",
    ("Ovid", "Metamorphoses"): "latinLit:phi0959.phi006",
    ("Virgil", "Aeneid"): "latinLit:phi0690.phi003",
    ("Apollodorus", "Library"): "greekLit:tlg0548.tlg001",
    ("Pausanias", "Description of Greece"): "greekLit:tlg0525.tlg001",
    ("Herodotus", "Histories"): "greekLit:tlg0016.tlg001",
    ("Euripides", "Bacchae"): "greekLit:tlg0006.tlg017",
    ("Euripides", "Hippolytus"): "greekLit:tlg0006.tlg005",
    ("Sophocles", "Ajax"): "greekLit:tlg0011.tlg003",
    ("Sophocles", "Electra"): "greekLit:tlg0011.tlg005",
    ("Sophocles", "Oedipus Tyrannus"): "greekLit:tlg0011.tlg004",
}
# Odes are cited as ode.line in Perseus.
ODE_NUMBER = {"Olympian 1": "1", "Pythian 2": "2", "Pythian 3": "3", "Isthmian 7": "7"}

# Name stems to look for, without accents. Several passages name a figure only indirectly,
# so a stem for the god or a key word is sometimes given instead; the README explains this.
NAMES = {
    "M01": ["προμηθ", "prometh"], "M02": ["πανδωρ", "γυναικ", "γυνη"], "M03": ["ταντα"],
    "M04": ["σισυφ"], "M05": ["τιτυ"], "M06": ["ιξιον"], "M07": ["νιοβ", "niob", "tantali"],
    "M08": ["arachn"], "M09": ["λυκαον", "lycaon"], "M10": ["baucis", "philemon"],
    "M11": ["πολυφημ", "κυκλωπ"], "M12": ["μνηστηρ"], "M13": ["αλεξανδρ", "παρι"],
    "M14": ["ακται", "ακτεων", "actaeon", "autonoei"], "M15": ["πενθ"], "M16": ["λυκοοργ", "λυκουργ"],
    "M17": ["βελλεροφ"], "M18": ["phaethon", "phaethont"], "M19": ["icar", "ικαρ"],
    "M20": ["μαρσυ", "marsy"], "M21": ["mida"], "M22": ["σαλμωνε", "salmone"],
    "M23": ["αιας", "αιαντ"], "M24": ["αιας", "αιαντ"], "M25": ["αρτεμ"], "M26": ["κρονι"],
    "M27": ["κορων"], "M28": ["ιππολυτ"], "M29": ["θαμυρ"], "M30": ["ωριων"],
    "M31": ["ερυσιχθ", "erysichth"], "M32": ["κασσιεπ", "κασσιοπ"], "M33": ["οινευ", "μελεαγρ"],
    "M34": ["λαομεδ"], "M35": ["ευρυτ"], "M36": ["εφιαλτ", "ωτον"], "M37": ["ηελι", "βοας"],
    "M38": ["αιγισθ"], "M39": ["μινω"], "M40": ["αδμητ"], "M41": ["κηυκ", "ceyx", "alcyon"],
    "M42": ["ιους", "βουκερω", "οιστρ"], "M43": ["callist", "καλλιστ", "nonacrin"], "M44": ["narciss"],
    "M45": ["minye", "alcitho"], "M46": ["προιτ"], "M47": ["αρμενι"], "M48": ["υβρι"],
    "M49": ["aglaur"], "M50": ["θυεστ"],
}


def plain(text):
    """Lower-case and remove accents, so 'Νιόβη' and 'νιοβη' match."""
    text = unicodedata.normalize("NFD", text.lower())
    return "".join(ch for ch in text if not unicodedata.combining(ch))


def passage_ref(row):
    """Turn the locus into a CTS passage reference, or None if it cannot be done."""
    locus = row["source_locus"]
    locus = re.sub(r"whole play \((?:esp\.|choral ode) ?", "", locus).rstrip(")")
    locus = locus.split(";")[0].strip().replace("–", "-")
    if locus.startswith("E."):
        return None  # the Epitome is a separate text in Perseus; not mapped yet
    if row["source_author"] == "Plato":
        # Perseus splits Plato by Stephanus page without the letter (Republic: book.page),
        # so 10.614b-621d becomes 10.614-10.621 and the passage is slightly wider than cited.
        locus = re.sub(r"(\d)[a-e]", r"\1", locus)
    ode = ODE_NUMBER.get(row["source_work"])
    if ode:
        a, _, b = locus.partition("-")
        return f"{ode}.{a}-{ode}.{b}" if b else f"{ode}.{a}"
    a, _, b = locus.partition("-")
    if b and "." in a and "." not in b:  # 24.602-617 -> 24.602-24.617
        b = a.rsplit(".", 1)[0] + "." + b
    return f"{a}-{b}" if b else a


def get_json(url):
    req = urllib.request.Request(url, headers={"User-Agent": "IS310 class project"})
    return json.loads(urllib.request.urlopen(req, timeout=30).read().decode("utf-8"))


def edition(work):
    """The first Greek or Latin edition Scaife lists for a work."""
    lang = "grc" if work.startswith("greekLit") else "lat"
    texts = get_json(f"{SCAIFE}/library/urn:cts:{work}/json/")["texts"]
    for t in texts:
        if f"-{lang}" in t["urn"]:
            return t["urn"]
    return None


def fetch_passage(urn):
    CACHE.mkdir(parents=True, exist_ok=True)
    local = CACHE / (re.sub(r"[^A-Za-z0-9.\-]", "_", urn) + ".txt")
    if local.exists():
        return local.read_text(encoding="utf-8")
    req = urllib.request.Request(f"{SCAIFE}/library/passage/{urn}/text/",
                                 headers={"User-Agent": "IS310 class project"})
    try:
        text = urllib.request.urlopen(req, timeout=30).read().decode("utf-8")
    except Exception as err:
        return f"__ERROR__ {err}"
    local.write_text(text, encoding="utf-8")
    time.sleep(1)  # be polite to the Perseus servers
    return text


def main():
    with open(DATA / "myth_versions.csv", newline="", encoding="utf-8") as f:
        versions = list(csv.DictReader(f))
    editions, rows = {}, []
    for v in versions:
        work = WORKS.get((v["source_author"], v["source_work"]))
        ref = passage_ref(v)
        out = {"version_id": v["version_id"], "myth": v["myth"],
               "cited": f"{v['source_author']}, {v['source_work']} {v['source_locus']}",
               "locus_confidence": v["locus_confidence"], "result": "", "scaife_link": "",
               "opening_words": ""}
        if not work or not ref:
            out["result"] = "not_available"
            rows.append(out)
            continue
        if work not in editions:
            try:
                editions[work] = edition(work)
            except Exception:
                editions[work] = None
        if not editions[work]:
            out["result"] = "not_available"
            rows.append(out)
            continue
        urn = f"{editions[work]}:{ref}"
        out["scaife_link"] = f"{SCAIFE}/reader/{urn}/"
        text = fetch_passage(urn)
        if text.startswith("__ERROR__") or not text.strip():
            out["result"] = "passage_not_retrieved"
        else:
            found = any(stem in plain(text) for stem in NAMES.get(v["myth_id"], []))
            out["result"] = "name_found" if found else "name_not_found"
            out["opening_words"] = " ".join(text.split()[:12])
        rows.append(out)

    with open(OUT / "locus_check.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)

    from collections import Counter
    for conf in ("high", "medium"):
        c = Counter(r["result"] for r in rows if r["locus_confidence"] == conf)
        print(f"{conf}-confidence loci: " + ", ".join(f"{k} {n}" for k, n in sorted(c.items())))
    print("Check by hand: " + ", ".join(f"{r['version_id']} ({r['result']})" for r in rows
                                         if r["result"] != "name_found"))
    print("Full results: output/locus_check.csv")

    # Part 2: for claims whose evidence is in the text, save a link and the opening words of
    # the evidence passage (Greek or Latin, public domain), so readers can check the claim.
    with open(DATA / "function_claims.csv", newline="", encoding="utf-8") as f:
        claims = list(csv.DictReader(f))
    by_id = {v["version_id"]: v for v in versions}
    ev_rows = []
    for c in claims:
        if c["evidence_type"] not in ("explicit_in_text", "implied_in_text"):
            continue
        v = by_id[c["version_id"]]
        work = WORKS.get((v["source_author"], v["source_work"]))
        loc = c["evidence_locus"]
        title = v["source_work"].split(" (")[0]
        out = {"claim_id": c["claim_id"], "version_id": c["version_id"],
               "function_code": c["function_code"], "evidence_type": c["evidence_type"],
               "claim": c["claim"], "evidence_locus": loc, "scaife_link": "", "excerpt": ""}
        m = re.match(r"\s*(?:" + re.escape(title) + r"|Library|Epitome)?\.?\s*([\dE][\w.–\-]*)", loc)
        if work and editions.get(work) and m and "whole" not in loc:
            ref = passage_ref({**v, "source_locus": m.group(1)})
            if ref:
                urn = f"{editions[work]}:{ref}"
                text = fetch_passage(urn)
                if not text.startswith("__ERROR__") and text.strip():
                    out["scaife_link"] = f"{SCAIFE}/reader/{urn}/"
                    out["excerpt"] = " ".join(text.split()[:30])
        ev_rows.append(out)
    with open(OUT / "claim_evidence.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(ev_rows[0].keys()))
        w.writeheader()
        w.writerows(ev_rows)
    linked = sum(bool(r["scaife_link"]) for r in ev_rows)
    print(f"Evidence passages linked for {linked} of {len(ev_rows)} text-based claims. "
          "See output/claim_evidence.csv")


if __name__ == "__main__":
    main()


