from ..model.operation import Operation
from typing import final
from fontforge import font # type: ignore

@final
class OpticalBoundsOp(Operation[None]):
	"""
	Automatic optical bounds are added to all glyphs in the font.
	"""

	def _perform(self, font: font) -> None:
		left, lefts, right, rights = 'lfbd', 'lfbd-0', 'rtbd', 'rtbd-0'

		try:
			font.removeLookup(left)
			font.removeLookup(right)
		except OSError:
			pass
		
		font.addLookup(left, 'gpos_single', None, (('lfbd', (('DFLT', ('dflt',)), ('brai', ('dflt',)), ('cans', ('dflt',)), ('cyrl', ('dflt',)), ('grek', ('dflt',)), ('latn', ('dflt',)), ('math', ('dflt',)), ('nko ', ('dflt',)), ('tfng', ('dflt',)))),))
		font.addLookupSubtable(left, lefts)
		font.addLookup(right, 'gpos_single', None, (('rtbd', (('DFLT', ('dflt',)), ('brai', ('dflt',)), ('cans', ('dflt',)), ('cyrl', ('dflt',)), ('grek', ('dflt',)), ('latn', ('dflt',)), ('math', ('dflt',)), ('nko ', ('dflt',)), ('tfng', ('dflt',)))),))
		font.addLookupSubtable(right, rights)

		for glyph in font.glyphs():
			leftb = round(glyph.left_side_bearing)
			rightb = round(glyph.right_side_bearing)
			glyph.addPosSub(lefts, -leftb, 0, -leftb, 0)
			glyph.addPosSub(rights, 0, 0, -rightb, 0)

	@property
	def name(self) -> str:
		return 'optical_bounds'
