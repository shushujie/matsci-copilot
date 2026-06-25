---
title: "Band Gap"
source: "matsci-copilot-curated"
url: "https://docs.materialsproject.org/methodology/electronic-structure/band-structure"
doc_type: "concept_note"
section: "electronic_structure"
---
# Band Gap

The band gap of a material is the energy difference between the top of the valence band (the highest range of electron energies that is normally filled) and the bottom of the conduction band (the lowest range that is normally empty). It is one of the most important properties for classifying and selecting electronic and optical materials.

Materials are broadly categorized by band gap size:
- **Conductors / metals**: no band gap (bands overlap), electrons move freely.
- **Semiconductors**: a moderate band gap, typically cited as roughly 0–3 eV, though the boundary with insulators is not sharp. Semiconductors can be made conductive under the right conditions (heat, light, doping, applied voltage).
- **Insulators**: a large band gap (commonly more than ~3–4 eV), requiring very high energy to excite electrons across it.

Band gap size determines what a material is useful for. Silicon (~1.1 eV) and GaAs (~1.4 eV) are used in transistors and solar cells because their gaps are well matched to visible/near-infrared photon energies and thermal excitation at device operating temperatures. Wide-gap semiconductors like GaN (~3.4 eV) are used for blue/UV LEDs and high-power electronics. For solar absorbers specifically, the Shockley–Queisser analysis suggests an optimal single-junction band gap around 1.1–1.4 eV for the solar spectrum, though materials with gaps from roughly 1–3 eV are commonly explored depending on the device architecture (e.g., tandem cells use a range of gaps).

Band gaps can be **direct** (the valence band maximum and conduction band minimum occur at the same momentum/k-point) or **indirect** (they occur at different k-points). Direct-gap materials absorb and emit light much more efficiently, which matters for LEDs, lasers, and thin-film solar absorbers; indirect-gap materials like silicon require greater thickness to absorb the same amount of light.

A key caveat for computational screening: standard DFT methods (especially GGA/PBE functionals) systematically *underestimate* band gaps, sometimes by 30–50% or more, because of the well-known "band gap problem" related to the self-interaction error in approximate exchange-correlation functionals. More accurate (but far more computationally expensive) methods like hybrid functionals (HSE06) or many-body perturbation theory (GW) are often used to correct DFT band gaps before comparing against experiment. When screening candidate materials by band gap (e.g., for oxide semiconductors with a target gap of 1–3 eV), it's important to know which level of theory produced the reported value, since a material reported as having a 0.5 eV gap under GGA might have an actual experimental gap closer to 1.5–2 eV.
