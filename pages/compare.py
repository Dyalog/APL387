from lib import html
from typing import Iterable
from collections.abc import Generator

@html.document
def common_half(*, is_new: bool, propo: bool, chars: Iterable[int]) -> Generator[html.Node | str]:
	C = html.Child

	with C('textarea', autofocus='', placeholder='Try it yourself ― type here!', spellcheck='false', id='tanew' if is_new else 'taold', oninput='taold.value=this.value' if is_new else 'tanew.value=this.value'): pass
	with C('p'): yield 'Supports every special character used by any APL implementation:'
	with C('table'):
		with C('thead'):
			with C('tr'):
				with C('th'): yield 'Class'
				with C('th'): yield 'Glyphs'
		with C('tbody'):
			for cls, gls in {
				'alphas': '⍺⍶',
				'arrows-down': '↓⍗⍖',
				'arrows-left': '←⍇⍅',
				'arrows-right': '→⍈⍆➥',
				'arrows-up': '↑⍐⍏',
				'asterisks': '*⍣⍟⋆',
				'brackets': '[]⌈⌊⌷',
				'circles': '○⍥⍟⌽⍉⊖⍜⊙⌾∅',
				'colons': ':⍠÷⌹',
				'commas': ',⍪;⍮',
				'dashes': '-+±÷⌹⌿⍀⍪⍏⍖⊢⊣',
				'dels': '∇⍒⍫⍢',
				'deltas': '∆⍙⍋⍍',
				'diamonds': '⋄⌺⍚',
				'diereses': '¨⍨⍥⍤⍣⍢⍡⍩',
				'dots': '.:,;?!⍰',
				'epsilons': '∊⍷',
				'equals': '=≠⌸⍯',
				'iotas': '⍳⍸',
				'jots': '∘⍤⍛⍝⍎⍕¤⌾⟃⟄',
				'letters': '⍺⍶∆⍙∂∊⍷⍳⍸λπ⍴ϼχ∫',
				'omegas': '⍵⍹',
				'quads': '⎕⌸⌹⌺⌻⌼⍁⍂⍃⍄⍇⍈⍌⍍⍐⍓⍯⍰',
				'shoes-down': '∪⍦',
				'shoes-left': '⊂⊆⍧⟃',
				'shoes-right': '⊃⊇⟄',
				'shoes-up': '∩⋔⍝',
				'slashes': '/⌿⍁%',
				'slashes-back': '\\⍀⍉⍂',
				'stiles': '|⌽⍒⍋∥⍭⍦⍧$',
				'tacks-down': '⌶⊤⍕⍑⍡',
				'tacks-up': '⌶⊥⍎⍊',
				'tildes': '~⍬⍭⍱⍲',
				'underscores': '_⍙⍷⍛⍸⊆⊇⍊⍜⍶⍹⍮⍚⍘',
				'wedges-down': '∨⍱⍌',
				'wedges-left': '&lt;≤⍃ᑈ',
				'wedges-right': '&gt;≥⍄⍩ᐵ',
				'wedges-up': '∧⍲⍓',
			}.items():
				with C('tr'):
					with C('td'): yield cls
					with C('td'): yield gls
	with C('p'): yield 'Vertical alignment: +-×÷*⊂∘○~←⌶⊥⊢&lt;='
	with C('p'): yield 'And many additional mathematical, typographical, pictogram symbols:'
	with C('blockquote'): yield '''
		¦‖¬°∓µ·∵¼½¾↔↕∉≉≣⊖⊕⊖⊗⊘⊝⊛⊻⊼⊽⋔⌈⌉⌊⌋<br>
		`´¡¿‼‽¢£¤¥ © ® ºª«»‘’‚‛“”„‟§¶<br>
		♔♕♖♗♘♙♚♛♜♝♞♟♠♡♢♣♤♥♦♧♀♂
	'''
	if not propo:
		with C('p'): yield 'Single and double line drawing characters, and blocks and shades:'
		with C('blockquote', style='line-height: 1.15;'): yield '''
			┌─┬┐ ╔═╦╗ ▁▂▃▄▅▆▇█<br>
			│ ││ ║ ║║ █▉▊▋▌▍▎▏<br>
			├─┼┤ ╠═╬╣ ▌▀▄▐<br>
			└─┴┘ ╚═╩╝ ░▒▓
		'''
	with C('p'): yield 'Includes both uppercase and lowercase underscored and double-struck alphabets, plus superscript and subscript digits:'
	with C('blockquote'): yield '''
		ⒶⒷⒸⒹⒺⒻⒼⒽⒾⒿⓀⓁⓂⓃⓄⓅⓆⓇⓈⓉⓊⓋⓌⓍⓎⓏ<br>
		ⓐⓑⓒⓓⓔⓕⓖⓗⓘⓙⓚⓛⓜⓝⓞⓟⓠⓡⓢⓣⓤⓥⓦⓧⓨⓩ<br>
		𝔸𝔹ℂ𝔻𝔼𝔽𝔾ℍ𝕀𝕁𝕂𝕃𝕄ℕ𝕆ℙℚℝ𝕊𝕋𝕌𝕍𝕎𝕏𝕐ℤ<br>
		𝕒𝕓𝕔𝕕𝕖𝕗𝕘𝕙𝕚𝕛𝕜𝕝𝕞𝕟𝕠𝕡𝕢𝕣𝕤𝕥𝕦𝕧𝕨𝕩𝕪𝕫<br>
		𝟘𝟙𝟚𝟛𝟜𝟝𝟞𝟟𝟠𝟡 ⁰¹²³⁴⁵⁶⁷⁸⁹ ₀₁₂₃₄₅₆₇₈₉
	'''
	with C('p'): yield 'Extensive set of accented Latin letters:'
	with C('blockquote', style='word-break: break-all;'): yield 'ÀÁÂÃÄÅÆÇÈÉÊËÌÍÎÏÐÑÒÓÔÕÖ×ØÙÚÛÜÝÞßàáâãäåæçèéêëìíîïðñòóôõö÷øùúûüýþÿĆćĈĉĊċĖėĠġĢģĤĥĨĩİıĴĵĶķĹĺĻļŃńŅņŔŕŖŗŚśŜŝŨũŴŵŶŷŸŹźŻżƒǴǵǸǹǼǽǾǿȨȩȮȯ'
	with C('p'): yield 'Full support for Greek:'
	with C('blockquote', style='word-break: break-all;'): yield 'Ά·ΈΉΊΌΎΏΐΑΒΓΔΕΖΗΘΙΚΛΜΝΞΟΠΡΣΤΥΦΧΨΩΪΫάέήίΰαβγδεζηθικλμνξοπρςστυφχψωϊϋόύώϕϖϜϝϲϳϴϵ϶ϷϸϹϼϽϾϿ'
	with C('p'): yield 'And Cyrillic:'
	with C('blockquote', style='word-break: break-all;'): yield 'ЀЁЂЃЄЅІЇЈЌЍЎЏАБВГДЕЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯабвгдежзийклмнопрстуфхцчшщъыьэюяѐёѓєѕіїјў'
	with C('p'): yield 'Sample APL code:'
	with C('blockquote', style='line-height: 1;'):
		with C('pre', style='font-family: inherit;'):
			if not propo: yield '''
w←⊃(⊃0⍴⍵){                           ⍝┌┌─2─┐       monadic; use ↓
(e a)←|⍺                         ⍝├ 0 0 1 1 1  dyadic; use /
T←⌽⍣(0&gt;⊃⌽⍺)                      ⍝└──→⍺⍺←─────┐
Pad←⍵⍵⍉(T⊣)⍪⍵⍪(T⊢)               ⍝ ┌⍺┐  ⌺     │
need←(1+e),1↓⍴⍵                  ⍝ ┌─────⍵⍵──┐┘
a=0:(1↓need⍴0↑⍵)Pad(1↓need⍴0↑⊢⍵) ⍝  0 0│1 2 3 4 5│0 0  Zero
a=1:(1↓need⍴1↑⍵)Pad(1↓need⍴1↑⊖⍵) ⍝  1 1│1 2 3 4 5│5 5  Replicate
a=2:(⊖¯1↓need⍴⊢⍵)Pad(¯1↓need⍴⊖⍵) ⍝  2 1│1 2 3 4 5│5 4  Reverse
a=3:(⊖⊢1↓need⍴⊢⍵)Pad(⊢1↓need⍴⊖⍵) ⍝  3 2│1 2 3 4 5│4 3  Mirror
a=4:(⊖¯1↓need⍴⊖⍵)Pad(¯1↓need⍴⊢⍵) ⍝  4 5│1 2 3 4 5│1 2  Wrap
}(¯1⌽⍳≢⍴⍵)/(⌽extra,¨⍺⊣0),⊂⍵          ⍝     └────⍵────┘
				'''.strip()
			else: yield '''
w←⊃(⊃0⍴⍵){
(e a)←|⍺
T←⌽⍣(0&gt;⊃⌽⍺)
Pad←⍵⍵⍉(T⊣)⍪⍵⍪(T⊢)
need←(1+e),1↓⍴⍵
a=0:(1↓need⍴0↑⍵)Pad(1↓need⍴0↑⊢⍵)
a=1:(1↓need⍴1↑⍵)Pad(1↓need⍴1↑⊖⍵)
a=2:(⊖¯1↓need⍴⊢⍵)Pad(¯1↓need⍴⊖⍵)
a=3:(⊖⊢1↓need⍴⊢⍵)Pad(⊢1↓need⍴⊖⍵)
a=4:(⊖¯1↓need⍴⊖⍵)Pad(¯1↓need⍴⊢⍵)
}(¯1⌽⍳≢⍴⍵)/(⌽extra,¨⍺⊣0),⊂⍵
				'''.strip()
	with C('p'): yield 'Sample text:'
	with C('blockquote'): yield 'APL (named after the book A Programming Language) is a programming language developed in the 1960s by Kenneth E. Iverson. Its central datatype is the multidimensional array. It uses a large range of special graphic symbols to represent most functions and operators, leading to very concise code. It has been an important influence on the development of concept modeling, spreadsheets, functional programming, and computer math packages. It has also inspired several other programming languages.'
	with C('p'): yield 'All supported characters'
	with C('pre'):
		for idx, ch in enumerate(chars):
			if idx != 0 and idx % 16 == 0: yield '\n'
			yield f'&#{ch};'

@html.document
def compare(*, old: str, new: str, propo: bool, features: dict[str, str], chars: Iterable[int]) -> Generator[html.Node | str]:
	C = html.Child
	S = html.Self

	with C('html', lang='en'):
		with C('head'):
			yield S('meta', charset='utf-8')
			with C('title'): yield f'{new} Comparison'
			with C('style'): yield f'''
@font-face {'{'}font-family: '{new}';src: url('{new}.ttf');{'}'}
@font-face {'{'}font-family: '{old}';src: url('{old}.ttf');{'}'}
#{old}{'{'}font-family:{old}!important{'}'}
#{new}{'{'}font-family:{new}!important{'}'}
			''' + '''
* {
  font-weight: unset;
  font-feature-settings: inherit;
}

body {
  font-size: 200%;
  line-height: 1.2;
  margin:0;
}
blockquote {
  -webkit-hyphens: auto;
  -ms-hyphens: auto;
  hyphens: auto;
  font-size: 125%;
  word-break: break-all;
}
pre{font-family:inherit}
textarea {
  width: 100%;
  resize: vertical;
  min-height: 4em;
  font-size: inherit;
  font-family: inherit;
  font-size:inherit;
}
table{font-size:inherit}
section{width:49vw;overflow:hidden;display:inline-block;top:0;vertical-align:top}
			'''
		with C('body'):
			for feature, feature_name in features.items():
				with C('div'):
					yield S('input', id=feature, type='checkbox', name=feature, value=feature)
					with C('label', for_=feature): yield f'{feature} ({feature_name})'
			yield S('br')
			with C('a', href='./chars'): yield 'compare characters individually'
			with C('div'):
				with C('section', id=old):
					with C('h2'): yield f'{old} Unicode'
					yield common_half(is_new=False, propo=propo, chars=chars)
				with C('section', id=new):
					with C('h2'): yield f'{new} Unicode'
					yield common_half(is_new=True, propo=propo, chars=chars)
			with C('script', src='features.js', data_base=new): pass
			