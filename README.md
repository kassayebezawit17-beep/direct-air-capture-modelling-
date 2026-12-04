Is Direct Air Capture Worth the Energy?

A computational investigation into the energy efficiency of adsorption-based Direct Air Capture, built as part of my TKS project on carbon capture.

The Problem

Picture a bathtub slowly filling with water. Cutting emissions is rather like turning down the tap; carbon capture is an attempt to bail some of the water out before the tub overflows. But bailing costs effort, and effort costs energy.

Direct Air Capture (DAC) extracts carbon dioxide directly from ambient air. The difficulty is arithmetic: air contains only about 420 parts per million of CO₂. To capture a tonne, an enormous quantity of air must be moved, and the CO₂ must then be coaxed out of the sorbent that caught it. A technology may succeed in the laboratory and still fail in the world, if the energy it consumes exceeds what it is worth.

The Question

How do operating conditions affect the energy required by an adsorption-based DAC system, and at what point does that energy cost outweigh the carbon removed?

How the System Works

A Temperature-Vacuum Swing Adsorption (TVSA) cycle has three stages.

Adsorption: Air passes through a bed of solid sorbent, which binds CO₂ at ambient temperature.

Regeneration: The bed is heated and placed under vacuum, releasing the CO₂ in a concentrated stream.

Reuse: The sorbent is cooled and the cycle begins again.

The energy bill arrives in three parts: the heat to warm the sorbent, the heat to break the bonds holding the CO₂, and the electricity to run the vacuum pump and fans. Optimisation is the art of making these costs smaller without making the capture smaller with them.

What This Repository Contains

sweep.py is a one-at-a-time sensitivity analysis of specific energy (kWh per tonne of CO₂) against desorption temperature, vacuum pressure, adsorption time, heat recovery, heat of adsorption and the carbon intensity of the energy source.

tvsa_dac.py is a simplified single-bed cycle model, using a Langmuir isotherm, a kinetic approach to equilibrium and an energy balance. It also contains a multi-objective search that finds the Pareto front between low energy and high productivity.

sensitivity.png is the output of the sweep.

I also studied pyDAC, an open-source framework for simulating DAC in one- and two-dimensional packed beds (Galanti, Roghair & van Sint Annaland, 2026), as the reference standard for a fuller model.

[Insert sensitivity.png here: Insert → Image → Upload from computer]

What the Model Suggests

These are trends, not measurements (see Section 6).

Vacuum pressure is the strongest lever in the baseline case. A deeper vacuum releases more CO₂ per cycle, though the pump demands its due.

Desorption temperature and adsorption time each have an optimum. Too little and capture suffers; too much and energy is wasted. The best design sits between the extremes.

The energy source decides whether the exercise is worthwhile. In the baseline, the system captures more CO₂ than it emits only if its energy emits less than roughly 0.37 kg CO₂ per kWh. Powered by renewables or waste heat, it is clearly net-negative. Powered by coal, it is an elaborate way of making the problem worse.

Limitations

A model is not an experiment. Its answers are only as good as its assumptions, and mine are considerable.

The sorbent parameters are placeholders, not measured data. Absolute energy figures are illustrative; the relationships between variables are the useful output.

I attempted to use public isotherm data (NIST/ARPA-E, amine-functionalised MWCNT; see References). It proved unsuitable: it covers 0.05 to 1 bar at a single temperature, whereas DAC operates near 0.0004 bar. Extrapolating across that gap is unreliable, and two reasonable curve fits disagreed by a factor of about 25.

The heat of adsorption is assumed rather than fitted.

Humidity is ignored. Water co-adsorbs on real sorbents and raises real energy demand considerably.

The bed is treated as a single lumped unit, without spatial variation or pressure drop.

Next Steps

First, replace the placeholders with isotherms measured at DAC-relevant pressures and at two or more temperatures, then validate against a published TVSA study.

Second, reproduce a baseline simulation in pyDAC and compare its behaviour with this simplified model.

Third, add water co-adsorption.

Fourth, separate thermal from electrical energy for a more faithful net-removal analysis.

Why It Matters

In engineering, it is not enough to show that something can be done. One must ask whether it is worth doing, and how it might be done better. Improving one variable usually costs something elsewhere, which is exactly why modelling is valuable: it lets us find the trade-offs before we pay for them.

References

Galanti, M., Roghair, I. & van Sint Annaland, M. (2026). pyDAC: Open-source two-dimensional modeling of s-TVSA for direct air capture: experimental assessment and validity of one-dimensional approximations. ChemRxiv. Code: https://github.com/process-intensification-lab/pyDAC

[AUTHORS] ([YEAR]). [TITLE OF ARTICLE]. [Journal]. https://www.sciencedirect.com/science/article/pii/S1383586626034453

NIST/ARPA-E Database of Novel and Emerging Adsorbent Materials. CO₂ isotherm on amine-MWCNT at 303 K, digitised by S. Jang from Figure 2 of DOI: 10.1007/s13762-016-0989-0 (record NIST-MATDB-2c135149f62909a46dd7ef2f7540d645).
