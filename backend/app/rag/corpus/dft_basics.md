---
title: "Density Functional Theory Basics"
source: "matsci-copilot-curated"
url: "https://docs.materialsproject.org/methodology/materials-methodology/calculation-details"
doc_type: "concept_note"
section: "computational_methods"
---
# Density Functional Theory (DFT) Basics

Density Functional Theory is the dominant computational method for predicting the properties of materials from first principles (i.e., from the laws of quantum mechanics, without empirical fitting to experimental data for the specific system being studied). Almost all the data in large materials databases like the Materials Project — formation energies, band structures, elastic constants, and more — comes from DFT calculations.

The core idea of DFT, developed from the Hohenberg-Kohn theorems and made practical by the Kohn-Sham equations, is that the ground-state energy of a many-electron system can be expressed as a functional of the electron density alone, rather than requiring the much more expensive full many-body wavefunction. This reduces an exponentially hard problem to a set of single-particle equations that can be solved self-consistently on a computer.

The accuracy of a DFT calculation depends heavily on the choice of **exchange-correlation functional**, which approximates the quantum mechanical exchange and correlation effects between electrons (the exact form is unknown and must be approximated):
- **LDA (Local Density Approximation)** — simplest, often underestimates bond lengths and overestimates binding energies.
- **GGA (Generalized Gradient Approximation, e.g., PBE)** — the most common workhorse functional, better than LDA for most properties, but still has known systematic errors (e.g., underestimating band gaps, struggling with strongly correlated d/f-electron systems).
- **GGA+U** — adds a Hubbard U correction for transition-metal and rare-earth compounds with localized d/f electrons (common in metal oxides).
- **Hybrid functionals (e.g., HSE06)** — mix in a fraction of exact exchange, giving much more accurate band gaps at significantly higher computational cost.
- **Many-body methods (e.g., GW)** — even more accurate for excited-state properties, but computationally expensive enough that they are typically only used for small numbers of carefully selected materials.

DFT calculations also require choices about **pseudopotentials** (which approximate the effect of core electrons to reduce computational cost), **basis sets** (plane waves are common in solid-state codes like VASP), and **convergence parameters** (k-point sampling density, energy cutoffs) that must be tested for each system to ensure numerically converged results.

For materials screening at scale, large databases use standardized calculation workflows with fixed settings (functional, pseudopotentials, convergence criteria) applied uniformly across thousands of compounds, which allows formation energies and other properties to be meaningfully compared across the database — even though the absolute accuracy compared to experiment varies by property and chemical system. Understanding which functional and settings were used for a given data point is essential when interpreting or combining it with experimental data or assessing reliability.
