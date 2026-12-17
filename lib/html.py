"""
Crude HTML generation.
"""

from abc import ABC, abstractmethod
from collections.abc import Generator
from contextlib import AbstractContextManager
from contextvars import ContextVar, Token
from types import TracebackType
from typing import Callable, ParamSpec, final

P = ParamSpec('P')

into: ContextVar[list['Node']] = ContextVar('html-put-into')

def illegal_attr(attr: str) -> str:
	if attr == 'class_': return 'class'
	if attr == 'for_': return 'for'
	if attr.startswith('data_'): return attr.replace('data_', 'data-', 1)
	return attr

class Node(ABC):
	@abstractmethod
	def into(self) -> str: pass

@final
class Self(Node):
	tag: str
	attrs: dict[str, str]

	def __init__(self, tag: str, /, **attrs: str) -> None:
		self.tag = tag
		self.attrs = dict(attrs)

	def into(self) -> str:
		result = f'<{self.tag} '
		for k, v in self.attrs.items():
			result += f'{illegal_attr(k)}="{v}" '
		result += '>'
		return result

@final
class Child(Node, AbstractContextManager[None]):
	tag: str
	attrs: dict[str, str]
	children: list[Node]
	_tok: Token[list[Node]]

	def __init__(self, tag: str, /, **attrs: str) -> None:
		self.tag = tag
		self.attrs = dict(attrs)
		self.children = []

	def __enter__(self) -> None:
		self._tok = into.set(self.children)
		return None

	def __exit__(self, exc_type: type[BaseException] | None, exc_value: BaseException | None, traceback: TracebackType | None) -> bool | None:
		into.reset(self._tok)
		into.get().append(self)
		return None

	def into(self) -> str:
		result = f'<{self.tag} '
		for k, v in self.attrs.items():
			result += f'{illegal_attr(k)}="{v}" '
		result += '>'
		for child in self.children:
			result += child.into()
		result += f'</{self.tag}>'
		return result

@final
class Text(Node):
	text: str

	def __init__(self, text: str) -> None:
		self.text = text

	def into(self) -> str:
		return self.text

def document(func: Callable[P, Generator[Node | str]]) -> Callable[P, str]:
	def inner(*args: P.args, **kwargs: P.kwargs) -> str:
		top: list[Node] = []
		tok = into.set(top)
		for x in func(*args, **kwargs):
			into.get().append(Text(x) if isinstance(x, str) else x)
		into.reset(tok)
		return ''.join(t.into() for t in top)
	return inner
