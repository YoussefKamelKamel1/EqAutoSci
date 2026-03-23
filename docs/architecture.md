# Architecture

EqAutoSci uses a 3-stage agentic loop:
1. Equation extraction and symbolic normalization
2. Equation-graph grounded hypothesis generation
3. Simulation execution and claim consistency scoring

The key safety property is grounding: generated hypotheses must reference supporting equation nodes.
