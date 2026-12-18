from .model.operation import Operation, Op, Op_
from .model.glyph import Glyph
from .model import glyph
from .operations.anchors import AnchorType, MathAnchorsOp
from .operations.baked import BakedOp
from .operations.bearings import BearingsOp
from .operations.delete import DeleteOp
from .operations.export import ExportOp
from .operations.fork import ForkOp
from .operations.kerning import KerningOp
from .operations.math import MathOp
from .operations.multi_glyph import MultiLayout, MultiGlyphOp
from .operations.names import NamesOp
from .operations.optical_bounds import OpticalBoundsOp
from .operations.swap import SwapOp
from .operations.unlink import UnlinkOp
from .operations import query
from . import html
from typing import Any, Callable, Generator, Iterable, Optional, ParamSpec, TypeVar

import fontforge # type: ignore

R = TypeVar('R')
P = ParamSpec('P')

__all__ = [
	'operation',
	'delay',
	'pure',
	
	'baked',
	'bearings',
	'delete',
	'export',
	'fork',
	'kerning',
	'math',
	'math_anchors',
	'multi_glyph',
	'names',
	'optical_bounds',
	'swap',
	'unlink',

	'AnchorType',
	'MultiLayout',
	'Operation',
	'Op',
	'Op_',
	'Glyph',

	'glyph',
	'query',
	'html',
]

def operation(func: Callable[P, Generator[Operation[Any], Any, R]]) -> Callable[P, Operation[R]]:
	return Operation.annotation(func)

delay = Operation.delay

pure = Operation.pure

def baked(child: Callable[[list[str]], Operation[R]], filter: Callable[[str], bool]) -> BakedOp[R]:
	return BakedOp(child, filter)

def bearings(left: Optional[int], right: Optional[int], filter: Callable[[fontforge.glyph], bool]) -> BearingsOp:
	return BearingsOp(left, right, filter)

def delete(filter: Callable[[fontforge.glyph], bool]) -> DeleteOp:
	return DeleteOp(filter)

def export(file_path: str, extensions: list[str] | None = None) -> ExportOp:
	if extensions is not None:
		return ExportOp(file_path, extensions)
	else:
		return ExportOp(file_path)

def fork(*children: Operation[R]) -> ForkOp[R]:
	return ForkOp(*children)

def kerning(pairs: Iterable[tuple[Glyph, Glyph, int]]) -> KerningOp:
	return KerningOp(pairs)

def math(properties: Iterable[tuple[str, int]], vconstruct: Iterable[tuple[Glyph, Iterable[tuple[Glyph, bool, int, int, int]]]], hconstruct: Iterable[tuple[Glyph, Iterable[tuple[Glyph, bool, int, int, int]]]]) -> MathOp:
	return MathOp(properties, vconstruct, hconstruct)

def math_anchors(is_anchor: Callable[[str, AnchorType, float, float], bool], filter: Callable[[fontforge.glyph], bool]) -> MathAnchorsOp:
	return MathAnchorsOp(is_anchor, filter)

def multi_glyph(layout: MultiLayout, target: Glyph, glyphs: Iterable[Glyph], unlink: bool = False) -> MultiGlyphOp:
	return MultiGlyphOp(layout, target, glyphs, unlink=unlink)

def names(
	*,
	family_name: Optional[str] = None,
	font_name: Optional[str] = None,
	full_name: Optional[str] = None,
	sfnt_names: Optional[dict[str, str]] = None,
) -> NamesOp:
	return NamesOp(family_name=family_name, font_name=font_name, full_name=full_name, sfnt_names=sfnt_names)

def optical_bounds() -> OpticalBoundsOp:
	return OpticalBoundsOp()

def swap(find: Callable[[fontforge.glyph], Optional[Glyph]]) -> SwapOp:
	return SwapOp(find)

def unlink() -> UnlinkOp:
	return UnlinkOp()
