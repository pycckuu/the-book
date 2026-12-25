"""
Model behind the coupled sulfate-methane figure (Chapter 8, "The porewater profile, explained").

Organic matter, sulfate and methane in the upper 4 m of an imagined marine sediment.
Parameters are illustrative, not fitted to a site. Oxygen, sulfide and gas bubbles are left out.
The run with doubled supply reaches about 40 mM methane. Keeping that dissolved at 4 C takes
roughly 250 m of water (Henry's law with seawater solubility near 1.8 mM/atm, our estimate).
Depth is positive downward; solutes are per porewater volume, organic matter per solid volume.

    python ch8_coupled_model.py run      # solve with PorousMediaLab, write data/*.csv
    python ch8_coupled_model.py check    # finer grid, deeper column, independent SciPy solution

Needs PorousMediaLab 4.34.0 (https://github.com/biogeochemistry/PorousMediaLab).
Drawing the figure needs only the saved CSV files: see fig_ch8_coupled_profiles.py.
"""

import csv
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np

DATA = Path(__file__).resolve().parent / "data"

YEAR = 3.156e7                     # s
PHI = 0.8                          # porosity
TORTUOSITY2 = 1 - np.log(PHI**2)   # divides free-solution diffusivities (Boudreau 1997)
P = dict(
    L=400.0,                # cm, column length
    w=0.1,                  # cm/yr, burial of solids and porewater
    F=100.0,                # umol C/cm2/yr, i.e. 1 mol C/m2/yr of degradable organic carbon
    k=1e-3,                 # 1/yr, first-order degradation
    # Measured in seawater at 4 C: 0.56e-5 and 0.87e-5 cm2/s (Iversen and Jorgensen 1993)
    D_SO4=0.56e-5 * YEAR / TORTUOSITY2,  # cm2/yr
    D_CH4=0.87e-5 * YEAR / TORTUOSITY2,  # cm2/yr
    SO4_top=28.0,           # mM, seawater
    K_SO4=1.6,              # mM, sulfate limitation (Wang and Van Cappellen 1996, Table 3)
    k_AOM=10.0,             # 1/mM/yr = 1e4 1/M/yr (same table)
    dx_top=0.1, dx_max=4.0, # cm, stretched grid; methane bends within 1 cm of the surface
    t_end=6000.0,           # yr, long enough for a steady profile
)
CASES = {
    "half supply": dict(F=50.0),
    "reference": {},
    "double supply": dict(F=200.0),
    "reference, no methane oxidation": dict(k_AOM=0.0),
    "reference, twice the decay rate": dict(k=2e-3),
}


def crossing(x, so4, ch4):
    """Depth where the two concentrations are equal, or None if sulfate stays higher."""
    i = int(np.argmax(ch4 > so4))
    return float(np.interp(0, (ch4 - so4)[i - 1:i + 1], x[i - 1:i + 1])) if i else None


def solve(changes):
    from porousmedialab import Column, Fixed, NoFlux, TotalFlux, stretched_grid
    from porousmedialab.kinetics import inhibition, monod

    p = {**P, **changes}
    x = stretched_grid(p["L"], p["dx_top"], p["dx_max"], 1.05, uniform_depth=5.0)
    c = Column.from_grid(
        x, tend=p["t_end"], dt=100.0, w=p["w"], porosity=PHI, streaming=True,
        ode_method="batched_stiff", coupling="monolithic", rtol=1e-5, atol=1e-8,
        units=dict(length="cm", time="yr", concentration="mmol/L"))
    om_top = p["F"] / ((1 - PHI) * p["w"])
    c.add_species("OM", D=1e-3, init_conc=om_top * np.exp(-p["k"] * x / p["w"]),
                  phase="solid", top=TotalFlux(p["F"]), advection="upwind")
    c.add_species("SO4", D=p["D_SO4"], w=p["w"], init_conc=p["SO4_top"] * np.exp(-x / 50),
                  top=Fixed(p["SO4_top"]), bottom=NoFlux())
    c.add_species("CH4", D=p["D_CH4"], w=p["w"], init_conc=0.0, top=Fixed(0.0), bottom=NoFlux())
    c.constants.update(k=p["k"], K=p["K_SO4"], ka=p["k_AOM"])
    c.add_reaction("SR", "OM + 1/2 SO4 ->", "k*OM*" + monod("SO4", "K"), per="solid")
    c.add_reaction("MG", "OM -> 1/2 CH4", "k*OM*" + inhibition("SO4", "K"), per="solid")
    c.add_reaction("AOM", "CH4 + SO4 ->", "ka*CH4*SO4", per="aqueous")
    clipped = 0.0           # mass the solver adds when it lifts a negative value to zero
    for _ in range(int(p["t_end"] / 100)):
        previous = np.asarray(c.profiles["SO4"]).copy()
        r = c.step(100.0)
        clipped += sum(abs(v) for v in r.clamp_amounts.values())
    so4, ch4 = np.asarray(c.profiles["SO4"]), np.asarray(c.profiles["CH4"])
    per_yr = 10 / r.dt      # umol/cm2 over the last step -> mmol/m2/yr
    made = r.rate_amounts["MG"] * per_yr / 2
    escape = r.top_flux["CH4"] * per_yr
    return x, so4, ch4, {
        "supply_mol_C_m2_yr": p["F"] / 100,
        "crossing_cm": crossing(x, so4, ch4),
        "fastest_oxidation_cm": float(x[np.argmax(so4 * ch4)]) if p["k_AOM"] else None,
        "sulfate_uptake_mmol_m2_yr": -r.top_flux["SO4"] * per_yr,
        "carbon_to_sulfate_reducers_mmol_m2_yr": r.rate_amounts["SR"] * per_yr,
        "carbon_to_methanogens_mmol_m2_yr": r.rate_amounts["MG"] * per_yr,
        "methane_made_mmol_m2_yr": made,
        "methane_oxidized_mmol_m2_yr": r.rate_amounts["AOM"] * per_yr,
        "methane_escaping_mmol_m2_yr": escape,
        "escaping_percent": 100 * escape / made,
        "max_methane_mM": float(ch4.max()),
        "min_sulfate_mM": float(so4.min()),
        "added_by_clipping_all_steps_mmol_m2": 10 * clipped,
        "last_step_change_mM": float(np.max(np.abs(so4 - previous))),
        "mass_balance_closes_1e-8": bool(c.mass_balance().closes(1e-8)),
    }


def independent(changes):
    """The same steady problem as a boundary-value problem in SciPy, without PorousMediaLab."""
    from scipy.integrate import solve_bvp

    p = {**P, **changes}
    w, k = p["w"], p["k"]
    om_top = p["F"] / ((1 - PHI) * w)

    def rhs(x, y, strength):
        s, ds, m, dm = y
        r = (1 - PHI) / PHI * k * om_top * np.exp(-k * x / w)
        limit = p["K_SO4"] / (p["K_SO4"] + s)
        aom = strength * p["k_AOM"] * s * m
        return np.vstack([ds, (w * ds + 0.5 * r * (1 - limit) + aom) / p["D_SO4"],
                          dm, (w * dm - 0.5 * r * limit + aom) / p["D_CH4"]])

    x = np.unique(np.r_[np.linspace(0, 60, 1200), np.linspace(60, p["L"], 400)])
    z = 25.0
    y = np.vstack([p["SO4_top"] * np.exp(-x / z), -p["SO4_top"] / z * np.exp(-x / z),
                   35 * (1 - np.exp(-x / z)), 35 / z * np.exp(-x / z)])
    for strength in np.geomspace(1e-3, 1, 13):   # turn methane oxidation on gradually
        sol = solve_bvp(lambda x, y: rhs(x, y, strength),
                        lambda a, b: np.array([a[0] - p["SO4_top"], b[1], a[2], b[3]]),
                        x, y, tol=1e-5, max_nodes=60000)
        x, y = sol.x, sol.y
    q = sol.sol(np.linspace(0, p["L"], 40001))
    return {"converged": sol.status == 0,
            "crossing_cm": crossing(np.linspace(0, p["L"], 40001), q[0], q[2]),
            "methane_escaping_mmol_m2_yr": 10 * PHI * p["D_CH4"] * q[3, 0],
            "max_methane_mM": float(q[2].max())}


def show(value):
    return "" if value is None else f"{value:.4g}" if isinstance(value, float) else str(value)


def run():
    DATA.mkdir(exist_ok=True)
    with ProcessPoolExecutor(4) as pool:
        results = dict(zip(CASES, pool.map(solve, CASES.values())))
    with open(DATA / "ch8_coupled_profiles.csv", "w", newline="") as f:
        out = csv.writer(f, lineterminator="\n")
        out.writerow(["case", "depth_cm", "sulfate_mM", "methane_mM"])
        for name, (x, so4, ch4, _) in results.items():
            out.writerows([name, f"{a:.4g}", f"{b:.6g}", f"{c:.6g}"] for a, b, c in zip(x, so4, ch4))
    with open(DATA / "ch8_coupled_summary.csv", "w", newline="") as f:
        out = csv.writer(f, lineterminator="\n")
        out.writerow(["quantity", *results])
        for q in next(iter(results.values()))[3]:
            out.writerow([q, *(show(r[3][q]) for r in results.values())])
    print((DATA / "ch8_coupled_summary.csv").read_text())


def check():
    keys = ("crossing_cm", "methane_escaping_mmol_m2_yr", "max_methane_mM")
    numerical = {"reference, half the grid spacing": dict(dx_top=0.05, dx_max=2.0),
                 "reference, 6 m column": dict(L=600.0),
                 "double supply, 6 m column": dict(F=200.0, L=600.0),
                 "reference, twice the time": dict(t_end=12000.0)}
    with ProcessPoolExecutor(4) as pool:
        a = pool.map(solve, numerical.values())
        b = pool.map(independent, [CASES["reference"], CASES["double supply"]])
        for name, r in zip(numerical, a):
            print(name, {q: show(r[3][q]) for q in keys}, flush=True)
        for name, r in zip(("reference", "double supply"), b):
            print("SciPy,", name, {q: show(v) for q, v in r.items()}, flush=True)


if __name__ == "__main__":
    {"run": run, "check": check}[sys.argv[1]]()
