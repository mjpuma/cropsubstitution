/*
 * JavaScript port of substitution_toy.py (the simulation and the
 * back-of-the-envelope parts, not the figures). Runs in the browser as
 * window.ToyModel and in Node via require() for testing against Python.
 *
 * Mechanism (see the mechanism page):
 *   M^g(t) = prod_{h != g} ( P^h(t) / Pbar^h(t) ) ** (xi * rho_gh / alpha^g)
 *   purchase share     A_d^g(t) = A_d* M^g(t)
 *   consumption share  A_c^g(t) = A_c* M^g(t - 1)
 */
(function (root, factory) {
  if (typeof module === "object" && module.exports) module.exports = factory();
  else root.ToyModel = factory();
})(typeof self !== "undefined" ? self : this, function () {
  "use strict";

  var CROPS = ["wheat", "rice", "maize"];
  var W = 0, R = 1, MZ = 2;
  var N_YEAR = 24;
  var T = 3 * N_YEAR;
  var SHOCK_START = N_YEAR;

  var DEFAULTS = {
    xi: 0.3,
    rise: 0.5,                 // peak proportional wheat price rise
    alpha: { wheat: 3.0, rice: 2.2, maize: 1.5 },
    rho: { wheat_rice: 0.3, wheat_maize: 0.4, rice_maize: 0.2 },
    supplyElasticity: 0.0,
    ramp: 6, hold: 6, halfLife: 6,   // steps (24 per year)
    aD: 0.15, aC: 0.15, epsC: 0.1,
    // Optional feed channel (off: every feed share zero). See substitution_toy.py.
    feed: { phi: { wheat: 0, rice: 0, maize: 0 }, v_wm: 1.0, tau: 0.15, width: 0.25, smax: 0.5 }
  };
  // Feed shares and wheat-to-maize use ratios from USDA PSD, 2025 market year.
  var FEED_REGIONS = {
    "India": { phi: { wheat: 0.06, rice: 0, maize: 0.58 }, v_wm: 2.25 },
    "China": { phi: { wheat: 0.22, rice: 0, maize: 0.74 }, v_wm: 0.47 },
    "European Union": { phi: { wheat: 0.44, rice: 0, maize: 0.73 }, v_wm: 1.55 },
    "United States": { phi: { wheat: 0.10, rice: 0, maize: 0.48 }, v_wm: 0.09 }
  };
  var FEED_PAIRS = { "2,0": true, "0,2": true };  // (gaining, losing): maize and wheat only

  function withDefaults(p) {
    var o = JSON.parse(JSON.stringify(DEFAULTS));
    p = p || {};
    Object.keys(p).forEach(function (k) {
      if (p[k] && typeof p[k] === "object" && !Array.isArray(p[k]) && o[k] && typeof o[k] === "object") {
        Object.keys(p[k]).forEach(function (j) {
          if (p[k][j] && typeof p[k][j] === "object" && o[k][j] && typeof o[k][j] === "object") {
            Object.keys(p[k][j]).forEach(function (i) { o[k][j][i] = p[k][j][i]; });
          } else o[k][j] = p[k][j];
        });
      } else if (p[k] !== undefined) {
        o[k] = p[k];
      }
    });
    return o;
  }

  function rhoMatrix(r) {
    return [
      [0, r.wheat_rice, r.wheat_maize],
      [r.wheat_rice, 0, r.rice_maize],
      [r.wheat_maize, r.rice_maize, 0]
    ];
  }

  function eta(g, h, xi, rho, alpha) {
    return xi * rho[g][h] / alpha[CROPS[g]];
  }

  function substitutionFactor(g, ratios, xi, rho, alpha) {
    var m = 1.0;
    for (var h = 0; h < 3; h++) if (h !== g) m *= Math.pow(ratios[h], eta(g, h, xi, rho, alpha));
    return m;
  }

  // Share of the dearer grain's feed use that moves to the other grain.
  function feedSwitch(q, feed) {
    if (feed.smax <= 0 || q <= 1.0 + feed.tau) return 0.0;
    var z = Math.min((Math.log(q) - Math.log(1.0 + feed.tau)) / Math.log(1.0 + feed.width), 1.0);
    return feed.smax * z * z * (3.0 - 2.0 * z);
  }

  // Food channel (smooth factor) on the food share, feed channel on the feed share.
  function totalFactor(g, mFood, prices, feed) {
    var phi = feed.phi, pg = phi[CROPS[g]];
    var m = (1.0 - pg) * mFood + pg;
    for (var h = 0; h < 3; h++) {
      if (FEED_PAIRS[g + "," + h]) {
        var vol = h === W ? feed.v_wm : 1.0 / feed.v_wm;
        m += phi[CROPS[h]] * vol * feedSwitch(prices[h] / prices[g], feed);
        m -= pg * feedSwitch(prices[g] / prices[h], feed);
      }
    }
    return m;
  }

  // Agrimate's share-based demand: D = B A P^-eps / [1 + A (P^(1-eps) - 1)]
  function shareDemand(budget, share, price, eps) {
    return budget * share * Math.pow(price, -eps) / (1.0 + share * (Math.pow(price, 1.0 - eps) - 1.0));
  }

  function clip01(x) { return Math.min(1, Math.max(0, x)); }

  // Price at which purchases equal supply q_ref (P / p_ref)^se. Newton on log price.
  function solvePrice(qRef, pRef, share, eps, pStart, se) {
    var p = pStart;
    for (var i = 0; i < 100; i++) {
      var d = shareDemand(1.0, share, p, eps);
      var q = qRef * Math.pow(p / pRef, se);
      var f = Math.log(d) - Math.log(q);
      var x = Math.pow(p, 1.0 - eps);
      var dlnd = -eps - share * (1.0 - eps) * x / (1.0 + share * (x - 1.0));
      var step = -f / (dlnd - se);
      p = p * Math.exp(step);
      if (Math.abs(step) < 1e-14) break;
    }
    return p;
  }

  function referencePrices() {
    var amp = { wheat: 0.06, rice: 0.04, maize: 0.05 };
    var phase = { wheat: 0, rice: 6, maize: 3 };
    return CROPS.map(function (c) {
      var a = new Array(T);
      for (var t = 0; t < T; t++) a[t] = 1.0 + amp[c] * Math.sin(2 * Math.PI * (t - phase[c]) / N_YEAR);
      return a;
    });
  }

  function wheatShockShape(ramp, hold, halfLife) {
    var s = new Array(T);
    for (var t = 0; t < T; t++) {
      if (t < SHOCK_START) s[t] = 0;
      else if (t < SHOCK_START + ramp) s[t] = (t - SHOCK_START + 1) / ramp;
      else if (t < SHOCK_START + ramp + hold) s[t] = 1.0;
      else s[t] = Math.pow(0.5, (t - (SHOCK_START + ramp + hold) + 1) / halfLife);
    }
    return s;
  }

  function zeros3(v) {
    return [0, 1, 2].map(function () { var a = new Array(T); for (var t = 0; t < T; t++) a[t] = v; return a; });
  }

  /*
   * Run the toy region. opts.wheatPath (array of P/Pbar for wheat) and
   * opts.pbarSeen (3 x T reference used inside M) mirror the Python options.
   */
  function simulate(params, opts) {
    var p = withDefaults(params);
    opts = opts || {};
    var alpha = p.alpha, xi = p.xi, se = p.supplyElasticity;
    var rho = rhoMatrix(p.rho);
    var pbar = referencePrices();
    var seen = opts.pbarSeen || pbar;
    var epsD = CROPS.map(function (c) { return 1.0 / alpha[c]; });

    var qRef = [0, 1, 2].map(function (g) { return pbar[g].map(function (pb) { return shareDemand(1.0, p.aD, pb, epsD[g]); }); });
    var cRef = [0, 1, 2].map(function (g) { return pbar[g].map(function (pb) { return shareDemand(1.0, p.aC, pb, p.epsC); }); });

    var ratioW;
    if (opts.wheatPath) ratioW = opts.wheatPath.slice();
    else ratioW = wheatShockShape(p.ramp, p.hold, p.halfLife).map(function (s) { return 1.0 + p.rise * s; });

    var P = pbar.map(function (a) { return a.slice(); });
    for (var t0 = 0; t0 < T; t0++) P[W][t0] = pbar[W][t0] * ratioW[t0];
    var M = zeros3(1.0), Ad = zeros3(p.aD), Ac = zeros3(p.aC);
    var D = qRef.map(function (a) { return a.slice(); });
    var C = cRef.map(function (a) { return a.slice(); });

    var feed = p.feed;
    for (var t = 0; t < T; t++) {
      var pr = pbar[R][t], pm = pbar[MZ][t];
      var factors = function (pr, pm) {
        var ratios = [P[W][t] / seen[W][t], pr / seen[R][t], pm / seen[MZ][t]];
        var now = [P[W][t], pr, pm];
        return [totalFactor(R, substitutionFactor(R, ratios, xi, rho, alpha), now, feed),
                totalFactor(MZ, substitutionFactor(MZ, ratios, xi, rho, alpha), now, feed)];
      };
      var converged = false;
      for (var it = 0; it < 200; it++) {
        var f = factors(pr, pm);
        var nr = solvePrice(qRef[R][t], pbar[R][t], clip01(p.aD * f[0]), epsD[R], pr, se);
        var nm = solvePrice(qRef[MZ][t], pbar[MZ][t], clip01(p.aD * f[1]), epsD[MZ], pm, se);
        var done = Math.abs(nr - pr) < 1e-14 && Math.abs(nm - pm) < 1e-14;
        pr = nr; pm = nm;
        if (done) { converged = true; break; }
      }
      if (!converged) {
        // Sharp feed threshold: bisect on the log maize price, re-clearing rice each time.
        var riceAt = function (pmTrial) {
          var r = pbar[R][t];
          for (var k = 0; k < 200; k++) {
            var nr2 = solvePrice(qRef[R][t], pbar[R][t], clip01(p.aD * factors(r, pmTrial)[0]), epsD[R], r, se);
            if (Math.abs(nr2 - r) < 1e-14) return nr2;
            r = nr2;
          }
          return r;
        };
        var gap = function (logPm) {
          var pmTrial = Math.exp(logPm), r = riceAt(pmTrial);
          var mm = factors(r, pmTrial)[1];
          var pStar = solvePrice(qRef[MZ][t], pbar[MZ][t], clip01(p.aD * mm), epsD[MZ], pmTrial, se);
          return Math.log(pStar) - logPm;
        };
        var lo = Math.log(pbar[MZ][t]) - 3.0, hi = Math.log(pbar[MZ][t]) + 3.0;
        for (var b = 0; b < 80; b++) {
          var mid = 0.5 * (lo + hi);
          if (gap(mid) > 0) lo = mid; else hi = mid;
        }
        pm = Math.exp(0.5 * (lo + hi));
        pr = riceAt(pm);
      }
      P[R][t] = pr; P[MZ][t] = pm;
      var rt = [P[W][t] / seen[W][t], P[R][t] / seen[R][t], P[MZ][t] / seen[MZ][t]];
      var nowT = [P[W][t], P[R][t], P[MZ][t]];
      [R, MZ].forEach(function (g) {
        M[g][t] = totalFactor(g, substitutionFactor(g, rt, xi, rho, alpha), nowT, feed);
        Ad[g][t] = clip01(p.aD * M[g][t]);
        var mPrev = t > 0 ? M[g][t - 1] : 1.0;
        Ac[g][t] = p.aC * mPrev;
        D[g][t] = shareDemand(1.0, Ad[g][t], P[g][t], epsD[g]);
        C[g][t] = shareDemand(1.0, Ac[g][t], P[g][t], p.epsC);
      });
    }
    var tArr = []; for (var k = 0; k < T; k++) tArr.push(k);
    return { t: tArr, pbar: pbar, P: P, M: M, A_d: Ad, A_c: Ac, D: D, C: C,
             q_ref: qRef, c_ref: cRef, ratio_w: ratioW, params: p };
  }

  // Implied cross-price elasticities eta_gh = xi rho_gh / alpha_g for all six directions.
  function impliedElasticities(params) {
    var p = withDefaults(params);
    var rho = rhoMatrix(p.rho);
    var out = [];
    for (var g = 0; g < 3; g++) for (var h = 0; h < 3; h++) if (g !== h) {
      out.push({ crop: CROPS[g], wrt: CROPS[h], rho: rho[g][h], alpha: p.alpha[CROPS[g]],
                 eta: eta(g, h, p.xi, rho, p.alpha) });
    }
    return out;
  }

  // Peak responses of rice and maize, as summarized in toy_results.json.
  function peaks(run) {
    var p = run.params, out = {};
    function maxOf(a) { return Math.max.apply(null, a); }
    [R, MZ].forEach(function (g) {
      out[CROPS[g]] = {
        peak_M: maxOf(run.M[g]),
        peak_purchase_share_change: maxOf(run.A_d[g]) / p.aD - 1,
        peak_price_change: maxOf(run.P[g].map(function (v, t) { return v / run.pbar[g][t]; })) - 1,
        peak_consumption_change: maxOf(run.C[g].map(function (v, t) { return v / run.c_ref[g][t]; })) - 1
      };
    });
    var sp = run.t.map(function (t) {
      var s = 0, s0 = 0;
      [R, MZ].forEach(function (g) { s += run.P[g][t] * run.D[g][t]; s0 += run.pbar[g][t] * run.q_ref[g][t]; });
      return s / s0;
    });
    out.peak_rice_plus_maize_spending_change = maxOf(sp) - 1;
    return out;
  }

  return {
    CROPS: CROPS, N_YEAR: N_YEAR, T: T, SHOCK_START: SHOCK_START, DEFAULTS: DEFAULTS, FEED_REGIONS: FEED_REGIONS,
    simulate: simulate, impliedElasticities: impliedElasticities, peaks: peaks,
    referencePrices: referencePrices, shareDemand: shareDemand, solvePrice: solvePrice
  };
});
