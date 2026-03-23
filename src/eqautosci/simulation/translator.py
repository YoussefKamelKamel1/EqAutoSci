from textwrap import dedent


def equation_to_python_function(normalized_equation: str, function_name: str = "model_fn") -> str:
    """Create a simple Python callable template from a normalized equation string."""
    safe_expr = normalized_equation.replace("^", "**")
    return dedent(
        f"""
        import numpy as np

        def {function_name}(x, params):
            # TODO: map symbols in equation to params keys robustly.
            return {safe_expr}
        """
    ).strip()
