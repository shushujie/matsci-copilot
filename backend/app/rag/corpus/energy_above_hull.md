---
title: "Energy Above Hull"
source: "matsci-copilot-curated"
url: "https://docs.materialsproject.org/methodology/thermodynamic-stability/energy-above-hull"
doc_type: "concept_note"
section: "thermodynamic_stability"
---
# Energy Above Hull

Energy above hull (E_hull) is the standard metric the Materials Project uses to quantify the thermodynamic stability of a candidate material. For a given composition, the "convex hull" is constructed from the formation energies of all known phases in that chemical system, including elemental references and any stable compounds. The hull represents the lowest possible energy achievable at each composition through a combination (mixture) of stable phases.

A material's energy above hull is the difference between its formation energy per atom and the energy of the hull at that same composition. A material sitting exactly on the hull (E_hull = 0) is predicted to be thermodynamically stable — it will not spontaneously decompose into a mixture of other phases. A material with a positive E_hull is metastable or unstable: the larger the value, the more thermodynamically favorable it would be for that material to decompose into a combination of more stable neighboring phases.

In practice, small positive values of E_hull (commonly under roughly 25–50 meV/atom, though the exact threshold is debated and depends on the chemical system) are often still considered synthesizable, because real materials can be kinetically stabilized even if they are not the true ground state. Many useful materials — including some battery cathodes and metastable polymorphs — exist at small positive energies above hull. Values much larger than this threshold are increasingly unlikely to be experimentally realizable without special synthesis conditions (e.g., high pressure, thin-film epitaxial stabilization, or doping).

Energy above hull is computed from density functional theory (DFT) total energies, typically using a consistent set of calculation parameters (pseudopotentials, exchange-correlation functional, convergence criteria) so that energies across different compounds in a chemical system can be meaningfully compared. Because DFT energies have systematic errors and the convex hull is only as complete as the set of known/calculated phases, energy above hull is a useful but imperfect proxy for real-world stability — newly discovered phases can shift the hull, and DFT errors (especially for strongly correlated or van der Waals systems) can shift a material's position relative to it.

When screening for new materials — for example, searching for stable oxide semiconductors — energy above hull is typically used as a hard or soft filter: candidates with low E_hull are prioritized as more likely to be synthesizable, while those with high E_hull are flagged as speculative or requiring non-equilibrium synthesis routes.
