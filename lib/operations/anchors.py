
from ..model.operation import Operation
from typing import Callable, Literal, Union, final
from fontforge import font, glyph # type: ignore

AnchorType = Union[Literal['base', 'mark', 'basemark', 'entry', 'exit'], tuple[Literal['ligature'], int]]

@final
class MathAnchorsOp(Operation[None]):
	"""
	All glyphs satisfying `filter` with an anchor satisfying `is_anchor` anchor are given math mode offsets.
	"""
	is_anchor: Callable[[str, AnchorType, float, float], bool]
	filter: Callable[[glyph], bool]

	def __init__(self, is_anchor: Callable[[str, AnchorType, float, float], bool], filter: Callable[[glyph], bool]) -> None:
		super().__init__()
		self.is_anchor = is_anchor
		self.filter = filter

	def _perform(self, font: font) -> None:
		for glyph in font.glyphs():
			if not self.filter(glyph): continue
			for anchor in glyph.anchorPoints:
				ty = (anchor[1], anchor[4]) if anchor[1] == 'ligature' else anchor[1]
				if self.is_anchor(anchor[0], ty, anchor[2], anchor[3]):
					glyph.topaccent = round(anchor[2])
					break

	@property
	def name(self) -> str:
		return 'anchors'
