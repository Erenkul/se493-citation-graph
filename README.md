# Citation graph (Group 16)

Open `index.html` in a browser (no internet needed).

- Coloured nodes: the 144 reviewed papers (keys in `Group16_Cited_References.json`), coloured by methodology.
- Gray nodes: references that are not in our set. One node per reference, even when several papers cite it.
- Node size: how many of our papers cite it. Arrows: from a paper to the work it cites.
- Matching: DOI first, then title. A reference that is one of our papers links to its coloured node.

Use: drag to pan, scroll to zoom, click a node for details, search by title or DOI,
the slider hides gray references cited fewer than N times, click the legend to hide a method.

Report pictures: `report/citation_graph_all.png` (all references) and
`report/citation_graph_shared_refs.png` (only references cited by 2 or more of our papers).
To redraw them: open `index.html?export=1&min=2` and use the browser's screenshot.

Rebuild after changing the JSON or Excel: `python build_graph.py` (needs `openpyxl`).
Methodology is set by keyword rules from title, keywords and the RQ1 column; see
`methodology_assigned.csv`. To correct a paper, add `doi,methodology` to `methodology_overrides.csv`.
Numbers and most-cited lists for the report: `summary.md`.
