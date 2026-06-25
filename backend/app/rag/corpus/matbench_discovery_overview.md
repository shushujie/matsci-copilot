---
title: "Matbench Discovery Overview"
source: "matsci-copilot-curated"
url: "https://matbench-discovery.materialsproject.org/"
doc_type: "tool_reference"
section: "evaluation_benchmarks"
---
# Matbench Discovery Overview

Matbench Discovery is a benchmark framework designed to evaluate machine learning models on a task that closely mirrors real-world materials discovery: given a large set of unrelaxed (or relaxed) candidate crystal structures, predict which ones are thermodynamically stable (i.e., have energy above hull below some threshold, commonly 0 eV/atom or a small positive cutoff).

It was created in response to a gap in earlier ML-for-materials benchmarks, which typically evaluated models on regression accuracy for properties of *already-known, already-stable* materials (e.g., "predict the formation energy of this known compound to within X meV/atom"). That kind of benchmark doesn't reflect the actual discovery use case, where the goal is to sift through a huge number of hypothetical candidate structures — most of which are not stable — and correctly flag the rare stable ones, without prior knowledge of which compounds are real.

Matbench Discovery frames this as a combined regression + classification problem:
- **Regression**: predict each candidate's formation energy (and from it, energy above hull), measured with metrics like MAE (mean absolute error).
- **Classification**: based on the predicted energy above hull, classify each candidate as "stable" or "not stable" relative to a threshold, measured with precision, recall, F1, and the area under the precision-recall curve.

The benchmark uses a large dataset of DFT-relaxed structures (drawn from sources including the Materials Project and the WBM dataset of hypothetical substitution-derived structures) as ground truth, and evaluates submitted models — typically machine-learned interatomic potentials and graph neural networks such as CHGNet, MACE, M3GNet, and others — on how well they reproduce DFT-quality stability rankings at a tiny fraction of the computational cost.

Models that perform well on Matbench Discovery are of particular interest for high-throughput materials screening pipelines, because they enable filtering millions of candidate structures down to a much smaller, DFT-verification-worthy shortlist using only a fast ML potential, dramatically reducing the computational cost of large-scale discovery campaigns. The benchmark also tracks practical considerations beyond raw accuracy, such as inference speed and whether a model requires structure relaxation as a preprocessing step, since these affect real-world throughput.

For a Q&A or screening assistant, the key takeaway is that ML-predicted stability and properties (especially from fast surrogate models) should always be presented with appropriate uncertainty/confidence framing rather than treated as equivalent to a full DFT calculation or experimental measurement.
