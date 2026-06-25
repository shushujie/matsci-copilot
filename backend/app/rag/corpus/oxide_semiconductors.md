---
title: "Oxide Semiconductors"
source: "matsci-copilot-curated"
url: "https://next.materialsproject.org/materials"
doc_type: "concept_note"
section: "materials_classes"
---
# Oxide Semiconductors

Oxide semiconductors are compounds combining oxygen with one or more metallic or metalloid elements that exhibit semiconducting behavior — i.e., a band gap in the roughly 0.5–4 eV range that allows their conductivity to be controlled through doping, defects, temperature, or illumination. They are a major and well-studied class of materials for several reasons that make them attractive for discovery campaigns:

- **Chemical breadth**: oxygen forms stable compounds with the vast majority of the periodic table, giving an enormous compositional space (binary, ternary, and higher-order oxides) to search.
- **Earth abundance and stability**: many oxide semiconductors use abundant, non-toxic elements (Zn, Ti, Sn, Cu, Fe) and are chemically and thermally stable in air, unlike many other semiconductor families (e.g., some sulfides and phosphides) that can be air- or moisture-sensitive.
- **Established device relevance**: oxide semiconductors are already used in transparent conducting electrodes (e.g., indium tin oxide, ITO), photocatalysis (TiO2), gas sensors (SnO2, ZnO), thin-film transistors (amorphous IGZO, used in modern display backplanes), and as photovoltaic absorber or buffer layers.

Common structural families among oxide semiconductors include:
- **Rock-salt oxides** (e.g., MgO, NiO) — cubic, often wide-gap insulators rather than semiconductors.
- **Rutile-structure oxides** (e.g., TiO2, SnO2) — tetragonal, widely used in photocatalysis and gas sensing.
- **Wurtzite oxides** (e.g., ZnO) — hexagonal, direct band gap, useful for optoelectronics.
- **Perovskite oxides** (ABO3, e.g., SrTiO3, BaTiO3) — cubic or distorted variants, tunable electronic properties through A/B-site substitution, relevant to photocatalysis, ferroelectrics, and emerging photovoltaics.
- **Spinel oxides** (AB2O4) — cubic, relevant to transparent conducting and magnetic oxide applications.

A common discovery target is identifying *new* stable oxide compositions with a band gap in a specific target window (e.g., 1–3 eV, suitable for visible-light photocatalysis or as a solar absorber) that have not yet been experimentally characterized. This typically combines: (1) a structured database search (Materials Project) filtered by composition (contains O), band gap range, and stability (low energy above hull); (2) literature/RAG context on known behavior of similar oxide families; and (3) ML property prediction to screen even more candidates than have full DFT band gap calculations available, since band structure calculations are more computationally expensive than basic formation-energy-only relaxations and are not run for every entry in a database.

A key caveat: because standard DFT (GGA/PBE) underestimates band gaps, a screening study should clearly state whether reported band gaps are raw GGA values, corrected/scissor-shifted values, or from a more accurate hybrid functional — this materially affects which candidates fall inside a target window like "1–3 eV."
