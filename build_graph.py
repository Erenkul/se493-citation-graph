"""Build the citation graph data for the Group 16 literature review.

Inputs (this folder):
  Group16_Eligible_References_DOI_only_title_DOI_pairs.json
      key = "Title | DOI" of a reviewed paper, in sheet order (key 1 = sheet row 2),
      value = list of "Title | DOI" it cites (only references with a DOI)
  Literature method classification - Methods.csv
      the team's method classification: family, sub-method and the sheet rows that use it
  Group16_Literature_Review(2).xlsx (one folder up, optional)
      publication year per paper; without it the years of the last graph.json are kept

Outputs (this folder):
  data.js                  window.CITATION_DATA for index.html (works from file://)
  graph.json               the same graph as plain JSON
  methodology_assigned.csv the classes of each reviewed paper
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
JSON_IN = HERE / "Group16_Eligible_References_DOI_only_title_DOI_pairs.json"
METHODS_IN = HERE / "Literature method classification - Methods.csv"
XLSX_IN = ROOT / "Group16_Literature_Review(2).xlsx"

# A paper is in every family it uses; its colour is the first of these it is in.
MAIN_ORDER = ["Reviews", "Digital twin", "Individual-level (ABM / IBM)", "Network", "Compartmental (SIR family)",
              "Metapopulation", "Cellular automata", "Machine learning & AI", "Statistical & stochastic",
              "Optimisation & control", "Other approaches"]
COLORS = {
    "Individual-level (ABM / IBM)": "#4ade80",
    "Digital twin": "#f472b6",
    "Network": "#a78bfa",
    "Compartmental (SIR family)": "#facc15",
    "Machine learning & AI": "#60a5fa",
    "Reviews": "#e2e8f0",
    "Metapopulation": "#fb7185",
    "Cellular automata": "#2dd4bf",
    "Statistical & stochastic": "#fdba74",
    "Optimisation & control": "#94a3b8",
    "Other approaches": "#f87171",
}
COMPARTMENTAL = "Compartmental (SIR family)"
MODEL_COLORS = {"SEIR family": "#fb923c", "SIR family": "#22d3ee", "Compartmental, unnamed": "#facc15",
                "No compartmental model": "#e2e8f0"}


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


def read_years():
    """DOI or "t:" + title -> year: from the Excel if it is there, else from the last graph.json."""
    out = {}
    if XLSX_IN.exists():
        import openpyxl
        wb = openpyxl.load_workbook(XLSX_IN, data_only=True, read_only=True)
        for i, row in enumerate(wb.worksheets[0].iter_rows(values_only=True)):
            if i and row and row[3] and isinstance(row[4], (int, float)):
                out[norm_doi(row[7] or "")] = out["t:" + norm_title(str(row[3]))] = int(row[4])
    elif (HERE / "graph.json").exists():
        for n in json.loads((HERE / "graph.json").read_text(encoding="utf-8"))["nodes"]:
            if n["kind"] == "key" and n.get("year"):
                out[n["doi"]] = out["t:" + norm_title(n["title"])] = n["year"]
    return out


def read_methods():
    """Sheet row -> {family: [sub-methods]}, in the order of the Methods tab."""
    rows = list(csv.reader(METHODS_IN.open(encoding="utf-8-sig")))
    start = next(i for i, r in enumerate(rows) if r[:2] == ["General title", "Sub-method"])
    out = defaultdict(dict)
    for r in rows[start + 1:]:
        if not r or not r[0]:
            continue
        sheet_rows = [int(x) for x in re.findall(r"\d+", r[6])]
        assert int(r[2]) == len(sheet_rows), f"paper count does not match the row list: {r[:3]}"
        for x in sheet_rows:
            subs = out[x].setdefault(r[0], [])
            if r[1] != "(whole family)":
                subs.append(r[1])
    unique = int(next(r[1] for r in rows if r[0] == "Unique papers"))
    return out, unique


def epidemic_model(methods):
    """SEIR family if any compartmental structure has an E (exposed) stage, else SIR family."""
    subs = methods.get(COMPARTMENTAL)
    if subs is None:
        return "No compartmental model"
    named = [s for s in subs if s != "Compartmental-unnamed"]
    if any("E" in s.split("-")[0] for s in named):
        return "SEIR family"
    return "SIR family" if named else "Compartmental, unnamed"


def main():
    raw = json.loads(JSON_IN.read_text(encoding="utf-8"))
    years = read_years()
    methods, unique = read_methods()
    # the Methods tab names papers by sheet row; the JSON keys are in sheet order from row 2
    assert len(raw) == unique, f"{len(raw)} papers in the JSON but the Methods tab counts {unique}"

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
    for sheet_row, key in enumerate(raw, start=2):
        title, doi = split_entry(key)
        if find(title, doi) is not None:
            key_ids[key] = find(title, doi)
            continue
        m = methods[sheet_row]
        assert m, f"sheet row {sheet_row} ({title}) has no method in the Methods tab"
        method = next(f for f in MAIN_ORDER if f in m)
        assert method in COLORS, f"no colour for {method}"
        model = epidemic_model(m)
        year = years.get(doi) or years.get("t:" + norm_title(title))
        key_ids[key] = add({"title": title, "doi": doi, "kind": "key", "method": method, "model": model,
                            "methods": m, "row": sheet_row, "year": year, "refs": 0,
                            "na": not raw[key]})
        all_methods = "; ".join(f + (": " + ", ".join(s) if s else "") for f, s in m.items())
        assigned.append((sheet_row, doi, title, method, all_methods, model, year))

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
        w.writerow(["sheet_row", "doi", "title", "main_approach", "all_methods", "epidemic_model", "year"])
        w.writerows(assigned)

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
        f"- Of these, with no reference that has a DOI: {sum(1 for n in keys if n['na'])}",
        f"- Distinct external references (gray nodes): {len(ext)}",
        f"- External references cited by 2 or more reviewed papers: {sum(1 for n in ext if n['c'] >= 2)}",
        f"- Citation edges: {len(edges)} (self-citations dropped: {self_cites})",
        f"- Edges between two reviewed papers: {len(k2k)}",
        "",
        "## Reviewed papers by main approach (colour; first family in the order Reviews, Digital twin, ABM / IBM, Network, ...)",
        "",
    ]
    lines += [f"- {m}: {c}" for m, c in sorted(counts.items(), key=lambda x: -x[1])]
    fcounts = defaultdict(int)
    for n in keys:
        for f in n["methods"]:
            fcounts[f] += 1
    lines += ["", "## Reviewed papers per method family (a paper counts in every family it uses)", ""]
    lines += [f"- {f}: {fcounts[f]}" for f in MAIN_ORDER if fcounts[f]]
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
