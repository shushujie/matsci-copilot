---
title: "Thermodynamic Stability in Materials Screening"
source: "matsci-copilot-curated"
url: "https://docs.materialsproject.org/methodology/thermodynamic-stability"
doc_type: "concept_note"
section: "thermodynamic_stability"
---
# Thermodynamic Stability in Materials Screening

Thermodynamic stability is the question of whether a material, once formed, will remain in its current phase rather than spontaneously transforming into a different, lower-energy arrangement of the same atoms (decomposition into other compounds, or a different crystal structure of the same composition — a polymorph).

In computational screening, stability is most commonly assessed using two related but distinct concepts:
- **Formation energy** — is the compound favorable relative to its constituent elements? (See "Formation Energy".)
- **Energy above hull** — is the compound favorable relative to the best mixture of *other known compounds* at that composition, not just the pure elements? (See "Energy Above Hull".)

A material can have a strongly negative formation energy (very favorable compared to its elements) while still having a significant positive energy above hull, if some other compound or combination of compounds at a similar composition is even more favorable. This is why energy above hull, not formation energy alone, is the primary stability filter used in most discovery pipelines.

It's important to distinguish thermodynamic stability from two related but different concepts:
- **Mechanical stability** — whether the crystal structure is stable against small atomic displacements (no imaginary phonon modes, positive-definite elastic tensor). A material can be thermodynamically metastable (positive E_hull) yet still mechanically stable, meaning it won't spontaneously distort even if it could, in principle, lower its energy by decomposing into other phases.
- **Kinetic stability / synthesizability** — whether a material can actually be made and will persist under real-world conditions (room temperature, ambient pressure, finite time). Many useful, commercially important materials are thermodynamically metastable (small positive E_hull) but kinetically stable for practical purposes — the energy barrier to decomposition is high enough that it doesn't happen on relevant timescales. Diamond itself is a classic example: it is metastable relative to graphite at standard conditions, but the barrier to converting is so large that diamond persists indefinitely.

For this reason, screening pipelines often use energy above hull as a soft ranking signal rather than a hard pass/fail cutoff — for example, prioritizing candidates with E_hull below ~25–50 meV/atom as "likely synthesizable," while still reporting candidates above that threshold with an appropriate caveat rather than discarding them outright, since synthesis conditions (temperature, pressure, dopants, thin-film strain) can sometimes stabilize phases that appear metastable in a simple 0 K, 0-pressure DFT calculation.
