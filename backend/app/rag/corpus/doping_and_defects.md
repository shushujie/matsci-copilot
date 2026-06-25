---
title: "Doping and Defects in Semiconductors"
source: "matsci-copilot-curated"
url: "https://next.materialsproject.org/materials"
doc_type: "concept_note"
section: "electronic_structure"
---
# Doping and Defects in Semiconductors

Doping is the intentional introduction of impurity atoms into a semiconductor to control its electrical conductivity and carrier type. It is the foundation of virtually all practical semiconductor devices, since undoped ("intrinsic") semiconductors generally have too few free charge carriers to be useful on their own.

There are two basic types of doping:
- **n-type doping**: introducing atoms with more valence electrons than the host atom they replace, contributing extra electrons to the conduction band (e.g., phosphorus substituting for silicon, or aluminum/gallium substituting for zinc in ZnO).
- **p-type doping**: introducing atoms with fewer valence electrons than the host, creating "holes" (missing electrons) that act as positive charge carriers (e.g., boron substituting for silicon).

For oxide semiconductors specifically, achieving good p-type doping is often much harder than n-type doping — many wide-gap oxides (ZnO, SnO2, In2O3) are naturally or easily made n-type but resist p-type doping due to a phenomenon sometimes called "doping asymmetry," related to the position of the valence band relative to the energy levels introduced by typical acceptor dopants. This asymmetry is a major practical bottleneck in oxide electronics and a frequent target of new-materials searches that aim to find naturally p-type-dopable oxide semiconductors.

Beyond intentional doping, all real crystals contain **native point defects**: vacancies (missing atoms), interstitials (extra atoms squeezed into non-lattice positions), and antisites (an atom occupying the wrong lattice site). These defects can act as unintentional dopants (donating or accepting electrons), as traps that reduce carrier mobility and device efficiency, or as recombination centers that limit photoluminescence and solar cell performance. For example, oxygen vacancies are a common and consequential native defect in many metal oxides, often acting as unintentional n-type dopants and strongly influencing measured conductivity.

Defect behavior is computationally studied using **defect formation energy** calculations: the energy cost of introducing a given defect (often as a function of the chemical potential of the relevant species and the Fermi level), which determines which defects are likely to form under given synthesis conditions and what charge state they adopt. These calculations are significantly more computationally expensive than basic formation-energy/stability screening (they typically require large supercells to avoid spurious defect-defect interactions, plus careful finite-size and electrostatic corrections), so defect data is far less available at scale in large databases compared to bulk formation energies and band gaps.

For a discovery assistant, this means that database-level screening (composition, stability, bulk band gap) can identify *candidate* host materials, but predicting actual dopability and defect tolerance typically requires either targeted defect calculations or literature-based domain knowledge not captured by bulk property databases alone.
