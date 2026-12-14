"""Build the citation graph data for the Group 16 literature review.

Inputs (one folder up):
  Group16_Cited_References.json      key  = "Title | DOI" of a reviewed paper,
                                     value = list of "Title | DOI" it cites
  Group16_Literature_Review(2).xlsx  year, keywords and RQ1 text per paper
  methodology_overrides.csv          optional, "doi,methodology" lines to fix a class by hand

Outputs (this folder):
  data.js                  window.CITATION_DATA for index.html (works from file://)
  graph.json               the same graph as plain JSON
  methodology_assigned.csv the class given to each reviewed paper and why
  summary.md               numbers and most-cited lists for the report

Run:  python build_graph.py
"""
import csv
import json
import re
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
JSON_IN = ROOT / "Group16_Cited_References.json"
XLSX_IN = ROOT / "Group16_Literature_Review(2).xlsx"
OVERRIDES = HERE / "methodology_overrides.csv"

# Order matters: the first class whose pattern matches wins.
CLASSES = [
    ("Digital Twin", r"digital twin"),
    ("ABM / IBM", r"agent[- ]based|multi[- ]agent|individual[- ]based|agent model|agent simulation|"
                  r"\bagents?\b|\babm\b|microsimulation|individual-level"),
    ("Network-based", r"network|simplicial|graph|percolation|hypergraph"),
    ("Compartmental", r"\bseir|\bseiar|\bseird|\bseirv|\bseqi|\bseaird|\bsecir|susceptible[- ]exposed|"
                      r"\bsir\b|\bsird\b|\bsis\b|\bsirs\b|susceptible[- ]infect|compartment|metapopulation|"
                      r"markov|differential equation|mckendrick|\bpde\b|cellular automat|kermack"),
    ("ML / AI", r"machine learning|deep learning|neural|reinforcement learning|artificial intelligence|"
                r"\bai\b|ai-|gaussian process|xgboost|\bpinn\b|lstm|emulat"),
]
REVIEW = r"\breview\b|\bsurvey\b|mapping study"
COLORS = {
    "ABM / IBM": "#4ade80",
    "Digital Twin": "#f472b6",
    "Network-based": "#a78bfa",
    "Compartmental": "#facc15",
    "ML / AI": "#60a5fa",
    "Review / Survey": "#e2e8f0",
    "Other / Hybrid": "#f87171",
}


# Second axis, independent of the approach: the disease states the model uses.
# An agent-based model can also be an SEIR model, so this is read on its own.
MODELS = [
    ("SEIR family", r"\bseir\w*|\bseiar|\bseird|\bseirv|\bsecir|\bseqi\w*|\bseaird|susceptible[- ,]+exposed|"
                    r"exposed[- ,]+infectious|\bexposed\b.{0,40}\binfect"),
    ("SIR family", r"\bsir\b|\bsird\b|\bsirs\b|\bsis\b|susceptible[- ,]+infect"),
]
MODEL_COLORS = {"SEIR family": "#fb923c", "SIR family": "#22d3ee", "Other / not stated": "#e2e8f0"}


def norm_doi(s):
    s = (s or "").strip().lower()
    s = s.split(";")[0].strip().rstrip(".")
    s = re.sub(r"^https?://(dx\.)?doi\.org/", "", s)
    return s


def norm_title(s):
    s = (s or "").lower().replace("‐", "-")
    return re.sub(r"[^a-z0-9]+", "", s)


def split_entry(entry):
    if " | " in entry:
        title, doi = entry.rsplit(" | ", 1)
    else:
        title, doi = entry, ""
    return title.strip(), norm_doi(doi)


def read_excel():
    """DOI -> (year, keywords, rq1, rq3, abstract)."""
    try:
        import openpyxl
    except ImportError:
        print("openpyxl missing: years and keywords are skipped (pip install openpyxl)")
        return {}
    wb = openpyxl.load_workbook(XLSX_IN, data_only=True, read_only=True)
    ws = wb.worksheets[0]
    out = {}
    for i, row in enumerate(ws.iter_rows(values_only=True)):
        if i == 0 or not row or not row[3]:
            continue
        doi = norm_doi(row[7] or "")
        year = int(row[4]) if isinstance(row[4], (int, float)) else None
        out[doi] = (year, str(row[5] or ""), str(row[10] or ""), str(row[12] or ""), str(row[6] or ""))
        out["t:" + norm_title(str(row[3]))] = out[doi]
    return out


def classify_model(title, keywords, rq1, rq3, abstract):
    for name, pat in MODELS:
        for text, where in ((title + " ; " + keywords, "title/keywords"), (rq1, "RQ1 note"), (rq3, "RQ3 note"),
                            (abstract, "abstract")):
            m = re.search(pat, text, re.I)
            if m:
                return name, f"{where}: '{m.group(0)}'"
    return "Other / not stated", "no SIR/SEIR wording found"


def classify(title, keywords, rq1):
    if re.search(REVIEW, title, re.I):
        return "Review / Survey", "title says review/survey"
    for text, where in ((title + " ; " + keywords, "title/keywords"), (rq1, "RQ1 note")):
        for name, pat in CLASSES:
            m = re.search(pat, text, re.I)
            if m:
                return name, f"{where}: '{m.group(0)}'"
    return "Other / Hybrid", "no pattern matched"


def main():
    raw = json.loads(JSON_IN.read_text(encoding="utf-8"))
    excel = read_excel()
    overrides = {}
    if OVERRIDES.exists():
        for row in csv.reader(OVERRIDES.open(encoding="utf-8")):
            if len(row) >= 2 and row[0].strip() and not row[0].startswith("#"):
                overrides[norm_doi(row[0])] = [c.strip() for c in row[1:]]

    nodes, by_doi, by_title = [], {}, {}

    def find(title, doi):
        if doi and doi in by_doi:
            return by_doi[doi]
        t = norm_title(title)
        if len(t) >= 25 and t in by_title:
            return by_title[t]
        return None

    def add(node):
        node["id"] = len(nodes)
        nodes.append(node)
        if node["doi"]:
            by_doi.setdefault(node["doi"], node["id"])
        t = norm_title(node["title"])
        if len(t) >= 25:
            by_title.setdefault(t, node["id"])
        return node["id"]

    # 1) every key is a coloured node (match key-to-key duplicates too)
    key_ids = {}
    assigned = []
    for key in raw:
        title, doi = split_entry(key)
        if find(title, doi) is not None:
            key_ids[key] = find(title, doi)
            continue
        year, kw, rq1, rq3, abstract = (excel.get(doi) or excel.get("t:" + norm_title(title))
                                         or (None, "", "", "", ""))
        method, why = classify(title, kw, rq1)
        model, mwhy = classify_model(title, kw, rq1, rq3, abstract)
        ov = overrides.get(doi, [])
        if len(ov) >= 1 and ov[0]:
            method, why = ov[0], "manual override"
        if len(ov) >= 2 and ov[1]:
            model, mwhy = ov[1], "manual override"
        key_ids[key] = add({"title": title, "doi": doi, "kind": "key", "method": method, "model": model,
                            "year": year, "refs": 0, "na": not isinstance(raw[key], list)})
        assigned.append((doi, title, method, why, model, mwhy, year))

    # 2) references: link to an existing key or to one shared gray node
    edges = set()
    self_cites = 0
    for key, refs in raw.items():
        if not isinstance(refs, list):
            continue
        src = key_ids[key]
        for ref in refs:
            title, doi = split_entry(ref)
            tgt = find(title, doi)
            if tgt is None:
                tgt = add({"title": title, "doi": doi, "kind": "ext", "method": "External reference",
                           "year": None})
            if tgt == src:
                self_cites += 1
                continue
            edges.add((src, tgt))

    cited_by = defaultdict(set)
    for s, t in edges:
        cited_by[t].add(s)
        nodes[s]["refs"] = nodes[s].get("refs", 0) + 1
    for n in nodes:
        n["citedBy"] = sorted(cited_by[n["id"]])
        n["c"] = len(n["citedBy"])

    data = {
        "colors": COLORS,
        "modelColors": MODEL_COLORS,
        "nodes": nodes,
        "links": [{"source": s, "target": t} for s, t in sorted(edges)],
    }
    (HERE / "graph.json").write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    (HERE / "data.js").write_text("window.CITATION_DATA = " + json.dumps(data, ensure_ascii=False) + ";\n",
                                  encoding="utf-8")

    with (HERE / "methodology_assigned.csv").open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(["doi", "title", "methodology", "reason", "epidemic_model", "model_reason", "year"])
        w.writerows(sorted(assigned, key=lambda r: (r[2], r[1])))

    keys = [n for n in nodes if n["kind"] == "key"]
    ext = [n for n in nodes if n["kind"] == "ext"]
    k2k = [(s, t) for s, t in edges if nodes[t]["kind"] == "key"]
    counts, mcounts = defaultdict(int), defaultdict(int)
    for n in keys:
        counts[n["method"]] += 1
        mcounts[n["model"]] += 1
    lines = [
        "# Citation graph: numbers",
        "",
        f"- Reviewed papers (coloured nodes): {len(keys)}",
        f"- Of these, references not accessible: {sum(1 for n in keys if n['na'])}",
        f"- Distinct external references (gray nodes): {len(ext)}",
        f"- External references cited by 2 or more reviewed papers: {sum(1 for n in ext if n['c'] >= 2)}",
        f"- Citation edges: {len(edges)} (self-citations dropped: {self_cites})",
        f"- Edges between two reviewed papers: {len(k2k)}",
        "",
        "## Reviewed papers by methodology",
        "",
    ]
    lines += [f"- {m}: {c}" for m, c in sorted(counts.items(), key=lambda x: -x[1])]
    lines += ["", "## Reviewed papers by epidemic model (independent of the approach above)", ""]
    lines += [f"- {m}: {c}" for m, c in sorted(mcounts.items(), key=lambda x: -x[1])]
    lines += ["", "## Most-cited references (by reviewed papers in our set)", "",
              "| # | Times cited | Reference | DOI | In our set |", "|---|---|---|---|---|"]
    top = sorted(nodes, key=lambda n: -n["c"])[:20]
    for i, n in enumerate(top, 1):
        lines.append(f"| {i} | {n['c']} | {n['title']} | {n['doi']} | {'yes' if n['kind'] == 'key' else 'no'} |")
    lines += ["", "## Reviewed papers cited by other reviewed papers", ""]
    for n in sorted(keys, key=lambda n: -n["c"]):
        if n["c"]:
            lines.append(f"- ({n['c']}) {n['title']}")
    (HERE / "summary.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"keys {len(keys)}, external {len(ext)}, edges {len(edges)}, key->key {len(k2k)}, self {self_cites}")
    print(dict(counts))
    print(dict(mcounts))

    # node positions are computed once here so the page draws at once (needs Node.js)
    import shutil
    import subprocess
    if shutil.which("node"):
        subprocess.run(["node", "layout.js"], cwd=HERE, check=True)
    else:
        print("Node.js not found: positions not precomputed; the page will lay out the graph itself (slower)")


if __name__ == "__main__":
    main()
