from eqautosci.ingest import extract_equations_from_text


def test_extract_equations_from_text() -> None:
    text = "This is $a+b$ and this is \\[c+d\\]."
    equations = extract_equations_from_text(text, source_doc="doc")
    assert len(equations) == 2
