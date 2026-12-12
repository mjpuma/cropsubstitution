/*
 * Literature explorer page (literature.md). Loads data/evidence.json, which
 * evidence/evidence_plot.py writes from the evidence CSV and the crisis
 * episode table, and offers filters, a strip plot and a sortable table.
 */
(function () {
  "use strict";
  var root = document.getElementById("lit-explorer");
  if (!root || !window.CSCharts) return;
  var CC = window.CSCharts, fmt = CC.fmt;

  var PAIRS = [["rice", "wheat"], ["wheat", "rice"], ["maize", "wheat"], ["wheat", "maize"], ["maize", "rice"], ["rice", "maize"]];
  var CONCEPT = { M: "Marshallian", H: "Hicksian", unstated: "not stated", feed: "feed demand (model)" };
  var VERIF = { primary: "P", "working-paper": "WP", secondary: "S", "not-reverified": "U" };
  var VERIF_LONG = { primary: "read in primary source", "working-paper": "read in working-paper version", secondary: "secondary source only", "not-reverified": "not re-verified" };
  var OVERLAP = { during: "collected during", spans: "series includes", none: "no overlap", unknown: "period not stated" };

  var data = null, sortKey = "pair", sortDir = 1, showAll = false, PAGE = 25;
  var state = { pair: "all", concept: "all", crisis: "all", episode: "any", dtype: "all", verified: false, agrimate: true, q: "", xiLo: 0.3, xiHi: 0.6 };

  function readHash() {
    var h = new URLSearchParams(location.hash.slice(1));
    ["pair", "concept", "crisis", "episode", "dtype"].forEach(function (k) { if (h.has(k)) state[k] = h.get(k); });
    if (h.has("verified")) state.verified = h.get("verified") === "1";
    state.agrimate = h.get("all") !== "1";
  }
  function writeHash() {
    var h = new URLSearchParams();
    ["pair", "concept", "crisis", "episode", "dtype"].forEach(function (k) {
      if (state[k] !== "all" && state[k] !== "any") h.set(k, state[k]);
    });
    if (state.verified) h.set("verified", "1");
    if (!state.agrimate) h.set("all", "1");
    var s = h.toString();
    history.replaceState(null, "", location.pathname + location.search + (s ? "#" + s : ""));
  }

  function T(key, text) { return '<abbr class="cs-term" data-term="' + key + '" tabindex="0">' + text + "</abbr>"; }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }

  function episodeName(id) { var e = data.episodes.find(function (x) { return x.id === id; }); return e ? e.id.replace("-", "/") : id; }
  function crisisText(e) {
    if (e.crisis_overlap === "during") return "Collected during the " + e.crisis_episodes.map(episodeName).join(" and ") + " window";
    if (e.crisis_overlap === "spans") return "Series includes the " + e.crisis_episodes.map(episodeName).join(" and ") + " window";
    if (e.crisis_overlap === "none") return "No overlap with a crisis window";
    return "Data period not stated";
  }

  function matches(e) {
    var s = state;
    if (s.pair !== "all" && e.demand_for + "|" + e.price_of !== s.pair) return false;
    if (s.concept !== "all") {
      if (s.concept === "other" ? (e.concept === "M" || e.concept === "H") : e.concept !== s.concept) return false;
    }
    if (s.dtype !== "all" && e.data_type !== s.dtype) return false;
    if (s.agrimate && !e.agrimate) return false;
    if (s.verified && e.verification !== "primary" && e.verification !== "working-paper") return false;
    if (s.crisis === "any" && e.crisis_overlap !== "during" && e.crisis_overlap !== "spans") return false;
    if (s.crisis !== "all" && s.crisis !== "any" && e.crisis_overlap !== s.crisis) return false;
    if (s.episode !== "any" && e.crisis_episodes.indexOf(s.episode) < 0) return false;
    if (s.q) {
      var hay = (e.study + " " + e.country + " " + e.method + " " + e.note).toLowerCase();
      if (hay.indexOf(s.q.toLowerCase()) < 0) return false;
    }
    return true;
  }

  // Deterministic jitter so dots do not jump about when filters change.
  function jitter(id, i) { var h = 0, s = id + ":" + i; for (var k = 0; k < s.length; k++) h = (h * 31 + s.charCodeAt(k)) | 0; return ((h >>> 0) % 1000) / 1000 * 2 - 1; }

  function median(a) { var s = a.slice().sort(function (x, y) { return x - y; }), n = s.length; return n % 2 ? s[(n - 1) / 2] : (s[n / 2 - 1] + s[n / 2]) / 2; }

  function toyEta(g, h, xi) { return xi * data.toy.rho[g + "|" + h] / data.toy.alpha[g]; }

  function buildControls() {
    var ctl = root.querySelector(".cs-filters");
    var opt = function (v, t) { return '<option value="' + v + '">' + t + "</option>"; };
    var dtypes = Array.from(new Set(data.estimates.map(function (e) { return e.data_type; }))).sort();
    ctl.innerHTML =
      '<label>Direction<select data-k="pair">' + opt("all", "All six") + PAIRS.map(function (p) { return opt(p.join("|"), p[0] + " demand wrt " + p[1] + " price"); }).join("") + "</select></label>" +
      '<label>Crisis windows<select data-k="crisis">' + opt("all", "All estimates") + opt("during", "Data collected during a crisis window") +
        opt("spans", "Long series that include a window") + opt("any", "Any overlap with a window") + opt("none", "No overlap") + opt("unknown", "Period not stated") + "</select></label>" +
      '<label>Episode<select data-k="episode">' + opt("any", "Any") + data.episodes.map(function (e) { return opt(e.id, e.name); }).join("") + "</select></label>" +
      '<label>Concept<select data-k="concept">' + opt("all", "All") + opt("H", "Hicksian (compensated)") + opt("M", "Marshallian (gross)") + opt("other", "Other or not stated") + "</select></label>" +
      '<label>Data<select data-k="dtype">' + opt("all", "All") + dtypes.map(function (d) { return opt(d, d); }).join("") + "</select></label>" +
      '<label>Search<input type="search" data-k="q" placeholder="Study, country, method"></label>' +
      '<label class="cs-check"><input type="checkbox" data-k="agrimate"> Relevant to Agrimate only</label>' +
      '<label class="cs-check"><input type="checkbox" data-k="verified"> Verified values only</label>' +
      '<label class="cs-xi">Toy band: ξ from <output data-o="xiLo"></output> to <output data-o="xiHi"></output>' +
        '<span class="cs-xi-pair"><input type="range" data-k="xiLo" min="0" max="1" step="0.05" aria-label="Lower ξ"><input type="range" data-k="xiHi" min="0" max="1" step="0.05" aria-label="Upper ξ"></span></label>' +
      '<button type="button" class="md-button" data-act="clear">Clear filters</button>';
    ctl.querySelectorAll("[data-k]").forEach(function (inp) {
      var k = inp.getAttribute("data-k");
      if (inp.type === "checkbox") inp.checked = state[k]; else inp.value = state[k];
      inp.addEventListener(inp.tagName === "SELECT" || inp.type === "checkbox" ? "change" : "input", function () {
        if (inp.type === "checkbox") state[k] = inp.checked;
        else if (inp.type === "range") {
          state[k] = +inp.value;
          if (state.xiLo > state.xiHi) { if (k === "xiLo") state.xiHi = state.xiLo; else state.xiLo = state.xiHi; syncInputs(); }
        } else state[k] = inp.value;
        update();
      });
    });
    ctl.querySelector('[data-act="clear"]').addEventListener("click", function () {
      state = { pair: "all", concept: "all", crisis: "all", episode: "any", dtype: "all", verified: false, agrimate: state.agrimate, q: "", xiLo: state.xiLo, xiHi: state.xiHi };
      syncInputs(); update();
    });
  }
  function syncInputs() {
    root.querySelectorAll(".cs-filters [data-k]").forEach(function (inp) {
      var k = inp.getAttribute("data-k"); if (inp.type === "checkbox") inp.checked = state[k]; else inp.value = state[k];
    });
  }

  function update() {
    writeHash();
    root.querySelector('[data-o="xiLo"]').textContent = state.xiLo.toFixed(2);
    root.querySelector('[data-o="xiHi"]').textContent = state.xiHi.toFixed(2);
    var rows = data.estimates.filter(matches);
    var studies = new Set(rows.map(function (e) { return e.study; }));
    var vals = rows.map(function (e) { return e.value; });
    var sum = root.querySelector(".cs-summary");
    if (!rows.length) sum.innerHTML = "<b>No estimates match these filters.</b>";
    else sum.innerHTML = (state.agrimate ? "Showing estimates relevant to Agrimate. " : "Showing all estimates. ") + "<b>" + rows.length + "</b> estimate" + (rows.length > 1 ? "s" : "") + " from <b>" + studies.size + "</b> stud" + (studies.size > 1 ? "ies" : "y") +
      ". Median " + fmt(median(vals), 2) + "; " + Math.round(100 * vals.filter(function (v) { return v > 0; }).length / vals.length) + "% positive (" + T("substitutes", "substitutes") + ")." +
      (state.pair === "all" && studies.size > 1 ? ' <span class="cs-muted">The median pools all six directions; pick one for a meaningful figure.</span>' : "");

    var bands = {};
    PAIRS.forEach(function (p) { bands[p.join("|")] = [toyEta(p[0], p[1], state.xiLo), toyEta(p[0], p[1], state.xiHi)]; });
    var shown = state.pair === "all" ? PAIRS : PAIRS.filter(function (p) { return p.join("|") === state.pair; });
    CC.stripPlot(root.querySelector('[data-chart="strip"]'), {
      ariaLabel: "Published cross-price elasticities by direction, with the toy model's implied range",
      rows: shown.map(function (p) { return { key: p.join("|"), label: p[0] + " | " + p[1] }; }),
      bands: bands,
      points: rows.map(function (e, i) {
        return {
          row: e.demand_for + "|" + e.price_of, value: e.value, jitter: jitter(e.id, data.estimates.indexOf(e)),
          shape: e.concept === "H" ? "tri" : e.concept === "M" ? "circ" : "sq",
          cls: "cs-" + e.crisis_overlap,
          html: '<div class="cs-tip-h">' + esc(e.study) + "</div><div>" + esc(e.country) + "</div>" +
            "<div>" + e.demand_for + " demand wrt " + e.price_of + " price: <b>" + fmt(e.value, 3) + "</b> (" + CONCEPT[e.concept] + ")</div>" +
            "<div>" + esc(e.data_type) + ", " + esc(e.period) + "</div><div>" + crisisText(e) + "</div>"
        };
      })
    });

    // Table
    var key = {
      pair: function (e) { return PAIRS.findIndex(function (p) { return p[0] === e.demand_for && p[1] === e.price_of; }) * 1000 + e.value; },
      value: function (e) { return e.value; }, study: function (e) { return e.study; },
      period: function (e) { return e.year_start == null ? 9999 : e.year_start; }, crisis: function (e) { return ["during", "spans", "none", "unknown"].indexOf(e.crisis_overlap); }
    }[sortKey];
    rows.sort(function (a, b) { var x = key(a), y = key(b); return (x < y ? -1 : x > y ? 1 : 0) * sortDir; });
    var more = root.querySelector(".cs-more");
    if (rows.length > PAGE) {
      more.style.display = "";
      more.textContent = showAll ? "Show the first " + PAGE + " only" : "Show all " + rows.length + " estimates";
    } else more.style.display = "none";
    var visible = showAll ? rows : rows.slice(0, PAGE);
    root.querySelector(".cs-lit-table tbody").innerHTML = visible.map(function (e) {
      return "<tr><td>" + esc(e.study) + "</td><td>" + esc(e.country) + "</td><td>" + e.demand_for + " | " + e.price_of +
        '</td><td class="cs-num">' + fmt(e.value, 3) + "</td><td>" + (e.concept === "M" ? T("marshallian", "M") : e.concept === "H" ? T("hicksian", "H") : e.concept) + "</td><td>" + esc(e.data_type) + "<br><span class=\"cs-muted\">" + esc(e.method) + "</span></td><td>" + esc(e.period) +
        '</td><td><span class="cs-tag cs-tag-' + e.crisis_overlap + '">' + OVERLAP[e.crisis_overlap] + "</span>" +
        (e.crisis_episodes.length ? "<br>" + e.crisis_episodes.map(episodeName).join(", ") : "") +
        '</td><td title="' + VERIF_LONG[e.verification] + '">' + VERIF[e.verification] + "</td><td>" +
        (e.agrimate ? "Yes" + (e.population !== "whole country" ? '<br><span class="cs-muted">' + esc(e.population) + "</span>" : "")
                    : 'No<br><span class="cs-muted">' + esc(e.agrimate_reason) + "</span>") +
        '</td><td><a href="' + esc(e.source) + '" target="_blank" rel="noopener">source</a></td></tr>';
    }).join("");
  }

  function episodesTable() {
    var tb = root.querySelector(".cs-episodes tbody");
    tb.innerHTML = data.episodes.map(function (ep) {
      var d = data.estimates.filter(function (e) { return e.crisis_episodes.indexOf(ep.id) >= 0; });
      var during = d.filter(function (e) { return e.crisis_overlap === "during"; }), spans = d.filter(function (e) { return e.crisis_overlap === "spans"; });
      function studies(a) { return new Set(a.map(function (e) { return e.study; })).size; }
      function link(kind, a) {
        if (!a.length) return "none";
        return '<a href="#crisis=' + kind + "&episode=" + ep.id + '" data-jump="1">' + a.length + " (" + studies(a) + " stud" + (studies(a) > 1 ? "ies" : "y") + ")</a>";
      }
      return "<tr><td>" + esc(ep.name) + "</td><td>" + ep.start_year + (ep.end_year !== ep.start_year ? "–" + ep.end_year : "") +
        "</td><td>" + esc(ep.description) + ' <a href="' + esc(ep.source) + '" target="_blank" rel="noopener">source</a></td><td>' +
        link("during", during) + "</td><td>" + link("spans", spans) + "</td></tr>";
    }).join("");
    tb.addEventListener("click", function (ev) {
      var a = ev.target.closest("a[data-jump]"); if (!a) return;
      ev.preventDefault();
      var h = new URLSearchParams(a.getAttribute("href").slice(1));
      state.crisis = h.get("crisis"); state.episode = h.get("episode"); state.pair = "all"; state.agrimate = false;
      syncInputs(); update();
      root.querySelector(".cs-filters").scrollIntoView({ behavior: "smooth", block: "start" });
    });
  }

  function bindSort() {
    root.querySelectorAll(".cs-lit-table th[data-sort]").forEach(function (th) {
      th.setAttribute("tabindex", "0"); th.setAttribute("role", "button");
      function go() {
        var k = th.getAttribute("data-sort");
        if (sortKey === k) sortDir = -sortDir; else { sortKey = k; sortDir = 1; }
        root.querySelectorAll(".cs-lit-table th[data-sort]").forEach(function (o) { o.removeAttribute("aria-sort"); });
        th.setAttribute("aria-sort", sortDir > 0 ? "ascending" : "descending");
        update();
      }
      th.addEventListener("click", go);
      th.addEventListener("keydown", function (e) { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); go(); } });
    });
  }

  readHash();
  fetch(root.getAttribute("data-evidence")).then(function (r) { return r.json(); }).then(function (d) {
    data = d;
    buildControls(); episodesTable(); bindSort();
    root.querySelector(".cs-more").addEventListener("click", function () { showAll = !showAll; update(); });
    update();
    window.addEventListener("resize", CC.debounce(update, 150));
    window.addEventListener("hashchange", function () { readHash(); syncInputs(); update(); });
  }).catch(function (err) {
    root.querySelector(".cs-summary").textContent = "Could not load the evidence table (" + err + ").";
  });
})();
