---
title: "X-ray Diffraction Basics"
source: "matsci-copilot-curated"
url: "https://pymatgen.org/pymatgen.analysis.diffraction.html"
doc_type: "concept_note"
section: "characterization"
---
# X-ray Diffraction (XRD) Basics

X-ray diffraction is the primary experimental technique used to determine and verify the crystal structure of a material. When X-rays of a known wavelength strike a crystalline sample, they scatter off the periodic arrangement of atoms and interfere constructively at specific angles determined by Bragg's Law:

n·λ = 2·d·sin(θ)

where λ is the X-ray wavelength, d is the spacing between atomic planes, θ is the angle of incidence, and n is an integer order of reflection. The result is a diffraction pattern — a plot of scattered X-ray intensity versus angle (2θ) — consisting of a series of peaks at angles corresponding to the various atomic plane spacings present in the crystal.

The position of each peak (2θ) reveals the lattice spacings (d-values) in the crystal, which in turn reveal the unit cell parameters and crystal system. The relative intensity of each peak depends on which atoms occupy which positions in the unit cell (the structure factor), so the overall pattern acts as a structural "fingerprint" that can be compared against reference patterns or simulated patterns from a candidate structure to confirm or rule out a match.

In computational materials science, simulated XRD patterns can be generated directly from a candidate crystal structure (e.g., using pymatgen's diffraction analysis tools), which is useful in two main ways:
- **Verification**: confirming that a synthesized sample matches the intended computationally-predicted structure, by comparing experimental and simulated patterns.
- **Phase identification**: matching an experimental pattern from an unknown sample against a database of simulated/reference patterns (e.g., from the Materials Project) to identify which known phase(s) are present, including detecting mixtures of phases or unwanted secondary phases from a synthesis attempt.

XRD has well-known limitations: it is most sensitive to elements with more electrons (heavier atoms scatter X-rays more strongly), making light elements like lithium, hydrogen, or oxygen harder to locate precisely in the presence of heavier atoms. It also struggles to distinguish very similar structures (e.g., closely related polymorphs) or to characterize purely amorphous (non-crystalline) materials, for which complementary techniques (e.g., pair distribution function analysis, electron microscopy) are often used instead.

For a materials discovery pipeline, XRD is primarily an experimental validation step that comes *after* a computational/database screening stage has proposed a shortlist of candidates — it is not itself a discovery tool, but the bridge between computational predictions and confirmed, synthesized materials.
