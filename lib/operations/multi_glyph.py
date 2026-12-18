from ..model.operation import Operation
from ..model.glyph import Glyph
from enum import Enum
from typing import Iterable, final
from fontforge import font # type: ignore
import psMat # type: ignore

def scale_from_center(w: int, h: int, sx: float, sy: float | None = None) -> tuple[float, float, float, float, float, float]:
	sy = sy or sx
	return (sx, 0, 0, sy, (w / 2) * (1 - sx), (h / 2) * (1 - sy))

class MultiLayout(str, Enum):
	DIAGONAL_3 = 'diagonal_3'
	STACK = 'stack'
	COMBINING = 'combining'

@final
class MultiGlyphOp(Operation[None]):
	"""
	`target` is composed using references to `glyphs` in the style specified by `layout`, and then unlinked if `unlink`.
	"""
	layout: MultiLayout
	target: Glyph
	glyphs: list[Glyph]
	unlink: bool

	def __init__(self, layout: MultiLayout, target: Glyph, glyphs: Iterable[Glyph], unlink: bool = False) -> None:
		super().__init__()
		self.layout = layout
		self.target = target
		self.glyphs = list(glyphs)
		self.unlink = unlink

	def _perform(self, font: font) -> None:
		target = self.target.get(font)
		font.selection.select('space')
		font.copy()
		font.selection.select(target)
		font.paste()
		match self.layout:
			case MultiLayout.DIAGONAL_3:
				# TODO: calculate w and h from target (and also all the translations below)
				third = scale_from_center(600, 800, 1 / 3)
				match len(self.glyphs):
					case 1:
						a = self.glyphs[0].get(font).glyphname
						target.addReference(a, third)
					case 2:
						a, b = tuple(g.get(font).glyphname for g in self.glyphs)
						target.addReference(a, psMat.compose(third, psMat.translate(-75, 137.5)))
						target.addReference(b, psMat.compose(third, psMat.translate(75, -137.5)))
					case 3:
						a, b, c = tuple(g.get(font).glyphname for g in self.glyphs)
						target.addReference(a, psMat.compose(third, psMat.translate(-150, 275)))
						target.addReference(b,               third                             )
						target.addReference(c, psMat.compose(third, psMat.translate(150, -275)))
					case n:
						raise RuntimeError(f'MultiGlyphOp: layout = {str(MultiLayout.DIAGONAL_3)}, len(glyphs) = {n} currently not supported.')
			case MultiLayout.STACK:
				for g in self.glyphs:
					target.addReference(g.get(font).glyphname)
			case MultiLayout.COMBINING:
				if len(self.glyphs):
					target.user_decomp = ' '.join(g.get(font).glyphname for g in self.glyphs)
				target.build()
		if self.unlink:
			target.unlinkRef()

	@property
	def name(self) -> str:
		return f'multi_glyph<{str(self.layout)}: {self.target.name} <- [{";".join(g.name for g in self.glyphs)}]{" (unlink)" if self.unlink else ""}>'
