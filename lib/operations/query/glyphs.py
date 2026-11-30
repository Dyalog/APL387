from ...model.operation import Operation
from typing import Callable, Iterable, final
from fontforge import font, glyph # type: ignore

@final
class QueryGlyphsOp(Operation[Iterable[glyph]]):
	"""
	Query all the glyphs satisfying `filter`.
	"""
	filter: Callable[[glyph], bool]

	def __init__(self, filter: Callable[[glyph], bool]) -> None:
		super().__init__()
		self.filter = filter

	def _perform(self, font: font) -> Iterable[glyph]:
		return (g for g in font.glyphs() if self.filter(g))

	@property
	def name(self) -> str:
		return f'@glyphs<?>'
