// Node sizes and the force layout, shared by layout.js (run once at build time, in Node)
// and index.html (fallback when data.js has no precomputed positions).
(function (root) {
  function radius(n) {
    return n.kind === "key" ? 8 + 4 * Math.sqrt(n.c) : (n.c === 1 ? 2.4 : 2 + 4.4 * Math.sqrt(n.c));
  }

  // nodes: array indexed by id; links: {source, target} with numeric ids (replaced by objects)
  function layout(d3, nodes, links, ticks) {
    nodes.forEach(n => { n.r = radius(n); });
    // deterministic start: reviewed papers on a spiral, references next to their first citing paper
    const golden = Math.PI * (3 - Math.sqrt(5));
    nodes.filter(n => n.kind === "key").forEach((n, i) => {
      const r = 38 * Math.sqrt(i + 1);
      n.x = r * Math.cos(i * golden); n.y = r * Math.sin(i * golden);
    });
    nodes.forEach((n, i) => {
      if (n.kind === "key") return;
      const s = nodes[n.citedBy[0]] || { x: 0, y: 0 };
      n.x = s.x + 30 * Math.cos(i); n.y = s.y + 30 * Math.sin(i);
    });
    const sim = d3.forceSimulation(nodes)
      .force("link", d3.forceLink(links).id(d => d.id)
        .distance(l => l.target.kind === "key" ? 140 : (l.target.c > 1 ? 95 + l.target.r : 32 + l.source.r))
        .strength(l => l.target.kind === "ext" && l.target.c === 1 ? 0.9 : 0.25))
      .force("charge", d3.forceManyBody().strength(n => n.kind === "key" ? -300 : (n.c > 1 ? -70 - 7 * n.c : -9))
        .distanceMax(900).theta(0.9))
      .force("collide", d3.forceCollide(n => n.r + (n.kind === "key" ? 9 : (n.c > 1 ? 4 : 1.2))).iterations(2))
      .force("x", d3.forceX(0).strength(0.045))
      .force("y", d3.forceY(0).strength(0.045))
      .stop();
    for (let i = 0; i < ticks; i++) sim.tick();
    return sim;
  }

  const api = { radius, layout };
  root.CitationLayout = api;
  if (typeof module !== "undefined" && module.exports) module.exports = api;
})(typeof window !== "undefined" ? window : globalThis);
