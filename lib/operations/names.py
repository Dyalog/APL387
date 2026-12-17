from ..model.operation import Operation
from typing import Optional, final
from fontforge import font # type: ignore

@final
class NamesOp(Operation[None]):
	"""
	The font is exported to path `font_path` with each of the `extensions`.
	"""
	family_name: Optional[str]
	font_name: Optional[str]
	full_name: Optional[str]
	sfnt_names: Optional[dict[str, str]]

	def __init__(
		self,
		*,
		family_name: Optional[str] = None,
		font_name: Optional[str] = None,
		full_name: Optional[str] = None,
		sfnt_names: Optional[dict[str, str]] = None,
	) -> None:
		super().__init__()
		self.family_name = family_name
		self.font_name = font_name
		self.full_name = full_name
		self.sfnt_names = sfnt_names

	def _perform(self, font: font) -> None:
		if self.family_name: font.familyname = self.family_name
		if self.font_name: font.fontname = self.font_name
		if self.full_name: font.fullname = self.full_name
		if self.sfnt_names: font.sfnt_names = tuple(('English (US)', k, v) for k, v in self.sfnt_names.items())

	@property
	def name(self) -> str:
		return f'names<...>'

