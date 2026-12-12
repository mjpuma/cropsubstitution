/*
 * Interactive toy model page (explorer.md). Builds the controls, reruns the
 * JavaScript port of the toy on every change and redraws the charts and tables.
 */
(function () {
  "use strict";
  var root = document.getElementById("toy-explorer");
  if (!root || !window.ToyModel || !window.CSCharts) return;
  var TM = window.ToyModel, CC = window.CSCharts, fmt = CC.fmt;
  var NY = TM.N_YEAR;

  function T(key, text) { return '<abbr class="cs-term" data-term="' + key + '" tabindex="0">' + text + "</abbr>"; }
  var COLOR = { wheat: "var(--cs-wheat)", rice: "var(--cs-rice)", maize: "var(--cs-maize)" };

  // Slider definitions. "path" addresses the ToyModel parameter object.
  var GROUPS = [
    { title: "Substitution", items: [
      { path: "xi", label: T("substitution-scale", "Substitution scale") + " ξ", min: 0, max: 1, step: 0.05, f: function (v) { return v.toFixed(2); } },
      { path: "rho.wheat_rice", label: T("substitutability", "ρ") + " wheat–rice", min: 0, max: 1, step: 0.05, f: function (v) { return v.toFixed(2); } },
      { path: "rho.wheat_maize", label: T("substitutability", "ρ") + " wheat–maize", min: 0, max: 1, step: 0.05, f: function (v) { return v.toFixed(2); } },
      { path: "rho.rice_maize", label: T("substitutability", "ρ") + " rice–maize", min: 0, max: 1, step: 0.05, f: function (v) { return v.toFixed(2); } }
    ] },
    { title: "Demand and supply", items: [
      { path: "alpha.rice", label: T("inverse-demand-elasticity", "α") + " rice", min: 1, max: 6, step: 0.1, f: function (v) { return v.toFixed(1); } },
      { path: "alpha.maize", label: T("inverse-demand-elasticity", "α") + " maize", min: 1, max: 6, step: 0.1, f: function (v) { return v.toFixed(1); } },
      { path: "alpha.wheat", label: T("inverse-demand-elasticity", "α") + " wheat (elasticities only)", min: 1, max: 6, step: 0.1, f: function (v) { return v.toFixed(1); } },
      { path: "supplyElasticity", label: T("supply-elasticity", "Supply elasticity"), min: 0, max: 1, step: 0.05, f: function (v) { return v.toFixed(2); } }
    ] },
    { title: "Wheat price shock", items: [
      { path: "rise", label: "Peak wheat price change", min: -0.5, max: 2, step: 0.05, f: function (v) { return (v >= 0 ? "+" : "−") + Math.round(Math.abs(v) * 100) + "%"; } },
      { path: "ramp", label: "Rise time", min: 1, max: 24, step: 1, f: months },
      { path: "hold", label: "Plateau", min: 0, max: 24, step: 1, f: months },
      { path: "halfLife", label: "Decay half-life", min: 1, max: 24, step: 1, f: months }
    ] }
  ];
  var pct0 = function (v) { return Math.round(v * 100) + "%"; };
  GROUPS.push({ title: "Feed channel (off when both feed shares are 0)", feed: true, items: [
    { path: "feed.phi.wheat", label: "Wheat used as " + T("feed-demand", "feed"), min: 0, max: 0.9, step: 0.01, f: pct0 },
    { path: "feed.phi.maize", label: "Maize used as feed", min: 0, max: 0.95, step: 0.01, f: pct0 },
    { path: "feed.v_wm", label: "Wheat use ÷ maize use", min: 0.05, max: 4, step: 0.01, f: function (v) { return v.toFixed(2); } },
    { path: "feed.tau", label: "Switching " + T("feed-threshold", "threshold") + " (price premium)", min: 0, max: 0.5, step: 0.01, f: pct0 },
    { path: "feed.width", label: "Switching band", min: 0.05, max: 1, step: 0.01, f: pct0 },
    { path: "feed.smax", label: "Largest share of feed that switches", min: 0, max: 1, step: 0.05, f: pct0 }
  ] });
  function months(v) { var m = v / 2; return (m === 1 ? "1 month" : fmt(m, m % 1 ? 1 : 0) + " months"); }

  function get(o, path) { return path.split(".").reduce(function (a, k) { return a[k]; }, o); }
  function set(o, path, v) { var ks = path.split("."), last = ks.pop(); ks.reduce(function (a, k) { return a[k]; }, o)[last] = v; }

  var params = JSON.parse(JSON.stringify(TM.DEFAULTS));
  // Restore a shared configuration from the URL (?xi=0.6&rise=1 ...).
  var q = new URLSearchParams(location.search);
  GROUPS.forEach(function (g) { g.items.forEach(function (it) {
    var key = it.path.replace(/\./g, "_");
    if (q.has(key) && !isNaN(parseFloat(q.get(key)))) set(params, it.path, Math.min(it.max, Math.max(it.min, parseFloat(q.get(key)))));
  }); });

  // ---- controls ----
  var ctl = root.querySelector(".cs-controls");
  var inputs = {};
  GROUPS.forEach(function (g) {
    var fs = document.createElement("fieldset");
    fs.innerHTML = "<legend>" + g.title + "</legend>";
    g.items.forEach(function (it) {
      var id = "cs-" + it.path.replace(/\./g, "-");
      var row = document.createElement("div"); row.className = "cs-slider";
      row.innerHTML = '<label for="' + id + '">' + it.label + '</label><output for="' + id + '"></output>' +
        '<input type="range" id="' + id + '" min="' + it.min + '" max="' + it.max + '" step="' + it.step + '">';
      var inp = row.querySelector("input"), out = row.querySelector("output");
      inp.value = get(params, it.path); out.textContent = it.f(+inp.value);
      inp.addEventListener("input", function () { set(params, it.path, +inp.value); out.textContent = it.f(+inp.value); schedule(); });
      inputs[it.path] = { inp: inp, out: out, it: it };
      fs.appendChild(row);
    });
    if (g.feed) {
      var pre = document.createElement("div"); pre.className = "cs-presets";
      pre.innerHTML = '<span class="cs-muted">Feed shares from USDA PSD (2025):</span> ' +
        ["Off", "India", "China", "European Union", "United States"].map(function (n) {
          return '<button type="button" class="md-button" data-region="' + n + '">' + n + "</button>";
        }).join("");
      pre.addEventListener("click", function (e) {
        var n = e.target.getAttribute("data-region"); if (!n) return;
        var src = n === "Off" ? { phi: { wheat: 0, rice: 0, maize: 0 }, v_wm: 1 } : TM.FEED_REGIONS[n];
        params.feed.phi.wheat = src.phi.wheat; params.feed.phi.maize = src.phi.maize; params.feed.v_wm = src.v_wm;
        syncControls(); schedule();
      });
      fs.insertBefore(pre, fs.children[1]);
    }
    ctl.appendChild(fs);
  });
  var bar = document.createElement("div"); bar.className = "cs-buttons";
  bar.innerHTML = '<button type="button" class="md-button" data-act="reset">Reset to the toy’s values</button>' +
    '<button type="button" class="md-button" data-act="off">Switch substitution off (ξ = 0)</button>' +
    '<button type="button" class="md-button" data-act="csv">Download this run (CSV)</button>';
  ctl.appendChild(bar);
  bar.addEventListener("click", function (e) {
    var act = e.target.getAttribute("data-act");
    if (act === "reset") params = JSON.parse(JSON.stringify(TM.DEFAULTS));
    if (act === "off") params.xi = 0;
    if (act === "csv") return downloadCsv();
    syncControls();
    schedule();
  });

  function syncControls() {
    Object.keys(inputs).forEach(function (p) { var x = inputs[p]; x.inp.value = get(params, p); x.out.textContent = x.it.f(+x.inp.value); });
  }

  // ---- literature summary for the elasticity table ----
  var lit = null;
  fetch(root.getAttribute("data-evidence")).then(function (r) { return r.json(); }).then(function (d) {
    lit = {};
    d.estimates.forEach(function (e) {
      if (!e.agrimate || e.data_type === "feed-model") return;
      if (e.concept !== "M" && e.concept !== "H") return;
      var k = e.demand_for + "|" + e.price_of + "|" + e.concept;
      (lit[k] = lit[k] || []).push(e.value);
    });
    render();
  }).catch(function () { lit = {}; render(); });

  function median(a) { var s = a.slice().sort(function (x, y) { return x - y; }), n = s.length; return n % 2 ? s[(n - 1) / 2] : (s[n / 2 - 1] + s[n / 2]) / 2; }

  // ---- rendering ----
  var run = null;
  var raf = 0;
  function schedule() { cancelAnimationFrame(raf); raf = requestAnimationFrame(render); }

  function pct(v) { return (v >= 0 ? "+" : "−") + Math.abs(v * 100).toFixed(1) + "%"; }
  function extreme(a) { return a.reduce(function (b, v) { return Math.abs(v) > Math.abs(b) ? v : b; }, 0); }

  function render() {
    run = TM.simulate(params);
    var years = run.t.map(function (t) { return t / NY; });
    var shade = [TM.SHOCK_START / NY, (TM.SHOCK_START + params.ramp + params.hold) / NY];
    var tipTitle = function (i) { return "Year " + (Math.floor(i / NY) + 1) + ", step " + (i % NY + 1) + " of " + NY; };
    var common = { x: years, shade: shade, xTicks: [0, 1, 2, 3], xFormat: function (v) { return "yr " + v; }, tipTitle: tipTitle };
    function chg(a, b) { return a.map(function (v, t) { return 100 * (v / b[t] - 1); }); }
    var pf = function (v) { return fmt(v, 1) + "%"; };

    CC.lineChart(root.querySelector('[data-chart="wheat"]'), Object.assign({}, common, {
      ariaLabel: "Imposed wheat price index and its undisturbed reference",
      series: [{ name: "wheat price", short: "shocked", color: COLOR.wheat, values: run.P[0] },
               { name: "undisturbed reference", short: "reference", color: COLOR.wheat, values: run.pbar[0], dash: true }],
      tipFormat: function (v) { return v.toFixed(3); } }));
    CC.lineChart(root.querySelector('[data-chart="M"]'), Object.assign({}, common, {
      ariaLabel: "Substitution factor M for rice and maize", refLine: 1,
      series: [{ name: "rice M", short: "rice", color: COLOR.rice, values: run.M[1] },
               { name: "maize M", short: "maize", color: COLOR.maize, values: run.M[2] }],
      tipFormat: function (v) { return v.toFixed(4); } }));
    CC.lineChart(root.querySelector('[data-chart="price"]'), Object.assign({}, common, {
      ariaLabel: "Rice and maize price change against the undisturbed run, percent", refLine: 0,
      yFormat: function (v) { return fmt(v, Math.abs(v) < 10 && v % 1 ? 1 : 0); }, tipFormat: pf,
      series: [{ name: "rice price", short: "rice", color: COLOR.rice, values: chg(run.P[1], run.pbar[1]) },
               { name: "maize price", short: "maize", color: COLOR.maize, values: chg(run.P[2], run.pbar[2]) }] }));
    CC.lineChart(root.querySelector('[data-chart="cons"]'), Object.assign({}, common, {
      ariaLabel: "Rice and maize consumption change against the undisturbed run, percent", refLine: 0,
      yFormat: function (v) { return fmt(v, Math.abs(v) < 10 && v % 1 ? 1 : 0); }, tipFormat: pf,
      series: [{ name: "rice consumption", short: "rice", color: COLOR.rice, values: chg(run.C[1], run.c_ref[1]) },
               { name: "maize consumption", short: "maize", color: COLOR.maize, values: chg(run.C[2], run.c_ref[2]) }] }));

    // Largest response over the run (signed), rice and maize.
    var rows = [
      ["Demand shift at unchanged price (" + T("substitution-factor", "M") + " − 1)", function (g) { return extreme(run.M[g].map(function (v) { return v - 1; })); }],
      ["Price change", function (g) { return extreme(run.P[g].map(function (v, t) { return v / run.pbar[g][t] - 1; })); }],
      ["Consumption change", function (g) { return extreme(run.C[g].map(function (v, t) { return v / run.c_ref[g][t] - 1; })); }]
    ];
    var spend = extreme(run.t.map(function (t) {
      var s = 0, s0 = 0; [1, 2].forEach(function (g) { s += run.P[g][t] * run.D[g][t]; s0 += run.pbar[g][t] * run.q_ref[g][t]; }); return s / s0 - 1;
    }));
    var tPeak = run.ratio_w.reduce(function (b, v, i) { return Math.abs(v - 1) > Math.abs(run.ratio_w[b] - 1) ? i : b; }, 0);
    var ratioWM = run.P[0][tPeak] / run.P[2][tPeak];
    var html = "<thead><tr><th>Largest response</th><th>Rice</th><th>Maize</th></tr></thead><tbody>" +
      rows.map(function (r) { return "<tr><td>" + r[0] + "</td><td>" + pct(r[1](1)) + "</td><td>" + pct(r[1](2)) + "</td></tr>"; }).join("") +
      '<tr><td>Rice + maize purchasers’ spending</td><td colspan="2">' + pct(spend) + "</td></tr>" +
      '<tr><td>Wheat-to-maize price ratio at the wheat peak</td><td colspan="2">' + ratioWM.toFixed(2) + "</td></tr></tbody>";
    root.querySelector(".cs-peaks").innerHTML = html;

    // Implied elasticities against the literature.
    var lp = root.getAttribute("data-literature");
    var el = TM.impliedElasticities(params).map(function (e) {
      function cell(c) {
        if (!lit) return "…";
        var v = lit[e.crop + "|" + e.wrt + "|" + c];
        if (!v || !v.length) return "—";
        return fmt(median(v), 2) + ' <span class="cs-muted">(n = ' + v.length + ")</span>";
      }
      return "<tr><td>" + e.crop + " wrt " + e.wrt + "</td><td>" + e.rho.toFixed(2) + "</td><td>" + e.alpha.toFixed(1) +
        "</td><td><b>" + e.eta.toFixed(3) + "</b></td><td>" + cell("H") + "</td><td>" + cell("M") +
        '</td><td><a href="' + lp + "#pair=" + e.crop + "|" + e.wrt + '">estimates</a></td></tr>';
    }).join("");
    root.querySelector(".cs-eta tbody").innerHTML = el;

    // Keep the configuration in the URL so it can be shared.
    var qs = new URLSearchParams();
    Object.keys(inputs).forEach(function (p) { if (get(params, p) !== get(TM.DEFAULTS, p)) qs.set(p.replace(/\./g, "_"), get(params, p)); });
    var s = qs.toString();
    history.replaceState(null, "", location.pathname + (s ? "?" + s : "") + location.hash);
  }

  function downloadCsv() {
    if (!run) return;
    var head = ["step", "year", "wheat_P", "wheat_Pbar", "rice_P", "rice_Pbar", "maize_P", "maize_Pbar", "rice_M", "maize_M",
                "rice_A_d", "maize_A_d", "rice_A_c", "maize_A_c", "rice_C", "rice_C_ref", "maize_C", "maize_C_ref"];
    var lines = ["# toy model run; parameters: " + JSON.stringify(params), head.join(",")];
    run.t.forEach(function (t) {
      lines.push([t, (t / NY).toFixed(4), run.P[0][t], run.pbar[0][t], run.P[1][t], run.pbar[1][t], run.P[2][t], run.pbar[2][t],
        run.M[1][t], run.M[2][t], run.A_d[1][t], run.A_d[2][t], run.A_c[1][t], run.A_c[2][t],
        run.C[1][t], run.c_ref[1][t], run.C[2][t], run.c_ref[2][t]].join(","));
    });
    var a = document.createElement("a");
    a.href = URL.createObjectURL(new Blob([lines.join("\n")], { type: "text/csv" }));
    a.download = "toy_run.csv"; document.body.appendChild(a); a.click(); a.remove();
  }

  render();
  window.addEventListener("resize", CC.debounce(render, 150));
})();
