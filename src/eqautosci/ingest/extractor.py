from dataclasses import dataclass
import re
from typing import List


@dataclass
class ExtractedEquation:
    source_doc: str
    raw_equation: str
    index: int


EQUATION_PATTERN = re.compile(r"\$(.+?)\$|\\\[(.+?)\\\]", re.DOTALL)


def extract_equations_from_text(text: str, source_doc: str) -> List[ExtractedEquation]:
    """Extract inline or display equations from text fragments."""
    equations: List[ExtractedEquation] = []
    for idx, match in enumerate(EQUATION_PATTERN.finditer(text)):
        raw = match.group(1) or match.group(2) or ""
        raw = raw.strip()
        if raw:
            equations.append(ExtractedEquation(source_doc=source_doc, raw_equation=raw, index=idx))
    return equations
