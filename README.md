# direct-air-capture-modelling-
Computational investigation of adsorption-based Direct Air Capture systems using the pyDAC framework.
A computational investigation into the performance and energy efficiency of adsorption-based Direct Air Capture (DAC) systems.

1. Project Overview

Direct Air Capture (DAC) is an emerging carbon removal technology that extracts carbon dioxide directly from ambient air.

However, atmospheric CO₂ exists at a relatively low concentration, making its separation energy-intensive. The challenge is therefore not simply to capture carbon dioxide, but to develop systems capable of doing so efficiently and at scale.

This project investigates the engineering principles behind adsorption-based DAC systems using the open-source pyDAC simulation framework.

2. Research Question

How do operating conditions influence the performance and energy requirements of adsorption-based Direct Air Capture systems?

3. Technical Background

The project focuses on packed-bed adsorption systems.

These systems operate through three fundamental processes:

Adsorption: Atmospheric air passes through a packed bed containing a sorbent that captures CO₂.

Regeneration: The sorbent is regenerated using heat, vacuum, or other process conditions to release captured CO₂.

Reuse: The regenerated sorbent can be used in subsequent capture cycles.

The system involves coupled mass, energy and momentum balances.

4. Computational Framework

pyDAC — Python Direct Air Capture Simulator

Repository: https://github.com/process-intensification-lab/pyDAC

pyDAC provides computational modelling of adsorption cycles in one-dimensional and two-dimensional packed beds.

It includes tools for:

Simulating adsorption and regeneration cycles.

Examining process performance indicators.

Investigating operating conditions.

Exploring multi-objective optimisation using NSGA-II.

5. Proposed Methodology

Examine the pyDAC framework and its first tutorial.

Reproduce a baseline adsorption simulation.

Identify an operating parameter to investigate.

Compare the baseline with a modified operating condition.

Interpret the implications for capture performance and energy efficiency.

6. Engineering Significance

Carbon capture technologies must balance several competing objectives. Improving capture performance does not necessarily reduce energy consumption or improve productivity.

Computational modelling offers a means of investigating these trade-offs before physical implementation.

7. Project Status

Current stage: Framework exploration and computational investigation planning.

Simulation outputs, parameter comparisons and conclusions will be added following successful execution and analysis.

8. References

Galanti, M., Roghair, I. & van Sint Annaland, M. (2026). pyDAC: Open-Source two-dimensional modeling of s-TVSA for direct air capture: experimental assessment and validity of one-dimensional approximations. ChemRxiv.

pyDAC GitHub repository: https://github.com/process-intensification-lab/pyDAC
