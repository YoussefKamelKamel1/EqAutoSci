from dataclasses import dataclass
from typing import List

import networkx as nx


@dataclass
class GroundedHypothesis:
    text: str
    supporting_nodes: List[str]


def generate_grounded_hypotheses(graph: nx.DiGraph, top_k: int = 5) -> List[GroundedHypothesis]:
    """Generate template hypotheses from highly connected equation nodes."""
    ranked = sorted(graph.degree, key=lambda item: item[1], reverse=True)
    hypotheses: List[GroundedHypothesis] = []

    for node_id, degree in ranked[:top_k]:
        normalized = graph.nodes[node_id].get("normalized", "")
        text = (
            "If the dynamics are governed by "
            f"{normalized}, then perturbing its highest-sensitivity term should produce measurable divergence in outcomes."
        )
        hypotheses.append(GroundedHypothesis(text=text, supporting_nodes=[node_id]))
    return hypotheses
