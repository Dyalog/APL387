
from ..model.operation import Operation
from ..model.glyph import Glyph, swap
from typing import Callable, Optional, final
from fontforge import font, glyph # type: ignore

@final
class SwapOp(Operation[None]):
	"""
	Every glyph where `find` doesn't return `None` is swapped with the glyph it returned.
	"""
	find: Callable[[glyph], Optional[Glyph]]

	def __init__(self, find: Callable[[glyph], Optional[Glyph]]) -> None:
		super().__init__()
		self.find = find

	def _perform(self, font: font) -> None:
		for glyph in font.glyphs():
			base = self.find(glyph)
			if base is not None:
				base = base.get(font)
				swap(base, glyph)

	@property
	def name(self) -> str:
		return 'swap<?>'
