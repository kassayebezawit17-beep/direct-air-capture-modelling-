"""
Sensitivity sweep: how does TVSA specific energy respond to each variable?
Uses cycle() from tvsa_dac.py with PLACEHOLDER sorbent parameters (DAC-like, NOT real data).
Read the SHAPES of the curves (trends, optima), not the absolute numbers.
"""
import numpy as np
import matplotlib.pyplot as plt
from tvsa_dac import cycle, PARAMS

P0 = dict(PARAMS, q_max=2.0, b0=7e-11, dH=-75000.0)   # placeholder DAC-like sorbent

# Baseline operating point
BASE = dict(t_ads=3.0, T_des=373.15, p_des=0.05)      # h, K, bar

def run(P=P0, **kw):
    args = {**BASE, **kw}
    return cycle(args["t_ads"], args["T_des"], args["p_des"], P)

e, prod, wc = run()
print(f"Baseline: {e:.0f} kWh/t, {prod:.4f} kg CO2/kg/h, working capacity {wc:.2f} mol/kg")

fig, ax = plt.subplots(2, 3, figsize=(14, 8))

def sweep(a, name, values, xs, xlabel):
    E = np.array([run(**{name: v})[0] for v in values])
    a.plot(xs, E, "b-")
    a.set_xlabel(xlabel); a.set_ylabel("kWh / t CO2"); a.grid(alpha=0.3)
    ok = ~np.isnan(E)
    if ok.any():
        i = np.nanargmin(E); a.plot(xs[i], E[i], "ro")
        print(f"  best {xlabel}: {xs[i]:.3g}  ({E[i]:.0f} kWh/t)")

print("Best value of each variable (others at baseline):")
v = np.linspace(343, 413, 60);          sweep(ax[0,0], "T_des", v, v-273.15, "Desorption temp (C)")
v = np.logspace(-2, -0.5, 60);          sweep(ax[0,1], "p_des", v, v, "Vacuum pressure (bar)"); ax[0,1].set_xscale("log")
v = np.linspace(0.25, 8, 60);           sweep(ax[0,2], "t_ads", v, v, "Adsorption time (h)")

# Heat recovery
hr = np.linspace(0, 0.9, 40)
E = [cycle(BASE["t_ads"], BASE["T_des"], BASE["p_des"], dict(P0, heat_recovery=h))[0] for h in hr]
ax[1,0].plot(hr*100, E, "g-"); ax[1,0].set_xlabel("Heat recovery (%)"); ax[1,0].set_ylabel("kWh / t CO2"); ax[1,0].grid(alpha=0.3)

# Heat of adsorption (sorbent choice: stronger binding = more energy to release)
dH = np.linspace(-90000, -40000, 40)
E = [cycle(BASE["t_ads"], BASE["T_des"], BASE["p_des"], dict(P0, dH=d, b0=P0["b0"]*np.exp(-(P0["dH"]-d)/(8.314*298.15))))[0] for d in dH]
ax[1,1].plot(-dH/1000, E, "m-"); ax[1,1].set_xlabel("Heat of adsorption (kJ/mol)"); ax[1,1].set_ylabel("kWh / t CO2"); ax[1,1].grid(alpha=0.3)

# Net removal vs energy source carbon intensity (assume ALL energy comes from that source)
E0 = run()[0]
I = np.linspace(0, 1.0, 50)                       # kg CO2 per kWh
net = 100 * (1 - E0 * I / 1000)                   # % of captured CO2 that is genuinely removed
ax[1,2].plot(I, net, "k-"); ax[1,2].axhline(0, color="r", ls="--")
for lbl, x in [("renewable/waste heat", 0.03), ("grid avg", 0.4), ("coal", 0.9)]:
    ax[1,2].axvline(x, color="gray", ls=":"); ax[1,2].text(x, 5, lbl, rotation=90, fontsize=8)
ax[1,2].set_xlabel("Energy source (kg CO2 / kWh)"); ax[1,2].set_ylabel("Net CO2 removed (%)"); ax[1,2].grid(alpha=0.3)
print(f"Break-even carbon intensity at baseline: {1000/E0:.2f} kg CO2/kWh")

fig.suptitle("TVSA sensitivity (PLACEHOLDER parameters: trends only)")
plt.tight_layout(); plt.savefig("sensitivity.png", dpi=140)
print("Saved sensitivity.png")
