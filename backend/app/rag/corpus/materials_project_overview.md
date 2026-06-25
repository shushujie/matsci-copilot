---
title: "Materials Project Overview"
source: "matsci-copilot-curated"
url: "https://next.materialsproject.org/about"
doc_type: "tool_reference"
section: "data_sources"
---
# Materials Project Overview

The Materials Project (MP) is a large, open-access database of computed materials properties, built primarily from high-throughput DFT calculations. Launched in 2011 as part of the U.S. Department of Energy's Materials Genome Initiative, it now contains data on well over 150,000 inorganic compounds (the exact count grows over time as new calculations are added), making it one of the most widely used resources in computational materials discovery.

For each material in the database, the Materials Project typically provides:
- **Structural data**: crystal structure (lattice, atomic positions), space group, crystal system.
- **Thermodynamic data**: formation energy per atom, energy above hull, and phase diagram context.
- **Electronic structure**: band gap, band structure, density of states (where calculated).
- **Mechanical properties**: elastic tensors, bulk/shear modulus (for a subset of materials with elasticity calculations).
- **Other properties**: piezoelectric tensors, dielectric constants, surface energies, and more, depending on which calculations have been run for a given material.

Data is accessed programmatically through the `mp-api` Python client (the modern replacement for the older `pymatgen.ext.matproj` interface), which requires a free API key obtained by creating an account on the Materials Project website. Queries can filter by chemical elements/system, property ranges (e.g., band gap between 1 and 3 eV), crystal system, stability (energy above hull), and more, returning results as pymatgen-compatible objects.

Because all data is computed (not experimentally measured), it inherits the systematic limitations of the underlying DFT methodology — most notably, band gaps computed with the standard GGA/PBE functional are systematically underestimated relative to experiment (see "Band Gap"), and formation energies/stability rankings can shift if a relevant competing phase has not yet been calculated and added to the database. The Materials Project addresses some of these issues with correction schemes (e.g., empirical band gap corrections, GGA+U for transition-metal compounds) but users should treat MP data as a high-throughput first-pass screening tool, not a substitute for targeted, high-accuracy calculations or experimental validation on final candidates.

The Materials Project is one of several major open materials databases alongside OQMD (Open Quantum Materials Database) and AFLOW, each built with somewhat different calculation workflows and therefore not always numerically identical for the same compound — cross-referencing multiple databases is a common sanity check in serious screening studies.
