Computational Methodology

Objective

To investigate how operating conditions affect the energy requirements and performance of an adsorption-based Direct Air Capture system, and to identify the point at which the energy cost outweighs the carbon removed.

Approach

The investigation proceeds in two stages. The first, completed, is a sensitivity analysis on a simplified model of a Temperature-Vacuum Swing Adsorption (TVSA) cycle written in Python. The second, planned, is to reproduce a baseline simulation in pyDAC, a more rigorous open-source framework, and compare its behaviour with the simplified model.

The Model

The simplified model treats the sorbent bed as a single lumped unit and describes one complete cycle in four parts.

Equilibrium: a Langmuir isotherm gives the CO₂ held by the sorbent at a given temperature and pressure. The difference between the loading after adsorption and the loading after regeneration is the working capacity, the CO₂ released per cycle.

Kinetics: capture does not occur instantaneously, so adsorption is modelled as an exponential approach towards equilibrium over the adsorption time.

Energy: the energy balance sums the sensible heat to warm the sorbent, the heat of desorption to release the CO₂, the electrical work of the vacuum pump and the fan power.

Performance: dividing total energy by the CO₂ released gives the specific energy (kWh per tonne of CO₂). Dividing the CO₂ released by cycle time gives productivity (kg CO₂ per kg of sorbent per hour).

Variables

Independent variables: desorption temperature, vacuum pressure, adsorption time, heat recovery fraction, heat of adsorption (a stand-in for sorbent choice) and the carbon intensity of the energy source.

Dependent variables: specific energy (kWh/t CO₂), productivity, and net CO₂ removed after accounting for the emissions of the energy used.

Controlled conditions: in each sweep, one variable is changed across its range while all others are held at a fixed baseline (3 hours adsorption, 100 °C desorption, 0.05 bar vacuum). This isolates the effect of each variable.

Comparison and Analysis

For each variable, the resulting curve is examined to find the value that minimises specific energy, and to see whether an optimum exists or the relationship is monotonic. The net removal analysis then asks the central question directly: assuming all energy comes from a given source, how much of the captured CO₂ is genuinely removed? The break-even carbon intensity marks where the system stops being worthwhile.

A multi-objective search over adsorption time, desorption temperature and vacuum pressure is also included. It identifies the Pareto front, the set of designs in which energy cannot be reduced without sacrificing productivity.

Planned Validation (pyDAC)

The pyDAC framework (Galanti, Roghair & van Sint Annaland, 2026) models adsorption cycles in one- and two-dimensional packed beds, accounting for mass, energy and momentum balances. The plan is to run its first tutorial, reproduce a baseline simulation, vary one operating parameter, and compare the resulting trends in capture performance and energy consumption with those from the simplified model. Agreement would increase confidence in the simplified model, and disagreement would show where its assumptions fail.

Limitations

The model is computational, and its outputs depend on its equations, assumptions and input parameters. Specifically:

The sorbent parameters are placeholders. A search for suitable isotherm data (NIST/ARPA-E, amine-MWCNT) found it unsuitable, as it covers 0.05 to 1 bar at a single temperature, whereas DAC operates near 0.0004 bar. The absolute energy values should therefore be read as illustrative, and the trends and relationships as the substantive output.

The heat of adsorption is assumed rather than fitted. Humidity is not modelled, and the bed has no spatial variation or pressure drop.

These results should not be interpreted as experimental validation. They are a means of understanding how the system behaves and where further investigation is most worthwhile.
