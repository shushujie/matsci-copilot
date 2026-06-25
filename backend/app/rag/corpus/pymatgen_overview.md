---
title: "pymatgen Overview"
source: "matsci-copilot-curated"
url: "https://pymatgen.org/"
doc_type: "tool_reference"
section: "software_tools"
---
# pymatgen Overview

pymatgen (Python Materials Genomics) is an open-source Python library for materials analysis, originally developed as part of the Materials Project and now widely used across the computational materials science community. It provides the core data structures and analysis tools needed to work with crystal structures, electronic structure data, and the outputs of common DFT codes.

Key capabilities include:

- **Structure representation**: the `Structure` and `Molecule` classes represent crystal structures and molecules respectively, storing lattice parameters, atomic species, and fractional/Cartesian coordinates. These objects support operations like supercell generation, symmetry analysis, and structure comparison.
- **Composition analysis**: the `Composition` class parses chemical formulas (including non-integer/disordered formulas), computes element fractions, reduced formulas, and molecular weights, and can guess likely oxidation states for elements in a compound using statistical rules (the `oxi_state_guesses` method).
- **Symmetry analysis**: integration with spglib to determine space groups, crystal systems, and symmetry-equivalent sites directly from a `Structure` object.
- **I/O with DFT codes**: parsers and writers for VASP, Quantum ESPRESSO, ABINIT, and other common electronic structure codes, making it possible to generate input files and parse output files (energies, forces, band structures, density of states) programmatically.
- **Phase diagram and stability analysis**: tools to construct convex hulls from a set of compounds' formation energies and compute energy above hull for any composition in a chemical system (see "Energy Above Hull").
- **Electronic structure analysis**: tools for working with band structures and densities of states, including band gap extraction and direct/indirect gap classification.
- **Materials Project API integration**: the `mp-api` package (a companion library) uses pymatgen's data structures as the native format for querying and receiving data from the Materials Project database.

In a typical materials discovery workflow, pymatgen serves as the common data layer: structures retrieved from a database like the Materials Project are represented as pymatgen `Structure` objects, which can then be analyzed (composition, symmetry, oxidation states), fed into other tools (matminer for featurization, ASE for further simulation), or used to generate new DFT input files for follow-up calculations on uncharacterized candidates.

Because pymatgen is deterministic and grounded in well-defined crystallographic and chemical rules, it is commonly used as a "tool" in AI-assisted materials workflows to provide reliable, non-hallucinated structural and compositional analysis that complements probabilistic outputs from language models or ML property predictors.
