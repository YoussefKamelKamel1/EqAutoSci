from pathlib import Path
from typing import Dict, Any

from eqautosci.ingest import extract_equations_from_text
from eqautosci.equations import EquationGraphBuilder
from eqautosci.hypothesis import generate_grounded_hypotheses
from eqautosci.simulation import run_simulation_stub


def run_end_to_end(config: Dict[str, Any]) -> Dict[str, Any]:
    input_text = config.get("input_text", "")
    source_doc = config.get("source_doc", "sample_paper")

    equations = extract_equations_from_text(input_text, source_doc=source_doc)
    graph = EquationGraphBuilder().build(equations)
    hypotheses = generate_grounded_hypotheses(graph, top_k=config.get("top_k", 3))
    simulation = run_simulation_stub(seed=config.get("seed", 42), n=config.get("n", 500))

    return {
        "equations_extracted": len(equations),
        "graph_nodes": graph.number_of_nodes(),
        "graph_edges": graph.number_of_edges(),
        "hypotheses": [h.text for h in hypotheses],
        "simulation": {
            "mean": simulation.mean,
            "std": simulation.std,
            "n": simulation.n,
        },
    }
