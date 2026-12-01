from ..model.operation import Operation
from typing import final
from fontforge import font # type: ignore

@final
class UnlinkOp(Operation[None]):
	"""
	All references in each glyph are unlinked.
	"""

	def _perform(self, font: font) -> None:
		font.selection.all()
		font.unlinkReferences()

	@property
	def name(self) -> str:
		return 'unlink'
