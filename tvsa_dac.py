"""
TVSA Direct Air Capture: simplified model + multi-objective optimisation.
Objectives: minimise specific energy (kWh/t CO2), maximise productivity (kg CO2/kg sorbent/h).

!! All sorbent parameters are PLACEHOLDERS. Replace with values from your chosen paper
!! (put them in PARAMS) and validate against its reported results before trusting any output.
"""
import numpy as np
import matplotlib.pyplot as plt

R = 8.314          # J/(mol K)
M_CO2 = 0.044      # kg/mol

# --- Isotherm data: NIST/ARPA-E MATDB, amine-MWCNT, CO2, 303 K (DOI 10.1007/s13762-016-0989-0, Fig. 2) ---
# Digitised by Soojin Jang. Pressure in bar, loading in mmol/g (= mol/kg).
ISO_P = np.array([0.05376, 0.198648, 0.393186, 0.594706, 0.798171, 0.999679])
ISO_Q = np.array([0.35825, 0.46501, 0.541, 0.61836, 0.69749, 0.78998])
ISO_T = 303.0
DH_ASSUMED = -75000.0   # J/mol  ASSUMPTION (typical amine range -60 to -80 kJ/mol). Data has ONE temperature,
                        # so this cannot be fitted. Get a 2nd isotherm at another T to fit it properly.

def fit_langmuir_at_T():
    from scipy.optimize import curve_fit
    f = lambda p, qm, b: qm * b * p / (1 + b * p)
    (qm, b), _ = curve_fit(f, ISO_P, ISO_Q, p0=[1, 5])
    return qm, b

_QM, _B303 = fit_langmuir_at_T()
_B0 = _B303 / np.exp(-DH_ASSUMED / (R * ISO_T))   # convert b at 303 K into temperature-independent b0

PARAMS = dict(
    q_max=_QM,         # mol/kg, fitted (~0.76)
    b0=_B0,            # 1/bar, from fit at 303 K + assumed dH
    dH=DH_ASSUMED,     # J/mol, ASSUMED
    cp=1500.0,         # J/(kg K), sorbent heat capacity
    tau_ads=1.0,       # h, adsorption time constant (kinetics)
    T_ads=298.15,      # K, adsorption temperature
    p_ads=0.00042,     # bar, CO2 partial pressure in air (420 ppm)
    t_des=0.5,         # h, desorption + cooling time
    heat_recovery=0.0, # fraction of sensible heat recovered (0-1)
    pump_eff=0.6,      # vacuum pump efficiency
    fan_kwh_per_h=0.5, # fan electricity per kg sorbent per hour of adsorption (placeholder)
)

def langmuir(p, T, q_max, b0, dH):
    b = b0 * np.exp(-dH / (R * T))
    return q_max * b * p / (1 + b * p)

def cycle(t_ads, T_des, p_des, P=PARAMS):
    """Return (specific energy kWh/t CO2, productivity kg CO2/kg sorbent/h, working capacity mol/kg)."""
    iso = dict(q_max=P["q_max"], b0=P["b0"], dH=P["dH"])
    q_eq = langmuir(P["p_ads"], P["T_ads"], **iso)
    q_ads = q_eq * (1 - np.exp(-t_ads / P["tau_ads"]))     # kinetics: partial approach to equilibrium
    q_des = langmuir(p_des, T_des, **iso)
    wc = q_ads - q_des                                      # mol/kg per cycle
    wc_safe = np.where(wc > 1e-6, wc, np.nan)               # infeasible if no net capture

    heat = (P["cp"] * (T_des - P["T_ads"]) * (1 - P["heat_recovery"])
            - P["dH"] * wc_safe) / 3.6e6                    # kWh thermal per kg sorbent
    pump = (wc_safe * R * T_des * np.log(1.0 / p_des) / P["pump_eff"]) / 3.6e6  # kWh electric
    fan = P["fan_kwh_per_h"] * t_ads / 1000.0               # kWh (placeholder scaling)
    co2_t = wc_safe * M_CO2 / 1000.0                        # tonnes CO2 per kg sorbent per cycle
    energy = (heat + pump + fan) / co2_t                    # kWh per tonne
    prod = wc_safe * M_CO2 / (t_ads + P["t_des"])           # kg CO2 / kg sorbent / h
    return energy, prod, wc

def pareto_mask(energy, prod):
    """True for points not beaten on both objectives (low energy, high productivity)."""
    order = np.argsort(energy)
    best, mask = -np.inf, np.zeros(len(energy), bool)
    for i in order:
        if prod[i] > best:
            mask[i], best = True, prod[i]
    return mask

if __name__ == "__main__":
    rng = np.random.default_rng(0)
    N = 50000
    t_ads = rng.uniform(0.25, 6.0, N)         # h
    T_des = rng.uniform(343, 413, N)          # K (70-140 C)
    p_des = 10 ** rng.uniform(-2, -0.5, N)    # bar (0.01-0.3)

    E, Pr, WC = cycle(t_ads, T_des, p_des)
    ok = ~np.isnan(E)
    t_ads, T_des, p_des, E, Pr = t_ads[ok], T_des[ok], p_des[ok], E[ok], Pr[ok]
    m = pareto_mask(E, Pr)

    print(f"{m.sum()} Pareto-optimal designs out of {ok.sum()} feasible")
    print("Lowest-energy design:")
    i = np.argmin(np.where(m, E, np.inf))
    print(f"  t_ads={t_ads[i]:.2f} h, T_des={T_des[i]-273.15:.0f} C, p_des={p_des[i]:.3f} bar "
          f"-> {E[i]:.0f} kWh/t, {Pr[i]:.4f} kg/kg/h")

    plt.scatter(E, Pr, s=2, alpha=0.2, label="all designs")
    idx = np.argsort(E[m])
    plt.plot(E[m][idx], Pr[m][idx], "r-o", ms=3, label="Pareto front")
    plt.xlabel("Specific energy (kWh/t CO2)")
    plt.ylabel("Productivity (kg CO2 / kg sorbent / h)")
    plt.title("TVSA trade-off (PLACEHOLDER parameters)")
    plt.legend()
    plt.savefig("pareto.png", dpi=150)
    print("Saved pareto.png")
