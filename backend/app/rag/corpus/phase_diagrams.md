---
title: "Phase Diagrams"
source: "matsci-copilot-curated"
url: "https://docs.materialsproject.org/methodology/phase-diagram"
doc_type: "concept_note"
section: "thermodynamic_stability"
---
# Phase Diagrams

A phase diagram maps out which phase (or combination of phases) is thermodynamically stable as a function of composition and, in more general forms, temperature and pressure. In computational materials screening, the most common type encountered is the **composition phase diagram at fixed temperature and pressure (typically 0 K, 0 GPa)**, which is constructed directly from the convex hull of formation energies across all known compounds in a chemical system (see "Energy Above Hull").

For a binary system (two elements, e.g., Li–O), the phase diagram is typically plotted as formation energy per atom (y-axis) versus composition fraction (x-axis), with the convex hull drawn as the lower boundary connecting the most stable compounds. Compounds lying exactly on this lower boundary are stable; any compound above it will tend to decompose into a mixture of its two neighboring stable phases on the hull.

For ternary systems (three elements, e.g., Li–Fe–O), the diagram becomes a 2D simplex (triangle) with each corner representing a pure element, and the stability landscape is visualized as a 3D convex hull surface above this triangle, or via 2D projections/contour plots of energy above hull. Higher-order systems (quaternary and beyond) become difficult to visualize directly and are usually analyzed numerically (e.g., reporting energy above hull values for relevant slices or specific compositions) rather than plotted as a complete diagram.

Phase diagrams answer a critical practical question for materials synthesis: if you mix elements or precursors in a given ratio and let the system reach equilibrium, what set of phases will actually form? This is directly useful for predicting potential decomposition products of an unstable candidate, identifying competing phases that might form as unwanted byproducts during synthesis, and understanding the synthesis "window" (composition range) within which a target phase is the equilibrium product.

Temperature- and pressure-dependent phase diagrams (going beyond the simple 0 K composition diagram) require additional thermodynamic data (entropy, heat capacity, equations of state) and are more computationally demanding to construct; they are commonly used in metallurgy and alloy design (e.g., classic binary alloy phase diagrams showing solidus/liquidus lines) but are less commonly available at scale in high-throughput DFT databases, which mostly provide the simpler 0 K, 0 GPa composition-only view.
