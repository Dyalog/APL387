from ..model.operation import Operation
from ..model.glyph import Glyph
from typing import Iterable, final
from fontforge import font # type: ignore

@final
class MathOp(Operation[None]):
	"""
	Math properties `properties`, vertical constructions `vconstruct`, and horizontal constructions `hconstruct` are added to the font.
	"""
	properties: list[tuple[str, int]]
	vconstruct: list[tuple[Glyph, Iterable[tuple[Glyph, bool, int, int, int]]]]
	hconstruct: list[tuple[Glyph, Iterable[tuple[Glyph, bool, int, int, int]]]]

	def __init__(self, properties: Iterable[tuple[str, int]], vconstruct: Iterable[tuple[Glyph, Iterable[tuple[Glyph, bool, int, int, int]]]], hconstruct: Iterable[tuple[Glyph, Iterable[tuple[Glyph, bool, int, int, int]]]]) -> None:
		super().__init__()
		self.properties = list(properties)
		self.vconstruct = list(vconstruct)
		self.hconstruct = list(hconstruct)

	def _perform(self, font: font) -> None:
		for k, v in self.properties:
			exec(f'font.math.{k} = v', { 'font': font, 'v': v })
		for k, v in self.vconstruct:
			k.get(font).verticalComponents = tuple((g.get(font).glyphname, x, s, e, a) for g, x, s, e, a in v)
		for k, v in self.hconstruct:
			k.get(font).horizontalComponents = tuple((g.get(font).glyphname, x, s, e, a) for g, x, s, e, a in v)

	@property
	def name(self) -> str:
		return f'math<{len(self.properties)} properties, {len(self.vconstruct)} vert, {len(self.hconstruct)} horiz>'