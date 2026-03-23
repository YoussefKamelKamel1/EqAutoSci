# EqAutoSci

EqAutoSci is an end-to-end agentic system for equation-grounded hypothesis generation and simulation from scientific literature.

## What It Does
- Equation extraction from papers (PDF to symbolic form)
- Notation normalization and equation knowledge graph construction
- Grounded hypothesis generation anchored to equation structure
- Simulation code generation and validation loop against literature claims

## Pipeline Overview
1. Ingest PDF papers and extract equations in LaTeX/MathML form.
2. Resolve notation conflicts and build a typed equation graph.
3. Generate hypotheses constrained by equation graph neighborhoods.
4. Compile equations into executable Python and run simulations.
5. Compare simulation outputs with extracted claims and score consistency.

## Project Layout
- src/eqautosci/ingest: PDF parsing and equation extraction
- src/eqautosci/equations: canonicalization and graph building
- src/eqautosci/hypothesis: grounded hypothesis generation
- src/eqautosci/simulation: code generation and numerical execution
- src/eqautosci/pipeline: orchestration entrypoints
- configs: model and pipeline settings
- docs: design specs and methodology
- tests: unit and integration tests

## Quick Start
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
pip install -e .
python scripts/run_pipeline.py --config configs/pipeline/default.yaml
```

## Research Novelty
EqAutoSci combines three capabilities in a single loop: extraction, equation-grounded reasoning, and executable simulation feedback.
