---
title: "Limitations of DFT for Materials Prediction"
source: "matsci-copilot-curated"
url: "https://docs.materialsproject.org/methodology/materials-methodology/calculation-details"
doc_type: "concept_note"
section: "computational_methods"
---
# Limitations of DFT for Materials Prediction

While density functional theory (DFT) is the backbone of large-scale computational materials databases, it has several well-documented systematic limitations that anyone interpreting DFT-derived data should keep in mind:

1. **Band gap underestimation**: standard GGA/PBE functionals systematically underestimate electronic band gaps, sometimes severely (the well-known "DFT band gap problem"). More accurate methods (hybrid functionals like HSE06, or many-body GW calculations) correct this but are far more computationally expensive, so they are typically only applied to a small subset of materials rather than an entire database.

2. **Strongly correlated systems**: standard functionals often poorly describe materials with localized d or f electrons (many transition-metal oxides, rare-earth compounds), sometimes predicting qualitatively wrong behavior (e.g., metallic instead of insulating). The GGA+U correction partially addresses this by adding an empirical Hubbard U term, but the correct U value is system-dependent and not always known a priori.

3. **Van der Waals interactions**: standard GGA functionals do not capture long-range dispersion (van der Waals) forces well, which matters for layered materials (e.g., graphite, MoS2) and molecular crystals. Dispersion-corrected functionals (e.g., DFT-D3) are sometimes added but introduce additional approximation.

4. **Finite-temperature and entropic effects**: most high-throughput DFT calculations are performed at 0 K and 0 pressure, ignoring thermal expansion, vibrational entropy, and configurational entropy. This means computed stability rankings (energy above hull) can shift, sometimes significantly, at the finite temperatures relevant to real synthesis and operation — a material that appears unstable at 0 K can become stable at elevated temperature due to entropic stabilization, and vice versa.

5. **Incomplete phase space**: the convex hull used for stability analysis is only as complete as the set of structures that have actually been calculated. A newly discovered or newly calculated competing phase can retroactively change a material's energy above hull, meaning database stability rankings are a snapshot in time, not an absolute truth.

6. **Defects and disorder**: standard DFT calculations typically model perfect, ordered, defect-free crystals at 0 K. Real materials contain point defects, dopants, grain boundaries, and (for some compositions) chemical disorder, all of which can significantly affect electronic, optical, and mechanical properties relative to the idealized calculation.

The practical implication for a discovery assistant is that DFT/database-derived properties should be clearly labeled as computed/predicted values, accompanied by known sources of systematic error relevant to the property in question, rather than presented as equivalent to experimentally measured ground truth.
