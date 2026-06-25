---
title: "Formation Energy"
source: "matsci-copilot-curated"
url: "https://docs.materialsproject.org/methodology/thermodynamic-stability/formation-energy"
doc_type: "concept_note"
section: "thermodynamic_stability"
---
# Formation Energy

Formation energy (often reported as formation energy per atom) is the energy released or absorbed when a compound forms from its constituent elements in their standard reference states (e.g., O2 gas, solid Fe, etc.). It is calculated as:

E_formation = E_compound - sum(n_i * E_i_reference)

divided by the total number of atoms, where E_compound is the DFT total energy of the compound's unit cell, n_i is the number of atoms of element i, and E_i_reference is the DFT energy per atom of the most stable elemental reference phase for element i.

A negative formation energy means the compound is energetically favorable to form relative to its separated elements — most stable, naturally occurring compounds (oxides, sulfides, many intermetallics) have negative formation energies. A positive formation energy means the compound is less stable than the isolated elements and would tend to decompose back into them, although kinetic barriers can still allow such phases to be observed experimentally or to exist as metastable phases.

Formation energy per atom is one of the primary inputs used to construct the convex hull for a chemical system (see "Energy Above Hull"). It is also useful on its own as a rough indicator of bond strength and chemical favorability: more negative formation energies generally correspond to stronger, more ionic or covalent bonding (e.g., many oxides and fluorides have strongly negative formation energies), while weakly bonded or van der Waals systems tend to have formation energies closer to zero.

Formation energies computed with DFT are sensitive to the choice of exchange-correlation functional, the reference states chosen for each element, and corrections applied for known DFT errors (e.g., the GGA+U correction commonly applied to transition-metal oxides to correct for systematic errors in oxidation energies). Because of this, formation energies from different sources or computed with different methodologies are not always directly comparable — the Materials Project applies a consistent correction scheme so that formation energies across its database can be compared with each other.

In a materials discovery workflow, formation energy is typically combined with energy above hull: formation energy tells you whether a compound is favorable relative to its elements, while energy above hull tells you whether it is favorable relative to the best competing combination of other known phases at that composition.
