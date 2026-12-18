from ..model.operation import Operation
from typing import Callable, final
from fontforge import font, glyph # type: ignore

@final
class DeleteOp(Operation[None]):
	"""
	All glyphs satisfying `filter` are deleted.
	"""
	filter: Callable[[glyph], bool]

	def __init__(self, filter: Callable[[glyph], bool]) -> None:
		super().__init__()
		self.filter = filter

	def _perform(self, font: font) -> None:
		for glyph in font.glyphs():
			if self.filter(glyph): font.removeGlyph(glyph)

	@property
	def name(self) -> str:
		return 'delete'
