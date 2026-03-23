from eqautosci.pipeline import run_end_to_end


def test_run_end_to_end_returns_counts() -> None:
    config = {
        "source_doc": "paper",
        "input_text": "Model uses $x+y$ and $y+z$.",
        "top_k": 2,
        "seed": 42,
        "n": 100,
    }
    result = run_end_to_end(config)
    assert result["equations_extracted"] == 2
    assert result["graph_nodes"] == 2
