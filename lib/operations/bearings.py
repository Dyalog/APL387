from ..model.operation import Operation
from typing import Callable, Optional, final
from fontforge import font, glyph # type: ignore

@final
class BearingsOp(Operation[None]):
	"""
	All glyphs except those marked by `exclude` are given left bearing `left` and right bearing `right`.
	"""
	left: Optional[int]
	right: Optional[int]
	filter: Callable[[glyph], bool]

	def __init__(self, left: Optional[int], right: Optional[int], filter: Callable[[glyph], bool]) -> None:
		super().__init__()
		self.left = left
		self.right = right
		self.filter = filter

	def _perform(self, font: font) -> None:
		for glyph in font.glyphs():
			if not self.filter(glyph): continue
			if self.left is not None: glyph.left_side_bearing = self.left
			if self.right is not None: glyph.right_side_bearing = self.right

	@property
	def name(self) -> str:
		return 'bearings'
