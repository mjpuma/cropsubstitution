"""
Toy model of a proposed cross-crop substitution factor for grain demand.

One region, three grains (wheat, rice, maize), 24 steps per year as in the
Agrimate market model (Kuhla, Kubiczek and Otto, 2025, Ecological Economics,
doi:10.1016/j.ecolecon.2025.108546). This is a teaching tool, not Agrimate: there are no suppliers,
no trade network and no storage. Each crop has one purchaser and one
consumer, using the same share-based demand formulas as Agrimate, and the
rice and maize prices clear against a fixed supply each step. The wheat
price is imposed from outside so that the shock is easy to read.

With SUPPLY_ELASTICITY = 0 the purchased quantity cannot change, so the
whole demand shift appears as a price rise. That is the upper end of the
price response; set SUPPLY_ELASTICITY > 0 to let quantity absorb part of it.

Mechanism (see https://mjpuma.github.io/cropsubstitution/mechanism/):

    M^g(t) = prod_{h != g} ( P^h(t) / Pbar^h(t) ) ** (xi * rho_gh * eps_d^g)

    purchase share     A_d^g(t) = A_d*^g * M^g(t)        (this step)
    consumption share  A_c^g(t) = A_c*^g * M^g(t - 1)    (previous step)

with eps_d^g = 1 / alpha^g. Pbar is the price index of an undisturbed run.

Optional feed channel (off by default; see design choice 7 at
https://mjpuma.github.io/cropsubstitution/design-choices/): the smooth factor
then applies only to each crop's food share, and wheat and maize feed use
switches between the two grains once their price ratio passes a threshold.
FEED_REGIONS holds feed shares for four regions from USDA PSD.

Run:  python substitution_toy.py [--outdir DIR]
Needs numpy and matplotlib. Writes PNG figures to DIR/figures and the numbers
to DIR/toy_results.json (DIR defaults to this script's folder), and prints the
back-of-the-envelope tables.
"""

import argparse
import json
import os

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import matplotlib.ticker  # noqa: E402
import numpy as np  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))

CROPS = ["wheat", "rice", "maize"]
W, R, M_ = 0, 1, 2

# Pairwise substitutability rho_gh, symmetric and fixed in advance (not estimated).
RHO = np.array([
    [0.00, 0.30, 0.40],
    [0.30, 0.00, 0.20],
    [0.40, 0.20, 0.00],
])

# Realistic per-crop alpha (inverse demand elasticity); eps_d = 1 / alpha.
ALPHA = {"wheat": 3.0, "rice": 2.2, "maize": 1.5}

XI_BAND = [0.0, 0.3, 0.6]

# Illustrative baseline budget shares (Agrimate calibrates these per region).
A_D_STAR = 0.15
A_C_STAR = 0.15
EPS_C = 0.1             # Agrimate default price elasticity of consumption
SUPPLY_ELASTICITY = 0.0  # 0 = fixed short-run supply; >0 = stocks released as price rises

N_YEAR = 24
T = 3 * N_YEAR
SHOCK_START = N_YEAR      # wheat shock begins at the start of year 2
RAMP, HOLD, HALF_LIFE = 6, 6, 6

COLORS = {"wheat": "#b8860b", "rice": "#2e7d32", "maize": "#c62828"}

# Optional feed channel (off by default, so every result above is unchanged).
# Feed buyers mix wheat and maize by least-cost rations: they switch only once
# the price of one relative to the other passes a threshold, and then switch a
# lot. The channel acts on each crop's feed share; the smooth term acts on the
# rest. Rice is treated as a food grain (USDA PSD records no rice feed use).
#   phi    feed share of each crop's use
#   v_wm   wheat use divided by maize use in the region
#   tau    relative price premium at which switching starts (0.15 = 15%)
#   width  further premium over which switching completes
#   smax   largest share of the dearer grain's feed use that can move
FEED_OFF = {"phi": {"wheat": 0.0, "rice": 0.0, "maize": 0.0}, "v_wm": 1.0,
            "tau": 0.15, "width": 0.25, "smax": 0.5}
FEED_PAIRS = {(2, 0), (0, 2)}  # (gaining crop, losing crop): maize and wheat only

# Feed shares and wheat-to-maize use ratios from USDA PSD, 2025 market year.
FEED_REGIONS = {
    "India": {"phi": {"wheat": 0.06, "rice": 0.0, "maize": 0.58}, "v_wm": 2.25},
    "China": {"phi": {"wheat": 0.22, "rice": 0.0, "maize": 0.74}, "v_wm": 0.47},
    "European Union": {"phi": {"wheat": 0.44, "rice": 0.0, "maize": 0.73}, "v_wm": 1.55},
    "United States": {"phi": {"wheat": 0.10, "rice": 0.0, "maize": 0.48}, "v_wm": 0.09},
}


# ---------------------------------------------------------------------------
# Building blocks
# ---------------------------------------------------------------------------

def eta(g, h, xi, alpha):
    """Exponent xi * rho_gh * eps_d^g: crop g's response to crop h's price."""
    return xi * RHO[g, h] / alpha[CROPS[g]]


def substitution_factor(g, ratios, xi, alpha):
    """M^g = prod_{h != g} ratio_h ** eta_gh, with ratio_h = P^h / Pbar^h."""
    m = 1.0
    for h in range(3):
        if h != g:
            m *= ratios[h] ** eta(g, h, xi, alpha)
    return m


def feed_switch(q, feed):
    """Share of the dearer grain's feed use that moves to the other grain.

    q is the dearer grain's price relative to the other's, with the normal
    ratio set to 1. Zero until q passes 1 + tau, then a smooth step (zero
    slope at both ends) that reaches smax once q passes (1 + tau)(1 + width).
    """
    if feed["smax"] <= 0 or q <= 1.0 + feed["tau"]:
        return 0.0
    z = min((np.log(q) - np.log(1.0 + feed["tau"])) / np.log(1.0 + feed["width"]), 1.0)
    return feed["smax"] * z * z * (3.0 - 2.0 * z)


def total_factor(g, m_food, prices, feed):
    """Blend of the two channels for crop g.

    The smooth factor m_food applies to the food share (1 - phi_g). The feed
    share gains the feed use that switches in from the other feed grain
    (scaled by their use ratio) and loses what switches out. With every phi
    zero this returns m_food exactly.
    """
    phi = feed["phi"]
    pg = phi[CROPS[g]]
    m = (1.0 - pg) * m_food + pg
    for h in range(3):
        if (g, h) in FEED_PAIRS:
            vol = feed["v_wm"] if h == W else 1.0 / feed["v_wm"]  # use of h / use of g
            m += phi[CROPS[h]] * vol * feed_switch(prices[h] / prices[g], feed)
            m -= pg * feed_switch(prices[g] / prices[h], feed)
    return m


def share_demand(budget, share, price, eps):
    """Agrimate's share-based demand (other-goods price normalised to 1):
    D = B A P^-eps / [1 + A (P^(1-eps) - 1)]."""
    return budget * share * price ** (-eps) / (1.0 + share * (price ** (1.0 - eps) - 1.0))


def solve_price(q_ref, p_ref, share, eps, p_start):
    """Price at which purchases equal supply q_ref * (P / p_ref) ** SUPPLY_ELASTICITY.

    Newton steps on log price. If the starting price already clears the market
    exactly, the step is exactly zero and the price is returned unchanged.
    """
    p = p_start
    for _ in range(100):
        d = share_demand(1.0, share, p, eps)
        q = q_ref * (p / p_ref) ** SUPPLY_ELASTICITY
        f = np.log(d) - np.log(q)
        x = p ** (1.0 - eps)
        dlnd = -eps - share * (1.0 - eps) * x / (1.0 + share * (x - 1.0))
        step = -f / (dlnd - SUPPLY_ELASTICITY)
        p = p * np.exp(step)
        if abs(step) < 1e-14:
            break
    return p


def reference_prices():
    """Seasonal price indices of the undisturbed run, Pbar^g(t), around 1."""
    t = np.arange(T)
    amp = {"wheat": 0.06, "rice": 0.04, "maize": 0.05}
    phase = {"wheat": 0, "rice": 6, "maize": 3}
    return np.array([1.0 + amp[c] * np.sin(2 * np.pi * (t - phase[c]) / N_YEAR) for c in CROPS])


def wheat_shock_shape():
    """0 before the shock, ramps to 1, holds, then decays with a half-life."""
    t = np.arange(T)
    s = np.zeros(T)
    up = (t >= SHOCK_START) & (t < SHOCK_START + RAMP)
    s[up] = (t[up] - SHOCK_START + 1) / RAMP
    s[(t >= SHOCK_START + RAMP) & (t < SHOCK_START + RAMP + HOLD)] = 1.0
    late = t >= SHOCK_START + RAMP + HOLD
    s[late] = 0.5 ** ((t[late] - (SHOCK_START + RAMP + HOLD) + 1) / HALF_LIFE)
    return s


# ---------------------------------------------------------------------------
# Simulation
# ---------------------------------------------------------------------------

def simulate(xi, alpha=ALPHA, wheat_rise=0.5, wheat_path=None, pbar_seen=None, feed=None):
    """Run the toy region.

    wheat_rise : peak proportional wheat price rise above its reference.
    wheat_path : optional explicit wheat price-to-reference ratio per step.
    pbar_seen  : optional reference paths used inside M (default: the true
                 undisturbed run). Used to show what a spike in the recorded
                 reference does.
    feed       : optional feed-channel settings (default FEED_OFF: no feed channel).
    """
    feed = FEED_OFF if feed is None else feed
    pbar = reference_prices()
    seen = pbar if pbar_seen is None else pbar_seen
    eps_d = np.array([1.0 / alpha[c] for c in CROPS])

    # Supply equals undisturbed purchases at the reference price, so the
    # reference run clears at Pbar exactly.
    q_ref = np.array([[share_demand(1.0, A_D_STAR, pbar[g, t], eps_d[g]) for t in range(T)]
                      for g in range(3)])
    c_ref = np.array([[share_demand(1.0, A_C_STAR, pbar[g, t], EPS_C) for t in range(T)]
                      for g in range(3)])

    ratio_w = 1.0 + wheat_rise * wheat_shock_shape() if wheat_path is None else wheat_path

    P = pbar.copy()
    P[W] = pbar[W] * ratio_w
    M = np.ones((3, T))
    A_d = np.full((3, T), A_D_STAR)
    A_c = np.full((3, T), A_C_STAR)
    D = q_ref.copy()
    C = c_ref.copy()

    for t in range(T):
        p_r, p_m = pbar[R, t], pbar[M_, t]
        # Rice and maize respond to each other as well as to wheat, so solve
        # the two markets jointly by fixed-point iteration.
        def factors(p_r, p_m):
            ratios = np.array([P[W, t] / seen[W, t], p_r / seen[R, t], p_m / seen[M_, t]])
            now = (P[W, t], p_r, p_m)
            return (total_factor(R, substitution_factor(R, ratios, xi, alpha), now, feed),
                    total_factor(M_, substitution_factor(M_, ratios, xi, alpha), now, feed))

        def clear_rice(p_r, p_m):
            return solve_price(q_ref[R, t], pbar[R, t], np.clip(A_D_STAR * factors(p_r, p_m)[0], 0, 1), eps_d[R], p_r)

        converged = False
        for _ in range(200):
            m_r, m_m = factors(p_r, p_m)
            new_r = solve_price(q_ref[R, t], pbar[R, t], np.clip(A_D_STAR * m_r, 0, 1), eps_d[R], p_r)
            new_m = solve_price(q_ref[M_, t], pbar[M_, t], np.clip(A_D_STAR * m_m, 0, 1), eps_d[M_], p_m)
            done = abs(new_r - p_r) < 1e-14 and abs(new_m - p_m) < 1e-14
            p_r, p_m = new_r, new_m
            if done:
                converged = True
                break
        if not converged:
            # A sharp feed threshold can make the simple iteration flip between
            # "switching off" and "fully on". Maize excess demand falls as the
            # maize price rises, so bisect on the log maize price, re-clearing
            # rice at each trial price.
            def rice_at(p_m):
                p_r = pbar[R, t]
                for _ in range(200):
                    new_r = clear_rice(p_r, p_m)
                    if abs(new_r - p_r) < 1e-14:
                        return new_r
                    p_r = new_r
                return p_r

            def gap(log_pm):
                p_m = np.exp(log_pm)
                p_r = rice_at(p_m)
                m_m = factors(p_r, p_m)[1]
                p_star = solve_price(q_ref[M_, t], pbar[M_, t], np.clip(A_D_STAR * m_m, 0, 1), eps_d[M_], p_m)
                return np.log(p_star) - log_pm

            lo, hi = np.log(pbar[M_, t]) - 3.0, np.log(pbar[M_, t]) + 3.0
            for _ in range(80):
                mid = 0.5 * (lo + hi)
                if gap(mid) > 0:
                    lo = mid
                else:
                    hi = mid
            p_m = np.exp(0.5 * (lo + hi))
            p_r = rice_at(p_m)
        P[R, t], P[M_, t] = p_r, p_m
        ratios = np.array([P[W, t] / seen[W, t], P[R, t] / seen[R, t], P[M_, t] / seen[M_, t]])
        now = (P[W, t], P[R, t], P[M_, t])
        for g in (R, M_):
            M[g, t] = total_factor(g, substitution_factor(g, ratios, xi, alpha), now, feed)
            A_d[g, t] = np.clip(A_D_STAR * M[g, t], 0, 1)
            m_prev = M[g, t - 1] if t > 0 else 1.0
            A_c[g, t] = A_C_STAR * m_prev
            D[g, t] = share_demand(1.0, A_d[g, t], P[g, t], eps_d[g])
            C[g, t] = share_demand(1.0, A_c[g, t], P[g, t], EPS_C)

    return dict(t=np.arange(T), pbar=pbar, P=P, M=M, A_d=A_d, A_c=A_c, D=D, C=C,
                q_ref=q_ref, c_ref=c_ref, ratio_w=ratio_w)


# ---------------------------------------------------------------------------
# Back-of-the-envelope calculations
# ---------------------------------------------------------------------------

def bote(alpha=ALPHA):
    """Implied cross-price elasticities and responses to 50% / 100% wheat rises."""
    out = {"elasticities": [], "wheat_rise": []}
    for g in range(3):
        for h in range(3):
            if g == h:
                continue
            out["elasticities"].append({
                "crop": CROPS[g], "wrt": CROPS[h], "rho": RHO[g, h],
                "alpha": alpha[CROPS[g]],
                **{f"xi={xi}": eta(g, h, xi, alpha) for xi in XI_BAND}})
    for rise in (0.5, 1.0):
        for g in (R, M_):
            eps = 1.0 / alpha[CROPS[g]]
            for xi in XI_BAND:
                e = eta(g, W, xi, alpha)
                m = (1.0 + rise) ** e
                # Price response under fixed supply, wheat channel only:
                # solve D(P; A* M) = D(1; A*).
                p = solve_price(share_demand(1.0, A_D_STAR, 1.0, eps), 1.0,
                                A_D_STAR * m, eps, 1.0)
                c = share_demand(1.0, A_C_STAR * m, p, EPS_C) / share_demand(1.0, A_C_STAR, 1.0, EPS_C)
                out["wheat_rise"].append({
                    "rise": rise, "crop": CROPS[g], "xi": xi, "eta": e,
                    "M": m, "demand_change_at_fixed_price": m - 1.0,
                    "price_change_fixed_supply": p - 1.0,
                    "consumption_change_after_price": c - 1.0})
    return out


# ---------------------------------------------------------------------------
# Figures
# ---------------------------------------------------------------------------

def _shade(ax):
    """Shade the ramp-and-hold period of the wheat shock (x axis in years)."""
    ax.axvspan(SHOCK_START / N_YEAR, (SHOCK_START + RAMP + HOLD) / N_YEAR, color="0.92", zorder=0)


def fig_reference_and_shock(base, ref, path):
    t = base["t"] / N_YEAR
    fig, ax = plt.subplots(2, 2, figsize=(10, 7), sharex=True)
    a = ax[0, 0]
    a.plot(t, ref["P"][W], color=COLORS["wheat"], ls="--", label="wheat, undisturbed run ($\\bar P$)")
    a.plot(t, base["P"][W], color=COLORS["wheat"], label="wheat, shocked run ($P$)")
    a.set_ylabel("price index")
    a.set_title("(a) Imposed wheat price shock")
    a.legend(fontsize=8)

    a = ax[0, 1]
    for g in (R, M_):
        a.plot(t, base["M"][g], color=COLORS[CROPS[g]], label=f"$M$ for {CROPS[g]}")
        a.plot(t, ref["M"][g], color=COLORS[CROPS[g]], ls=":", lw=1)
    a.axhline(1, color="k", lw=0.6)
    a.set_title("(b) Substitution factor ($\\xi$ = 0.3)")
    a.legend(fontsize=8)

    a = ax[1, 0]
    for g in (R, M_):
        a.plot(t, 100 * (base["A_d"][g] / A_D_STAR - 1), color=COLORS[CROPS[g]],
               label=f"{CROPS[g]}: purchase share $A_d$")
        a.plot(t, 100 * (base["A_c"][g] / A_C_STAR - 1), color=COLORS[CROPS[g]], ls="--",
               label=f"{CROPS[g]}: consumption share $A_c$")
    a.set_ylabel("change from baseline share (%)")
    a.set_xlabel("year")
    a.set_title("(c) Shares scaled by $M$")
    a.legend(fontsize=7)

    a = ax[1, 1]
    for g in (R, M_):
        a.plot(t, 100 * (base["P"][g] / base["pbar"][g] - 1), color=COLORS[CROPS[g]],
               label=f"{CROPS[g]} price")
        a.plot(t, 100 * (base["C"][g] / base["c_ref"][g] - 1), color=COLORS[CROPS[g]], ls="--",
               label=f"{CROPS[g]} consumption")
    a.axhline(0, color="k", lw=0.6)
    a.set_ylabel("change from undisturbed run (%)")
    a.set_xlabel("year")
    a.set_title("(d) Price and consumption response")
    a.legend(fontsize=7)
    for a in ax.flat:
        _shade(a)
    fig.suptitle("A 50% wheat price rise spills over to rice and maize "
                 "($\\xi$ = 0.3; $\\alpha$: rice 2.2, maize 1.5)")
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)


def fig_xi_sweep(runs, path):
    fig, ax = plt.subplots(1, 3, figsize=(12, 3.8), sharex=True)
    styles = {0.0: ":", 0.3: "--", 0.6: "-"}
    for xi, run in runs.items():
        t = run["t"] / N_YEAR
        for g in (R, M_):
            c = COLORS[CROPS[g]]
            ax[0].plot(t, run["M"][g], color=c, ls=styles[xi])
            ax[1].plot(t, 100 * (run["P"][g] / run["pbar"][g] - 1), color=c, ls=styles[xi])
            ax[2].plot(t, 100 * (run["C"][g] / run["c_ref"][g] - 1), color=c, ls=styles[xi])
    ax[0].set_title("(a) Substitution factor $M$")
    ax[1].set_title("(b) Price vs undisturbed (%)")
    ax[2].set_title("(c) Consumption vs undisturbed (%)")
    for a in ax:
        a.set_xlabel("year")
        _shade(a)
    from matplotlib.lines import Line2D
    handles = [Line2D([], [], color=COLORS["rice"], label="rice"),
               Line2D([], [], color=COLORS["maize"], label="maize")]
    handles += [Line2D([], [], color="k", ls=styles[x], label=f"$\\xi$ = {x}") for x in runs]
    ax[0].legend(handles=handles, fontsize=8)
    fig.suptitle("Sweep over the substitution scale $\\xi$ (50% wheat price rise). "
                 "At $\\xi$ = 0 the factor is exactly 1.")
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)


def fig_alpha_sweep(path, xi=0.6, rise=0.5):
    alphas = np.linspace(1.0, 6.0, 101)
    fig, ax = plt.subplots(1, 2, figsize=(10, 3.8))
    for g in (R, M_):
        m_minus_1, dp = [], []
        for a in alphas:
            e = xi * RHO[g, W] / a
            m = (1 + rise) ** e
            eps = 1.0 / a
            p = solve_price(share_demand(1.0, A_D_STAR, 1.0, eps), 1.0, A_D_STAR * m, eps, 1.0)
            m_minus_1.append(100 * (m - 1))
            dp.append(100 * (p - 1))
        c = COLORS[CROPS[g]]
        ax[0].plot(alphas, m_minus_1, color=c, label=f"{CROPS[g]} ($\\rho$ = {RHO[g, W]:.1f})")
        ax[1].plot(alphas, dp, color=c, label=CROPS[g])
        a0 = ALPHA[CROPS[g]]
        i = np.argmin(abs(alphas - a0))
        ax[0].plot(a0, m_minus_1[i], "o", color=c)
        ax[1].plot(a0, dp[i], "o", color=c)
        ax[0].annotate(f"$\\alpha$={a0}", (a0, m_minus_1[i]), textcoords="offset points",
                       xytext=(5, 5), fontsize=8, color=c)
    ax[0].set_title("(a) Demand shift at unchanged own price, $M-1$ (%)")
    ax[1].set_title("(b) Own price change, fixed supply (%)")
    for a in ax:
        a.set_xlabel("$\\alpha$ of the responding crop ($\\varepsilon_d = 1/\\alpha$)")
        a.axvline(3.0, color="0.6", lw=0.6, ls=":")
        a.legend(fontsize=8)
    fig.suptitle(f"Sweep over $\\alpha$: response to a {int(rise * 100)}% wheat rise at $\\xi$ = {xi}")
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)


def fig_lag(path, xi=0.6):
    t0 = 30
    step = np.ones(T)
    step[t0:] = 1.5
    run = simulate(xi, wheat_path=step)
    sl = slice(t0 - 3, t0 + 5)
    steps = run["t"][sl]
    fig, ax = plt.subplots(1, 3, figsize=(13, 3.6))
    ax[0].plot(steps, run["ratio_w"][sl], "o-", color=COLORS["wheat"])
    ax[0].set_title("(a) Wheat price / reference")
    for k, g in enumerate((R, M_)):
        c = COLORS[CROPS[g]]
        a = ax[k + 1]
        a.plot(steps, 100 * (run["A_d"][g][sl] / A_D_STAR - 1), "o-", color=c,
               label="purchase share $A_d$ (uses $M(t)$)")
        a.plot(steps, 100 * (run["A_c"][g][sl] / A_C_STAR - 1), "s--", color=c, mfc="white",
               label="consumption share $A_c$ (uses $M(t-1)$)")
        a.set_title(f"({'bc'[k]}) {CROPS[g]}: share change (%)")
        a.legend(fontsize=7, loc="center right")
    for a in ax:
        a.axvline(t0, color="0.5", lw=0.6, ls=":")
        a.set_xticks(steps)
        a.set_xticklabels([f"$t_0${k - t0:+d}" if k != t0 else "$t_0$" for k in steps], fontsize=8)
        a.set_xlabel("step")
    fig.suptitle(f"One-step lag in the consumption share ($\\xi$ = {xi}, 50% step in wheat price)")
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)
    return run, t0


def fig_reference_spike(path, xi=0.3, ratio=0.21):
    t_spike = 34
    pbar = reference_prices()
    seen = pbar.copy()
    seen[W, t_spike] = pbar[W, t_spike] / ratio
    no_shock = np.ones(T)
    runs = {}
    for label, alpha in [("alpha 3 (both)", {"wheat": 3.0, "rice": 3.0, "maize": 3.0}),
                         ("realistic alphas", ALPHA)]:
        runs[label] = simulate(xi, alpha=alpha, wheat_path=no_shock, pbar_seen=seen)
    sl = slice(t_spike - 4, t_spike + 5)
    steps = np.arange(T)[sl]
    fig, ax = plt.subplots(1, 3, figsize=(12, 3.8))
    ax[0].plot(steps, seen[W][sl], color="0.4", ls="--", label="recorded reference $\\bar P$")
    ax[0].plot(steps, pbar[W][sl], color=COLORS["wheat"], lw=2.5, label="actual wheat index $P$")
    ax[0].set_title(f"(a) Reference spike: $P/\\bar P$ = {ratio}")
    ax[0].legend(fontsize=8)
    for label, ls in [("alpha 3 (both)", "-"), ("realistic alphas", "--")]:
        run = runs[label]
        for g in (R, M_):
            c = COLORS[CROPS[g]]
            ax[1].plot(steps, run["M"][g][sl], color=c, ls=ls, marker=".",
                       label=f"{CROPS[g]}, {label.replace('alpha', '$\\alpha$')}")
            ax[2].plot(steps, 100 * (run["P"][g][sl] / pbar[g][sl] - 1), color=c, ls=ls, marker=".")
    ax[1].axhline(1, color="k", lw=0.6)
    ax[1].set_title("(b) Substitution factor $M$")
    ax[1].legend(fontsize=7)
    ax[2].axhline(0, color="k", lw=0.6)
    ax[2].set_title("(c) Price vs undisturbed (%)")
    for a in ax:
        a.axvline(t_spike, color="0.5", lw=0.6, ls=":")
        a.set_xlabel("step")
    fig.suptitle(f"A one-step spike in the recorded reference gives a spurious negative signal ($\\xi$ = {xi})")
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)
    return runs, t_spike


def fig_response_curve(path):
    r = np.logspace(np.log10(0.15), np.log10(2.5), 300)
    fig, ax = plt.subplots(figsize=(6.5, 4.2))
    for g in (R, M_):
        for xi, ls in [(0.3, "--"), (0.6, "-")]:
            e = eta(g, W, xi, ALPHA)
            ax.plot(r, r ** e, color=COLORS[CROPS[g]], ls=ls,
                    label=f"{CROPS[g]}, $\\xi$ = {xi} ($\\eta$ = {e:.3f})")
    for x, txt in [(0.21, "reference spike\n0.21"), (1.5, "+50%"), (2.0, "+100%")]:
        ax.axvline(x, color="0.6", lw=0.6, ls=":")
        ax.text(x, 0.82, txt, fontsize=8, ha="center", va="bottom", color="0.3")
    ax.axhline(1, color="k", lw=0.6)
    ax.set_xscale("log")
    ticks = [0.2, 0.3, 0.5, 0.7, 1.0, 1.5, 2.0]
    ax.set_xticks(ticks)
    ax.set_xticklabels([f"{x:g}" for x in ticks])
    ax.xaxis.set_minor_formatter(matplotlib.ticker.NullFormatter())
    ax.set_xlabel("wheat price relative to reference, $P^w/\\bar P^w$")
    ax.set_ylabel("$M$ (wheat channel only)")
    ax.set_title("Substitution factor against the wheat price ratio")
    ax.legend(fontsize=8)
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)


def fig_feed(path, xi=0.3):
    """Peak maize price response against the size of the wheat shock, with and
    without the feed channel, for four regions' feed shares (USDA PSD)."""
    rises = np.linspace(0.0, 1.5, 31)
    styles = {"food channel only": ("0.45", "--")}
    colors = ["#1f6fd0", "#d9601a", "#008f73", "#a2399f"]  # regions, not crops
    curves = {"food channel only": [st_peak(simulate(xi, wheat_rise=r), M_) for r in rises]}
    for (name, reg), c in zip(FEED_REGIONS.items(), colors):
        feed = {**FEED_OFF, **reg}
        curves[name] = [st_peak(simulate(xi, wheat_rise=r, feed=feed), M_) for r in rises]
        styles[name] = (c, "-")
    fig, ax = plt.subplots(figsize=(7.5, 4.4))
    for name, ys in curves.items():
        c, ls = styles[name]
        ax.plot(100 * rises, 100 * np.array(ys), color=c, ls=ls, lw=2, label=name)
    # End labels, spaced so that close lines do not overprint.
    ends = sorted((100 * ys[-1], name) for name, ys in curves.items())
    placed = []
    for y, name in ends:
        y_lab = max(y, placed[-1] + 2.6) if placed else y
        placed.append(y_lab)
        ax.annotate(name if name != "food channel only" else "food only", (150, y), xytext=(153, y_lab),
                    textcoords="data", va="center", fontsize=8, color="0.2")
    lo = 100 * FEED_OFF["tau"]
    ax.axvspan(lo, 100 * ((1 + FEED_OFF["tau"]) * (1 + FEED_OFF["width"]) - 1), color="0.93", zorder=0)
    ax.text(lo + 1, ax.get_ylim()[1] * 0.95, "feed switching band\n(if maize price unchanged)", fontsize=8, va="top", color="0.35")
    ax.set_xlim(0, 188)
    ax.set_xlabel("peak wheat price rise (%)")
    ax.set_ylabel("peak maize price change (%)")
    ax.set_title(f"Maize response with a threshold feed channel ($\\xi$ = {xi}, fixed supply)")
    ax.legend(fontsize=8, title="feed shares from", title_fontsize=8)
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)
    return {name: {f"{int(round(100 * r))}%": float(y) for r, y in zip(rises, ys) if int(round(100 * r)) in (10, 20, 30, 50, 100, 150)}
            for name, ys in curves.items()}


def st_peak(run, g):
    """Largest proportional price rise of crop g against the undisturbed run."""
    return float((run["P"][g] / run["pbar"][g]).max() - 1)


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[1])
    parser.add_argument("--outdir", default=HERE,
                        help="folder for figures/ and toy_results.json (default: script folder)")
    outdir = parser.parse_args().outdir
    FIG_DIR = os.path.join(outdir, "figures")
    os.makedirs(FIG_DIR, exist_ok=True)
    results = {}

    # 1. Undisturbed reference: no wheat shock, any xi gives M = 1.
    ref = simulate(0.3, wheat_rise=0.0)
    results["reference_max_abs_M_minus_1_xi0.3"] = float(np.max(abs(ref["M"][1:] - 1)))

    # 2. Wheat shock with the xi band.
    runs = {xi: simulate(xi, wheat_rise=0.5) for xi in XI_BAND}
    z = runs[0.0]
    results["xi0_max_abs_M_minus_1"] = float(np.max(abs(z["M"] - 1)))
    results["xi0_max_abs_price_dev"] = float(np.max(abs(z["P"][1:] / z["pbar"][1:] - 1)))
    results["xi_band_peaks"] = {}
    for xi, run in runs.items():
        results["xi_band_peaks"][str(xi)] = {
            CROPS[g]: {
                "peak_M": float(run["M"][g].max()),
                "peak_purchase_share_change": float(run["A_d"][g].max() / A_D_STAR - 1),
                "peak_price_change": float((run["P"][g] / run["pbar"][g]).max() - 1),
                "peak_consumption_change": float((run["C"][g] / run["c_ref"][g]).max() - 1),
            } for g in (R, M_)}
        spend = sum(run["P"][g] * run["D"][g] for g in (R, M_))
        spend_ref = sum(run["pbar"][g] * run["q_ref"][g] for g in (R, M_))
        results["xi_band_peaks"][str(xi)]["peak_rice_plus_maize_spending_change"] = float(
            (spend / spend_ref).max() - 1)

    fig_reference_and_shock(runs[0.3], ref, os.path.join(FIG_DIR, "fig1_wheat_shock_xi03.png"))
    fig_xi_sweep(runs, os.path.join(FIG_DIR, "fig2_xi_sweep.png"))
    fig_alpha_sweep(os.path.join(FIG_DIR, "fig3_alpha_sweep.png"))
    lag_run, t0 = fig_lag(os.path.join(FIG_DIR, "fig4_consumption_lag.png"))
    results["lag"] = {CROPS[g]: {
        "A_d_change_at_t0": float(lag_run["A_d"][g][t0] / A_D_STAR - 1),
        "A_c_change_at_t0": float(lag_run["A_c"][g][t0] / A_C_STAR - 1),
        "A_c_change_at_t0_plus_1": float(lag_run["A_c"][g][t0 + 1] / A_C_STAR - 1)}
        for g in (R, M_)}
    spike_runs, ts = fig_reference_spike(os.path.join(FIG_DIR, "fig5_reference_spike.png"))
    results["reference_spike"] = {label: {CROPS[g]: {
        "M_at_spike": float(run["M"][g][ts]),
        "price_change_at_spike": float(run["P"][g][ts] / run["pbar"][g][ts] - 1)}
        for g in (R, M_)} for label, run in spike_runs.items()}
    fig_response_curve(os.path.join(FIG_DIR, "fig6_response_curve.png"))

    results["feed_channel"] = fig_feed(os.path.join(FIG_DIR, "fig8_feed_threshold.png"))
    results["bote"] = bote()
    with open(os.path.join(outdir, "toy_results.json"), "w") as f:
        json.dump(results, f, indent=1)

    # ---- printed summary ----
    print("Identity check, xi = 0: max |M - 1| =", results["xi0_max_abs_M_minus_1"],
          "; max |P/Pbar - 1| =", results["xi0_max_abs_price_dev"])
    print("Undisturbed run, xi = 0.3: max |M - 1| =", results["reference_max_abs_M_minus_1_xi0.3"])
    print("\nImplied cross-price elasticities eta = xi * rho * eps_d (realistic alphas)")
    print(f"{'crop':6s} {'wrt':6s} {'rho':>4s} {'alpha':>5s} " + " ".join(f"{'xi=' + str(x):>7s}" for x in XI_BAND))
    for e in results["bote"]["elasticities"]:
        print(f"{e['crop']:6s} {e['wrt']:6s} {e['rho']:4.2f} {e['alpha']:5.1f} "
              + " ".join(f"{e[f'xi={x}']:7.3f}" for x in XI_BAND))
    print("\nResponse to a wheat price rise (wheat channel only, fixed supply)")
    print(f"{'rise':>5s} {'crop':6s} {'xi':>4s} {'M':>7s} {'dD@P':>7s} {'dP':>7s} {'dC':>7s}")
    for e in results["bote"]["wheat_rise"]:
        print(f"{e['rise']:5.0%} {e['crop']:6s} {e['xi']:4.1f} {e['M']:7.4f} "
              f"{e['demand_change_at_fixed_price']:7.2%} {e['price_change_fixed_supply']:7.2%} "
              f"{e['consumption_change_after_price']:7.2%}")
    print("\nReference spike (P/Pbar = 0.21 for wheat at one step, xi = 0.3):")
    for label, d in results["reference_spike"].items():
        print(f"  {label}: " + ", ".join(f"{c} M = {v['M_at_spike']:.4f}" for c, v in d.items()))
    print("\nOne-step lag (50% wheat step at t0, xi = 0.6):")
    for c, v in results["lag"].items():
        print(f"  {c}: A_d at t0 {v['A_d_change_at_t0']:+.2%}, A_c at t0 {v['A_c_change_at_t0']:+.2%}, "
              f"A_c at t0+1 {v['A_c_change_at_t0_plus_1']:+.2%}")
    print("\nFeed channel (xi = 0.3): largest maize price rise by size of wheat shock")
    fc = results["feed_channel"]
    cols = list(next(iter(fc.values())).keys())
    print(f"{'':20s} " + " ".join(f"{c:>6s}" for c in cols))
    for name, row in fc.items():
        print(f"{name:20s} " + " ".join(f"{row[c]:6.1%}" for c in cols))
    print("\nFigures written to", FIG_DIR)


if __name__ == "__main__":
    main()
