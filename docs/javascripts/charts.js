/*
 * Small SVG chart helpers for the interactive pages: a line chart with a
 * hover crosshair and a strip (dot) plot with per-dot tooltips. No
 * dependencies. Colours come from CSS custom properties in extra.css, so the
 * charts follow the site's light and dark schemes.
 */
(function () {
  "use strict";
  var NS = "http://www.w3.org/2000/svg";

  function el(tag, attrs, parent) {
    var e = document.createElementNS(NS, tag);
    if (attrs) Object.keys(attrs).forEach(function (k) { e.setAttribute(k, attrs[k]); });
    if (parent) parent.appendChild(e);
    return e;
  }

  function niceTicks(lo, hi, n) {
    if (lo === hi) { lo -= 1; hi += 1; }
    var span = hi - lo, step = Math.pow(10, Math.floor(Math.log10(span / n)));
    var err = (n * step) / span;
    if (err <= 0.15) step *= 10; else if (err <= 0.35) step *= 5; else if (err <= 0.75) step *= 2;
    var start = Math.ceil(lo / step - 1e-9) * step, out = [];
    for (var v = start; v <= hi + step * 1e-9; v += step) out.push(Math.round(v / step) * step);
    return { ticks: out, step: step };
  }

  function fmt(v, digits) {
    var s = v.toFixed(digits);
    if (/^-0(\.0+)?$/.test(s)) s = s.slice(1);
    return s.replace("-", "−");
  }

  function tooltip(container) {
    var tip = container.querySelector(".cs-tip");
    if (!tip) { tip = document.createElement("div"); tip.className = "cs-tip"; tip.setAttribute("role", "status"); container.appendChild(tip); }
    return {
      show: function (html, x, y) {
        tip.innerHTML = html; tip.style.display = "block";
        var cw = container.clientWidth, tw = tip.offsetWidth;
        var left = x + 14; if (left + tw > cw) left = Math.max(0, x - tw - 14);
        tip.style.left = left + "px"; tip.style.top = Math.max(0, y - 10) + "px";
      },
      hide: function () { tip.style.display = "none"; }
    };
  }

  /*
   * lineChart(container, {
   *   x: [..], series: [{name, color (CSS var), values, dash}], yLabel, xLabel,
   *   refLine: number|null, shade: [x0, x1] | null, yFormat: fn, xFormat: fn,
   *   tipTitle: fn(i) })
   */
  function lineChart(container, o) {
    container.classList.add("cs-chart");
    var old = container.querySelector("svg"); if (old) old.remove();
    var W = Math.max(260, container.clientWidth), H = o.height || 210;
    var m = { l: 46, r: 64, t: 10, b: o.xLabel ? 36 : 22 };
    var svg = el("svg", { width: W, height: H, viewBox: "0 0 " + W + " " + H, role: "img", "aria-label": o.ariaLabel || "" });
    container.insertBefore(svg, container.firstChild);
    var xs = o.x, x0 = xs[0], x1 = xs[xs.length - 1];
    var lo = Infinity, hi = -Infinity;
    o.series.forEach(function (s) { s.values.forEach(function (v) { if (v < lo) lo = v; if (v > hi) hi = v; }); });
    if (o.refLine != null) { lo = Math.min(lo, o.refLine); hi = Math.max(hi, o.refLine); }
    var pad = (hi - lo) * 0.08 || Math.max(Math.abs(hi) * 0.05, 0.01);
    var nt = niceTicks(lo - pad, hi + pad, 4), yt = nt.ticks;
    var y0 = Math.min(yt[0], lo), y1 = Math.max(yt[yt.length - 1], hi);
    var digits = Math.max(0, -Math.floor(Math.log10(nt.step) + 1e-9));
    var yf = o.yFormat || function (v) { return fmt(v, digits); };
    function X(v) { return m.l + (v - x0) / (x1 - x0) * (W - m.l - m.r); }
    function Y(v) { return H - m.b - (v - y0) / (y1 - y0) * (H - m.t - m.b); }

    if (o.shade) el("rect", { x: X(o.shade[0]), y: m.t, width: X(o.shade[1]) - X(o.shade[0]), height: H - m.t - m.b, class: "cs-shade" }, svg);
    yt.forEach(function (v) {
      if (v < y0 - 1e-12 || v > y1 + 1e-12) return;
      el("line", { x1: m.l, x2: W - m.r, y1: Y(v), y2: Y(v), class: "cs-grid" }, svg);
      var t = el("text", { x: m.l - 6, y: Y(v) + 4, class: "cs-axis", "text-anchor": "end" }, svg); t.textContent = yf(v);
    });
    var xt = o.xTicks || niceTicks(x0, x1, 4).ticks;
    xt.forEach(function (v) {
      var t = el("text", { x: X(v), y: H - m.b + 15, class: "cs-axis", "text-anchor": "middle" }, svg);
      t.textContent = (o.xFormat || String)(v);
    });
    if (o.xLabel) { var xl = el("text", { x: (m.l + W - m.r) / 2, y: H - 4, class: "cs-axis", "text-anchor": "middle" }, svg); xl.textContent = o.xLabel; }
    if (o.refLine != null) el("line", { x1: m.l, x2: W - m.r, y1: Y(o.refLine), y2: Y(o.refLine), class: "cs-ref" }, svg);

    // Lines, then direct labels at the right end (nudged apart only when they touch).
    var ends = [];
    o.series.forEach(function (s) {
      var d = s.values.map(function (v, i) { return (i ? "L" : "M") + X(xs[i]).toFixed(1) + "," + Y(v).toFixed(1); }).join("");
      var p = el("path", { d: d, class: "cs-line" + (s.dash ? " cs-dash" : ""), style: "stroke:" + s.color }, svg);
      ends.push({ s: s, y: Y(s.values[s.values.length - 1]) });
    });
    ends.sort(function (a, b) { return a.y - b.y; });
    for (var k = 1; k < ends.length; k++) if (ends[k].y - ends[k - 1].y < 13) ends[k].y = ends[k - 1].y + 13;
    var bottom = H - m.b - 4, over = ends.length ? ends[ends.length - 1].y - bottom : 0;
    if (over > 0) ends.forEach(function (e) { e.y -= over; });
    ends.forEach(function (e) {
      if (e.s.noLabel) return;
      el("line", { x1: W - m.r + 3, x2: W - m.r + 11, y1: e.y, y2: e.y, class: "cs-key" + (e.s.dash ? " cs-dash" : ""), style: "stroke:" + e.s.color }, svg);
      var t = el("text", { x: W - m.r + 14, y: e.y + 4, class: "cs-label" }, svg); t.textContent = e.s.short || e.s.name;
    });

    // Hover layer: crosshair, ringed dots and a tooltip with every series at that step.
    var tip = tooltip(container);
    var cross = el("line", { y1: m.t, y2: H - m.b, class: "cs-cross", visibility: "hidden" }, svg);
    var dots = o.series.map(function (s) { return el("circle", { r: 4, class: "cs-dot", style: "fill:" + s.color, visibility: "hidden" }, svg); });
    var hit = el("rect", { x: m.l, y: m.t, width: W - m.l - m.r, height: H - m.t - m.b, class: "cs-hit" }, svg);
    function move(ev) {
      var r = svg.getBoundingClientRect(), px = (ev.touches ? ev.touches[0].clientX : ev.clientX) - r.left;
      var i = Math.round((px - m.l) / (W - m.l - m.r) * (xs.length - 1));
      i = Math.max(0, Math.min(xs.length - 1, i));
      cross.setAttribute("x1", X(xs[i])); cross.setAttribute("x2", X(xs[i])); cross.setAttribute("visibility", "visible");
      var rows = o.series.map(function (s, j) {
        dots[j].setAttribute("cx", X(xs[i])); dots[j].setAttribute("cy", Y(s.values[i])); dots[j].setAttribute("visibility", "visible");
        return '<div><span class="cs-sw' + (s.dash ? " cs-sw-dash" : "") + '" style="--c:' + s.color + '"></span>' + s.name + ': <b>' + (o.tipFormat || yf)(s.values[i]) + "</b></div>";
      });
      tip.show('<div class="cs-tip-h">' + (o.tipTitle ? o.tipTitle(i) : xs[i]) + "</div>" + rows.join(""), X(xs[i]), m.t + 10);
    }
    function leave() { cross.setAttribute("visibility", "hidden"); dots.forEach(function (d) { d.setAttribute("visibility", "hidden"); }); tip.hide(); }
    hit.addEventListener("mousemove", move); hit.addEventListener("mouseleave", leave);
    hit.addEventListener("touchstart", move, { passive: true }); hit.addEventListener("touchmove", move, { passive: true });
  }

  /* Signed log scale, linear near zero, as in evidence_plot.py. */
  function symlog(x, c) { c = c || 0.1; return Math.sign(x) * Math.log10(1 + Math.abs(x) / c); }

  /*
   * stripPlot(container, {
   *   rows: [{key, label}], points: [{row, value, cls, shape, html, id}],
   *   bands: {rowKey: [lo, hi]}, ticks: [...] })
   */
  function stripPlot(container, o) {
    container.classList.add("cs-chart");
    var old = container.querySelector("svg"); if (old) old.remove();
    var W = Math.max(300, container.clientWidth), narrow = W < 560;
    var rowH = 46, m = { l: narrow ? 92 : 150, r: 12, t: 22, b: 34 };
    var H = m.t + m.b + rowH * o.rows.length;
    var svg = el("svg", { width: W, height: H, viewBox: "0 0 " + W + " " + H, role: "img", "aria-label": o.ariaLabel || "" });
    container.insertBefore(svg, container.firstChild);
    var lo = symlog(-1.6), hi = symlog(4.5);
    o.points.forEach(function (p) { lo = Math.min(lo, symlog(p.value) - 0.05); hi = Math.max(hi, symlog(p.value) + 0.05); });
    function X(v) { return m.l + (symlog(v) - lo) / (hi - lo) * (W - m.l - m.r); }
    var ticks = o.ticks || (narrow ? [-1, -0.2, 0, 0.1, 0.5, 2] : [-1.5, -0.5, -0.2, -0.1, 0, 0.05, 0.1, 0.2, 0.5, 1, 2, 4]);
    ticks.forEach(function (v) {
      el("line", { x1: X(v), x2: X(v), y1: m.t, y2: H - m.b, class: v === 0 ? "cs-ref-solid" : "cs-grid" }, svg);
      var t = el("text", { x: X(v), y: H - m.b + 15, class: "cs-axis", "text-anchor": "middle" }, svg); t.textContent = String(v).replace("-", "\u2212");
    });
    var xl = el("text", { x: (m.l + W - m.r) / 2, y: H - 3, class: "cs-axis", "text-anchor": "middle" }, svg);
    xl.textContent = "cross-price elasticity (signed log scale)";
    var c1 = el("text", { x: X(0) - 6, y: 13, class: "cs-axis", "text-anchor": "end" }, svg); c1.textContent = "← complements";
    var c2 = el("text", { x: X(0) + 6, y: 13, class: "cs-axis" }, svg); c2.textContent = "substitutes →";

    var tip = tooltip(container);
    o.rows.forEach(function (row, k) {
      var yc = m.t + rowH * k + rowH / 2;
      if (k) el("line", { x1: m.l, x2: W - m.r, y1: m.t + rowH * k, y2: m.t + rowH * k, class: "cs-grid" }, svg);
      var lab = el("text", { x: m.l - 8, y: yc - (narrow ? 2 : 0), class: "cs-label", "text-anchor": "end" }, svg);
      if (narrow) {
        var a = el("tspan", { x: m.l - 8 }, lab); a.textContent = row.label.split(" | ")[0];
        var b = el("tspan", { x: m.l - 8, dy: 13, class: "cs-sub" }, lab); b.textContent = "wrt " + row.label.split(" | ")[1];
      } else lab.textContent = row.label.replace(" | ", " wrt ");
      var band = o.bands && o.bands[row.key];
      if (band) el("rect", { x: X(band[0]), y: yc - rowH * 0.36, width: Math.max(2, X(band[1]) - X(band[0])), height: rowH * 0.72, class: "cs-band", rx: 2 }, svg);
    });
    var rowIndex = {}; o.rows.forEach(function (r, k) { rowIndex[r.key] = k; });
    o.points.forEach(function (p) {
      var k = rowIndex[p.row]; if (k === undefined) return;
      var yc = m.t + rowH * k + rowH / 2 + p.jitter * rowH * 0.3, xc = X(p.value), g;
      if (p.shape === "tri") g = el("path", { d: "M" + xc + "," + (yc - 5.5) + "L" + (xc + 5) + "," + (yc + 3.5) + "L" + (xc - 5) + "," + (yc + 3.5) + "Z" }, svg);
      else if (p.shape === "sq") g = el("rect", { x: xc - 4, y: yc - 4, width: 8, height: 8 }, svg);
      else g = el("circle", { cx: xc, cy: yc, r: 4.5 }, svg);
      g.setAttribute("class", "cs-pt " + p.cls); g.setAttribute("tabindex", "0");
      g.addEventListener("mouseenter", function () { tip.show(p.html, xc, yc); });
      g.addEventListener("focus", function () { tip.show(p.html, xc, yc); });
      g.addEventListener("click", function () { tip.show(p.html, xc, yc); });
      g.addEventListener("mouseleave", tip.hide); g.addEventListener("blur", tip.hide);
    });
  }

  function debounce(fn, ms) { var h; return function () { clearTimeout(h); h = setTimeout(fn, ms); }; }

  window.CSCharts = { lineChart: lineChart, stripPlot: stripPlot, fmt: fmt, symlog: symlog, debounce: debounce };
})();
