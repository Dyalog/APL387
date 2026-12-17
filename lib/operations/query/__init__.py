from .glyphs import QueryGlyphsOp
from typing import Callable
from fontforge import glyph # type: ignore

__all__ = [
	'glyphs'
]

def glyphs(filter: Callable[[glyph], bool] = lambda _: True) -> QueryGlyphsOp:
	return QueryGlyphsOp(filter)
