"""
Model for "The first bottle", introduced under "Water and grains" in the modeling guide.

A 1.6 cm sediment column receives toluene and oxygen for 3 days, no toluene for 130 days, then
toluene again. The setup and constants follow the experiment analysed by Eckert (2015),
https://publikationen.uni-tuebingen.de/xmlui/handle/10900/59851, chapter 7. This is a simplified
recalculation, not a new fit: detached cells are not followed and nothing is adjusted to the data.

Attached cells are written as a fraction of the most the sediment can hold, and reported for the
third of the column nearest the inlet, where the experiment also counted them.

    python feed_pause_model.py run      # solve with PorousMediaLab, write the CSV files
    python feed_pause_model.py check    # finer grid, changed inputs, independent SciPy solution

Needs PorousMediaLab 4.34.0 (https://github.com/biogeochemistry/PorousMediaLab).
"""

import csv
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
FEED, PAUSE, AFTER = 3.0, 130.0, 5.0     # days

P = dict(
    L=1.6, n=0.3,           # cm; porosity (p. 105)
    v=180.0,                # cm/d, seepage velocity of experiment 2 (Table 7.2)
    alpha=0.04,             # cm, dispersivity of about one grain (our choice)
    tol_in=6.45,            # mg/L, 70 umol/L toluene (Table 7.2)
    ox_in=8.0,              # mg/L, assumed constant inlet (compare Fig. 7.8, p. 120)
    mu=4.5, K=0.1, Kox=0.3, # 1/d, mg/L, mg/L (Table 7.3, experiment 2)
    fox=1.4,                # mg oxygen per mg toluene (same)
    Y=8.8e8,                # cells/mg: 4.4e8, doubled for the starvation experiment (p. 119)
    Xmax=2.0e8,             # attached cells per ml of sediment (Table 7.3, experiment 2)
    katt=50.0,              # 1/d, attachment (same)
    X_in=2.5e5,             # cells/ml, assumed inflow (compare washout near 2e5, p. 119)
    X0=8e6,                 # cells/ml of sediment on day 0 (read from Figure 7.8)
    decay=0.0, sleep=0.0, wake=0.0,      # 1/d
    threshold=1e-3,         # mg/L toluene below which cells switch off (p. 119)
    cells=80,
)
CASES = {
    "fixed": dict(mu=0.0, X0=2.0e8, X_in=0.0, q_mu=4.5),   # a rate that never changes
    "decay 0.5": dict(decay=0.5),        # fitted to another experiment's outlet (Table 5.3, model 2)
    "decay 0.04": dict(decay=0.04),      # assumes equal starting counts at both fringes (pp. 86-87)
    "decay 0.01": dict(decay=0.01),      # slower loss, for comparison
    "dormant": dict(sleep=2.0, wake=2.0),                  # fitted to this experiment (p. 119)
}


def constants(p):
    """Fastest toluene use in mg per litre of porewater per day, and scaled cells in the inflow."""
    q = p.get("q_mu", p["mu"]) / p["Y"] * p["Xmax"] * 1000 / p["n"]
    return q, p["X_in"] * p["n"] / p["Xmax"]


def times():
    """Output times: fine after each change of feed, coarse during the pause."""
    fine = np.r_[np.arange(1, 73) / 288, np.arange(13, 25) / 48, np.arange(13, 121) / 24]
    return [fine[fine <= FEED], np.r_[0.25, 0.5, np.arange(1, PAUSE + 1)], fine[fine <= AFTER]]


def inlet_third(cells):
    return float(cells[: len(cells) // 3].mean())


def solve(changes):
    from porousmedialab import Column, NoFlux, TotalFlux

    p = {**P, **changes}
    q, cells_in = constants(p)
    inflow = p["n"] * p["v"]
    D = p["alpha"] * p["v"]
    dx = p["L"] / p["cells"]
    c = Column(length=p["L"], dx=dx, tend=FEED + PAUSE + AFTER, dt=0.01, w=p["v"], porosity=p["n"],
               streaming=True, ode_method="batched_stiff", coupling="monolithic",
               rtol=1e-5, atol=1e-8)
    c.add_species("T", D=D, atol=1e-5, init_conc=0.0, top=TotalFlux(inflow * p["tol_in"]), bottom=NoFlux())
    c.add_species("O", D=D, atol=1e-5, init_conc=p["ox_in"], top=TotalFlux(inflow * p["ox_in"]), bottom=NoFlux())
    c.add_species("M", D=D, init_conc=0.0, top=TotalFlux(inflow * cells_in), bottom=NoFlux())
    c.add_species("A", init_conc=p["X0"] / p["Xmax"], mobile=False, phase="aqueous")
    c.add_species("Z", init_conc=0.0, mobile=False, phase="aqueous")
    c.constants.update(q=q, K=p["K"], Kox=p["Kox"], fox=p["fox"], mu=p["mu"], ka=p["katt"],
                       b=p["decay"], off=p["sleep"], on=p["wake"], Th=p["threshold"])
    use = "A*T/(K+T)*O/(Kox+O)"
    c.add_reaction("use", "T + (fox) O ->", "q*" + use)
    c.add_reaction("grow", "-> A", f"mu*{use}*(1-A-Z)")
    c.add_reaction("attach", "M -> A", "ka*M*(1-A-Z)")
    c.add_reaction("decay", "A ->", "b*A")
    c.add_reaction("sleep", "A -> Z", "off*A*Th/(Th+T)")
    c.add_reaction("wake", "Z -> A", "on*Z*T/(Th+T)")
    rows, now, clipped = [], 0.0, 0.0
    for block, feed in zip(times(), (1, 0, 1)):
        c.set_boundary("T", top=TotalFlux(inflow * p["tol_in"] * feed))
        start = now
        for t in block:
            r = c.step(start + t - now)
            now = start + t
            clipped += sum(abs(v) for v in r.clamp_amounts.values())
            a, z = np.asarray(c.profiles["A"]), np.asarray(c.profiles["Z"])
            rows.append((now, float(c.profiles["T"][-1]) / p["tol_in"], inlet_third(a), inlet_third(a + z)))
    return np.array(rows), summary(np.array(rows)) | {
        "clipped": clipped, "mass_balance_closes_1e-8": bool(c.mass_balance().closes(1e-8))}


def summary(rows):
    """Recovery means 95 % of the toluene removal reached just before the pause."""
    t, out, _, cells = rows.T
    before = np.argmin(abs(t - FEED))
    end = np.argmin(abs(t - FEED - PAUSE))
    goal = 1 - 0.95 * (1 - out[before])
    after = np.arange(end + 1, len(t))
    late = after[out[after] > goal]
    if len(late) == 0:
        recovery = 0.0
    elif late[-1] == len(t) - 1:
        recovery = None
    else:
        i = late[-1]
        recovery = float(np.interp(-goal, -out[i:i + 2], t[i:i + 2]) - t[end])
    return {"outlet_before_pause_percent": float(100 * out[before]),
            "inlet_cells_kept_percent": float(100 * cells[end] / cells[before]),
            "highest_outlet_after_percent": float(100 * out[after].max()),
            "recovery_hours": None if recovery is None else 24 * recovery}


def independent(changes):
    """The same column by finite volumes and SciPy's Radau solver, without PorousMediaLab."""
    from scipy.integrate import solve_ivp
    from scipy.sparse import diags, bmat, identity, csr_matrix

    p = {**P, **changes}
    q, cells_in = constants(p)
    N, dx, v, D = p["cells"], p["L"] / p["cells"], p["v"], p["alpha"] * p["v"]
    up = np.full(N, v / 2 / dx + D / dx**2)          # central advection, as in the main model
    down = np.full(N, -v / 2 / dx + D / dx**2)
    main = np.full(N, -2 * D / dx**2)
    main[0], main[-1] = -v / 2 / dx - D / dx**2, -v / 2 / dx - D / dx**2
    move = diags([up[1:], main, down[:-1]], [-1, 0, 1], format="csr")
    pattern = bmat([[abs(move) > 0 if i == j and i < 3 else identity(N) for j in range(5)] for i in range(5)])

    def rhs(_, y, feed):
        T, O, M, A, Z = y.reshape(5, N)
        use = A * T / (p["K"] + T) * O / (p["Kox"] + O)
        room = 1 - A - Z
        stick = p["katt"] * M * room
        off = p["sleep"] * A * p["threshold"] / (p["threshold"] + T)
        on = p["wake"] * Z * T / (p["threshold"] + T)
        dT, dO, dM = move @ T - q * use, move @ O - p["fox"] * q * use, move @ M - stick
        dT[0] += v / dx * p["tol_in"] * feed
        dO[0] += v / dx * p["ox_in"]
        dM[0] += v / dx * cells_in
        return np.r_[dT, dO, dM, p["mu"] * use * room + stick - p["decay"] * A - off + on, off - on]

    y = np.r_[np.zeros(N), np.full(N, p["ox_in"]), np.zeros(N), np.full(N, p["X0"] / p["Xmax"]), np.zeros(N)]
    rows, start = [], 0.0
    for block, feed in zip(times(), (1, 0, 1)):
        s = solve_ivp(rhs, (0, block[-1]), y, "Radau", t_eval=block, args=(feed,), rtol=1e-6, atol=1e-10,
                      jac_sparsity=csr_matrix(pattern).astype(float), first_step=1e-6)
        for t, u in zip(s.t, s.y.T):
            T, _, _, A, Z = u.reshape(5, N)
            rows.append((start + t, T[-1] / p["tol_in"], inlet_third(A), inlet_third(A + Z)))
        y, start = s.y[:, -1], start + block[-1]
    return np.array(rows), summary(np.array(rows))


def show(value):
    return "" if value is None else f"{value:.4g}" if isinstance(value, float) else str(value)


def run():
    with ProcessPoolExecutor(5) as pool:
        results = dict(zip(CASES, pool.map(solve, CASES.values())))
    with open(HERE / "outlet-and-cells.csv", "w", newline="") as f:
        out = csv.writer(f, lineterminator="\n")
        out.writerow(["case", "day", "outlet_toluene_over_feed", "active_inlet_cells_over_maximum",
                      "all_inlet_cells_over_maximum"])
        for name, (rows, _) in results.items():
            out.writerows([name, *(f"{v:.6g}" for v in row)] for row in rows)
    with open(HERE / "summary.csv", "w", newline="") as f:
        out = csv.writer(f, lineterminator="\n")
        out.writerow(["quantity", *results])
        for quantity in next(iter(results.values()))[1]:
            out.writerow([quantity, *(show(r[1][quantity]) for r in results.values())])
    print((HERE / "summary.csv").read_text())


def check():
    dormant, fast = CASES["dormant"], CASES["decay 0.5"]
    variants = {
        "dormant, twice the grid": {**dormant, "cells": 160},
        "decay 0.5, twice the grid": {**fast, "cells": 160},
        "dormant, active cells also lose 0.2 per day": {**dormant, "decay": 0.2},
        "dormant, capacity 4.5e8": {**dormant, "Xmax": 4.5e8},
        "decay 0.5, capacity 4.5e8": {**fast, "Xmax": 4.5e8},
        "decay 0.04, capacity 4.5e8": {**CASES["decay 0.04"], "Xmax": 4.5e8},
        "decay 0.5, ten times fewer arriving cells": {**fast, "X_in": 2.5e4},
        "decay 0.04, no arriving cells": {**CASES["decay 0.04"], "X_in": 0.0},
        "decay 0.01, no arriving cells": {**CASES["decay 0.01"], "X_in": 0.0},
        "dormant, no arriving cells": {**dormant, "X_in": 0.0},
    }
    with ProcessPoolExecutor(5) as pool:
        a = pool.map(solve, variants.values())
        b = pool.map(independent, CASES.values())
        for name, r in zip(variants, a):
            print(name, {k: show(v) for k, v in r[1].items()}, flush=True)
        for name, r in zip(CASES, b):
            print("SciPy,", name, {k: show(v) for k, v in r[1].items()}, flush=True)


if __name__ == "__main__":
    {"run": run, "check": check}[sys.argv[1]]()
