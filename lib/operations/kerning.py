from ..model.operation import Operation
from ..model.glyph import Glyph
from typing import Iterable, final
from fontforge import font # type: ignore

@final
class KerningOp(Operation[None]):
	"""
	Every pair in `pairs` is kerned using the the third element of the tuple as a positioning value.
	"""
	pairs: Iterable[tuple[Glyph, Glyph, int]]

	def __init__(self, pairs: Iterable[tuple[Glyph, Glyph, int]]) -> None:
		super().__init__()
		self.pairs = pairs

	def _perform(self, font: font) -> None:
		font.addLookup('kern', 'gpos_pair', (), (('kern', (('DFLT', ('dflt',)), ('brai', ('dflt',)), ('cans', ('dflt',)), ('cyrl', ('dflt',)), ('grek', ('dflt',)), ('latn', ('dflt',)), ('math', ('dflt',)), ('nko ', ('dflt',)), ('tfng', ('dflt',)))),))
		font.addLookupSubtable('kern', 'kern-0')
		for first, second, kern in self.pairs:
			first.get(font).addPosSub('kern-0', second.get(font).glyphname, kern)

	@property
	def name(self) -> str:
		return f'kerning<{self.pairs}>'
