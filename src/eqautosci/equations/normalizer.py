import sympy as sp


def normalize_equation(raw_equation: str) -> str:
    """Best-effort symbolic normalization for notation harmonization."""
    cleaned = raw_equation.replace("\\,", " ").replace(" ", "")
    try:
        expr = sp.sympify(cleaned)
        return str(sp.simplify(expr))
    except Exception:
        return cleaned
