---
title: "Crystal Systems"
source: "matsci-copilot-curated"
url: "https://pymatgen.org/pymatgen.symmetry.html"
doc_type: "concept_note"
section: "crystal_structure"
---
# Crystal Systems

A crystal system describes the symmetry of the repeating unit cell that makes up a crystalline solid. There are seven crystal systems, distinguished by the relative lengths of their unit cell axes (a, b, c) and the angles between them (α, β, γ):

1. **Cubic** — a = b = c, all angles 90°. Highest symmetry. Examples: NaCl (rock salt), many perovskites in their ideal form, diamond.
2. **Tetragonal** — a = b ≠ c, all angles 90°.
3. **Orthorhombic** — a ≠ b ≠ c, all angles 90°.
4. **Hexagonal** — a = b ≠ c, angles 90°/90°/120°. Examples: graphite, many wurtzite-structure semiconductors like GaN and ZnO.
5. **Trigonal (rhombohedral)** — related to hexagonal but with three-fold symmetry; can be described with a rhombohedral or hexagonal setting.
6. **Monoclinic** — a ≠ b ≠ c, two angles 90°, one angle ≠ 90°.
7. **Triclinic** — a ≠ b ≠ c, no angles required to be 90°. Lowest symmetry.

Each crystal system contains one or more **space groups** (230 in total across all seven systems), which fully specify the symmetry operations (rotations, reflections, translations, glide planes, screw axes) that map the crystal onto itself. The space group, not just the crystal system, is what's typically reported when uniquely identifying a structure (e.g., "Fm-3m" for the rock-salt structure, space group 225, cubic system).

Crystal symmetry has direct consequences for material properties. Higher-symmetry structures (cubic) tend to have more isotropic properties — the same behavior in every direction — while lower-symmetry structures (triclinic, monoclinic) often have direction-dependent (anisotropic) optical, electronic, and mechanical properties. Many functional material classes are strongly associated with particular crystal systems: perovskite oxides (ABO3) are commonly cubic or distorted toward tetragonal/orthorhombic; wurtzite semiconductors (GaN, ZnO, CdS) are hexagonal; rock-salt oxides (MgO, NiO) are cubic; rutile-structure oxides (TiO2, SnO2) are tetragonal.

In a computational discovery pipeline, tools like pymatgen can determine a structure's space group and crystal system directly from atomic coordinates via symmetry-finding algorithms (commonly built on spglib). This is useful both for classifying search results and for sanity-checking that a relaxed/optimized structure has not spontaneously broken symmetry in an unexpected way during simulation.
