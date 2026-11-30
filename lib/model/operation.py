from abc import ABC, abstractmethod
from collections.abc import Generator
from contextlib import AbstractContextManager, nullcontext
from typing import Any, Callable, Generic, Iterable, ParamSpec, TypeVar, final
from fontforge import font # type: ignore
import fontforge # type: ignore

R = TypeVar('R', covariant=True)
S = TypeVar('S', covariant=True)
T = TypeVar('T', covariant=True)
P = ParamSpec('P')

_counter = 0

def count() -> int:
	global _counter
	_counter += 1
	return _counter

class Operation(ABC, Generic[R]):
	called: bool

	def __init__(self) -> None:
		super().__init__()
		self.called = False

	@final
	def perform(self, font: font) -> R:
		self.called = True
		return self._perform(font)

	def __del__(self):
		if not self.called: 
			raise RuntimeError(f'Operation {self.name} was never called.')

	@abstractmethod
	def _perform(self, font: font) -> R: pass

	@property
	@abstractmethod
	def name(self) -> str: pass

	@final
	@staticmethod
	def pure(value: T) -> 'Operation[T]':
		return Pure(value)

	@final
	def bind(self, func: Callable[[R], 'Operation[S]']) -> 'Operation[S]':
		return Bind(self, func)
	
	@final
	def map(self, func: Callable[[R], S]) -> 'Operation[S]':
		return self.bind(lambda r: Operation.pure(func(r)))

	@final
	def void(self) -> 'Operation[None]':
		return self.map(lambda _: None)

	@final
	def and_then(self, next: 'Operation[S]') -> 'Operation[S]':
		return self.bind(lambda _: next)

	@final
	@staticmethod
	def sequence(*ops: 'Operation[Any]') -> 'Operation[None]':
		return Ops(op.void() for op in ops)

	@final
	@staticmethod
	def run(font: font, op: 'Operation[T]') -> T:
		return op.perform(font)

	@final
	@staticmethod
	def with_(manager: Callable[[], AbstractContextManager[S]], func: Callable[[S], 'Operation[T]']) -> 'Operation[T]':
		return With(manager, func)

	@final
	@staticmethod
	def delay(func: Callable[[], 'Operation[T]']) -> 'Operation[T]':
		return With(nullcontext, lambda _: func())

	@final
	@staticmethod
	def annotation(func: Callable[P, Generator['Operation[Any]', Any, T]]) -> Callable[P, 'Operation[T]']:
		def wrapper(*args: P.args, **kwargs: P.kwargs) -> 'Operation[T]':
			return Generated(lambda: func(*args, **kwargs), func.__name__)
		return wrapper

Op = Generator[Operation[Any], Any, R]
Op_ = Op[None]

@final
class Generated(Operation[R], Generic[R]):
	make: Callable[[], Generator[Operation[Any], Any, R]]
	func_name: str

	def __init__(self, make: Callable[[], Generator[Operation[Any], Any, R]], func_name: str) -> None:
		super().__init__()
		self.make = make
		self.func_name = func_name

	def _perform(self, font: fontforge.font) -> R:
		gen = self.make()
		try:
			operation = next(gen)
			while True:
				try:
					result = operation.perform(font)
				except BaseException as ex:
					operation = gen.throw(ex)
				else:
					operation = gen.send(result)
		except StopIteration as e:
			return e.value
		except BaseException:
			gen.close()
			raise

	@property
	def name(self) -> str:
		return f'generated<{self.func_name}>'

@final
class Pure(Operation[R], Generic[R]):
	value: R

	def __init__(self, value: R) -> None:
		super().__init__()
		self.value = value

	def _perform(self, font: font) -> R:
		return self.value

	@property
	def name(self) -> str:
		return f'pure<{self.value}>'

@final
class Bind(Operation[S], Generic[R, S]):
	op: Operation[R]
	func: Callable[[R], Operation[S]]

	def __init__(self, op: Operation[R], func: Callable[[R], Operation[S]]) -> None:
		super().__init__()
		self.op = op
		self.func = func

	def _perform(self, font: font) -> S:
		first = self.op.perform(font)
		then = self.func(first)
		return then.perform(font)

	@property
	def name(self) -> str:
		return f'bind<{self.op.name},{self.func}>'

@final
class Ops(Operation[None]):
	ops: Iterable[Operation[None]]

	def __init__(self, ops: Iterable[Operation[None]]) -> None:
		super().__init__()
		self.ops = ops

	def _perform(self, font: font) -> None:
		for op in self.ops: op.perform(font)

	@property
	def name(self) -> str:
		return f'ops<{",".join(op.name for op in self.ops)}>'

@final
class With(Operation[R], Generic[T, R]):
	manager: Callable[[], AbstractContextManager[T]]
	func: Callable[[T], Operation[R]]

	def __init__(self, manager: Callable[[], AbstractContextManager[T]], func: Callable[[T], Operation[R]]) -> None:
		super().__init__()
		self.manager = manager
		self.func = func

	def _perform(self, font: font) -> R:
		with self.manager() as obj:
			return self.func(obj).perform(font)

	@property
	def name(self) -> str:
		return 'with<?>'
