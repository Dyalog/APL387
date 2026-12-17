from ..model.operation import Operation, count
from ..model.glyph import swap
from typing import Callable, Generic, Iterable, TypeVar, final
from tempfile import mkdtemp
from os import path
from itertools import chain, combinations
from fontforge import font, glyph # type: ignore
import fontforge # type: ignore

R = TypeVar('R')

def powerset(iterable: Iterable[R]) -> Iterable[Iterable[R]]:
	iterable = list(iterable)
	return chain.from_iterable(combinations(iterable, r) for r in range(len(iterable) + 1))

@final
class BakedOp(Operation[dict[tuple[str, ...], R]], Generic[R]):
	"""
	The `child` is executed once per subset of the set of all GSUB features in the font that pass the `filter`, each with an independent copy of the font where the features have been baked.
	"""
	child: Callable[[list[str]], Operation[R]]
	filter: Callable[[str], bool]

	def __init__(self, child: Callable[[list[str]], Operation[R]], filter: Callable[[str], bool]) -> None:
		super().__init__()
		self.child = child
		self.filter = filter

	@staticmethod
	def _bake(font: font, lookup: str) -> None:
		for subtable in font.getLookupSubtables(lookup):
			to_swap: list[tuple[glyph, glyph]] = []
			for gl in font.glyphs():
				lookups = gl.getPosSub(subtable)
				if len(lookups) == 0: continue
				elif len(lookups) == 1:
					to_swap.append((gl, font.createMappedChar(lookups[0][2])))
				else:
					raise RuntimeError(f'Glyph {gl.glyphname} has more than one lookup, I don\'t know what to do.')
			for a, b in to_swap:
				swap(a, b)

	def _perform(self, font: font) -> dict[tuple[str, ...], R]:
		dir = mkdtemp()
		original_path = path.join(dir, f'{count()}---original.sfd')
		results: dict[tuple[str, ...], R] = {}
		for lookups in powerset(lookup for lookup in font.gsub_lookups if len(font.getLookupInfo(lookup)[2]) and self.filter(font.getLookupInfo(lookup)[2][0][0])):
			lookups = list(lookups)
			subset = [font.getLookupInfo(lookup)[2][0][0] for lookup in lookups]
			baked_path = path.join(dir, f'{count()}---{"-".join(subset)}.sfd')
			font.save(baked_path)
			font.save(original_path)
			baked = fontforge.open(baked_path)
			for lookup in lookups: BakedOp._bake(baked, lookup)
			results[tuple(subset)] = self.child(subset).perform(baked)
			baked.close()
		return results

	@property
	def name(self) -> str:
		return f'baked<?>'
