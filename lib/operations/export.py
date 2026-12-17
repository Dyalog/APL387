from ..model.operation import Operation
from typing import final
from fontforge import font # type: ignore

DEFAULT_EXTENSIONS = [
  'ttf',
  'otf',
  'woff',
  'woff2',
  'svg',
  'sfd',
]

@final
class ExportOp(Operation[None]):
	"""
	The font is exported to path `font_path` with each of the `extensions`.
	"""
	font_path: str
	extensions: list[str]

	def __init__(self, font_path: str, extensions: list[str] = DEFAULT_EXTENSIONS) -> None:
		super().__init__()
		self.font_path = font_path
		self.extensions = extensions

	def _perform(self, font: font) -> None:
		for ext in self.extensions:
			font.generate(f'{self.font_path}.{ext}')

	@property
	def name(self) -> str:
		return f'export<{self.font_path},{";".join(self.extensions)}>'

