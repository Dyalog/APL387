from ..model.operation import Operation, count
from typing import Iterable, TypeVar, final
from tempfile import mkdtemp
from os import path
from fontforge import font # type: ignore
import fontforge # type: ignore

R = TypeVar('R')

@final
class ForkOp(Operation[Iterable[R]]): # Really, we would want `ForkOp[*R](Operation[tuple[*R]])`, but then `children` can't be typed in any way other than `Operation[Any]` which is a bad idea.
	"""
	Each of the `children` is executed on an independent copy of the font.
	"""
	children: list[Operation[R]]

	def __init__(self, *children: Operation[R]) -> None:
		super().__init__()
		self.children = list(children)

	def _perform(self, font: font) -> Iterable[R]:
		dir = mkdtemp()
		original_path = path.join(dir, f'{count()}---original.sfd')
		results: list[R] = []
		for i, child in enumerate(self.children):
			child_path = path.join(dir, f'{count()}---child-{i}.sfd')
			font.save(child_path)
			# we don't care about where this is saved, just that child-{i}.sfd isn't treated as the current font anymore so opening it is allowed
			font.save(original_path)
			f = fontforge.open(child_path)
			results.append(child.perform(f))
			f.close()
		return results

	@property
	def name(self) -> str:
		return f'fork<{len(self.children)} children>'
