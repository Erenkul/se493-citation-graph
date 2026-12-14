// Computes the node positions once, so the page draws at once instead of running the layout on every load.
// Run after build_graph.py (it calls this itself when Node is installed):  node layout.js
const fs = require("fs");
const path = require("path");
const d3 = require("./lib/d3.v7.min.js");
const L = require("./lib/layout-core.js");

const here = __dirname;
const g = JSON.parse(fs.readFileSync(path.join(here, "graph.json"), "utf8"));
const nodes = g.nodes.map(n => ({ ...n }));
const links = g.links.map(l => ({ ...l }));
L.layout(d3, nodes, links, 700);
g.nodes.forEach((n, i) => {
  n.x = Math.round(nodes[i].x * 10) / 10;
  n.y = Math.round(nodes[i].y * 10) / 10;
});
fs.writeFileSync(path.join(here, "graph.json"), JSON.stringify(g, null, 1), "utf8");
fs.writeFileSync(path.join(here, "data.js"), "window.CITATION_DATA = " + JSON.stringify(g) + ";\n", "utf8");
console.log(`positions written for ${g.nodes.length} nodes`);
