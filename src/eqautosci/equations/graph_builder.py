from dataclasses import dataclass
from typing import Iterable, List

import networkx as nx

from eqautosci.ingest.extractor import ExtractedEquation
from eqautosci.equations.normalizer import normalize_equation


@dataclass
class EquationNode:
    node_id: str
    normalized: str
    source_doc: str


class EquationGraphBuilder:
    def __init__(self) -> None:
        self.graph = nx.DiGraph()

    def build(self, equations: Iterable[ExtractedEquation]) -> nx.DiGraph:
        nodes: List[EquationNode] = []
        for eq in equations:
            normalized = normalize_equation(eq.raw_equation)
            node_id = f"{eq.source_doc}:{eq.index}"
            node = EquationNode(node_id=node_id, normalized=normalized, source_doc=eq.source_doc)
            nodes.append(node)
            self.graph.add_node(node_id, normalized=normalized, source_doc=eq.source_doc)

        # Connect equations sharing symbolic tokens as lightweight grounding edges.
        for i in range(len(nodes)):
            for j in range(i + 1, len(nodes)):
                shared = _shared_symbol_count(nodes[i].normalized, nodes[j].normalized)
                if shared > 0:
                    self.graph.add_edge(nodes[i].node_id, nodes[j].node_id, weight=shared)
                    self.graph.add_edge(nodes[j].node_id, nodes[i].node_id, weight=shared)
        return self.graph


def _shared_symbol_count(eq_a: str, eq_b: str) -> int:
    symbols_a = set(ch for ch in eq_a if ch.isalpha())
    symbols_b = set(ch for ch in eq_b if ch.isalpha())
    return len(symbols_a.intersection(symbols_b))
