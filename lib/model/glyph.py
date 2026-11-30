from abc import ABC, abstractmethod
from typing import final
from fontforge import font, glyph # type: ignore

class Glyph(ABC):
	@abstractmethod
	def get(self, font: font) -> glyph: pass

	@property
	@abstractmethod
	def name(self) -> str: pass

@final
class ByName(Glyph):
	nam: str

	def __init__(self, nam: str) -> None:
		super().__init__()
		self.nam = nam

	def get(self, font: font) -> glyph:
		return font.createMappedChar(self.nam)

	@property
	def name(self) -> str:
		return f'[by name: {self.nam}]'

@final
class ByCodepoint(Glyph):
	codepoint: int

	def __init__(self, codepoint: int) -> None:
		super().__init__()
		self.codepoint = codepoint

	def get(self, font: font) -> glyph:
		return font.createChar(self.codepoint)

	@property
	def name(self) -> str:
		return f'[by codepoint: U+{self.codepoint:04x}]'

def swap(a: glyph, b: glyph) -> None:
	font = a.font
	temp = font.createChar(-1, 'swapTemp')
	font.selection.select(a)
	font.copy()
	font.selection.select(temp)
	font.paste()
	font.selection.select(b)
	font.copy()
	font.selection.select(a)
	font.paste()
	font.selection.select(temp)
	font.copy()
	font.selection.select(b)
	font.paste()
	temp.clear()
