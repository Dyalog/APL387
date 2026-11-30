from lib import html
from collections.abc import Generator

@html.document
def index(*, old: str, new: str, propo: bool, compare_name: str, features: dict[str, str]) -> Generator[html.Node | str]:
	C = html.Child
	S = html.Self

	with C('html', lang='en'):
		with C('head'):
			yield S('meta', charset='utf-8')
			with C('title'): yield f'{new} - A New {old}'
			yield S('link', rel='shortcut icon', href='favicon.ico')
			yield S('link', rel='stylesheet', href='index.css')
		with C('body'):
			with C('div', class_='c'):
				yield S('input', id=new, class_='x', type='radio', name='f', value=new, checked='')
				with C('label', class_='x', for_=new): yield f'{new}.ttf'
				
				yield S('input', id=old, class_='x', type='radio', name='f', value=old)
				with C('label', class_='x', for_=old): yield f'{old}.ttf'

				yield S('br')

				for feature, feature_name in features.items():
					with C('div'):
						yield S('input', id=feature, type='checkbox', name=feature, value=feature)
						with C('label', for_=feature): yield f'{feature} ({feature_name})'
			with C('h1'):
				yield f'{new} Unicode'
				with C('sup'):
					yield ' '
					with C('a', href=f'{new}.ttf'): yield 'download'
					yield ' '
					with C('a', href='', id='wb'): yield 'download with baked features'
					yield ' '
				with C('span'):
					with C('sup'):
						with C('a', href=f'./{compare_name}'): yield f'side by side with {old}'
					yield ' '
					with C('sup'):
						with C('a', href='https://github.com/dyalog/APL387'): yield 'source'
			with C('p'):
				yield 'A redrawn and extended version of Adrian Smith\'s classic '
				with C('a', href='https://apl385.com/fonts/index.htm'): yield old
				yield ' font with clean rounded look.'
			with C('p'):
				with C('a', href='.'): yield 'APL387 (monospace)'
				yield ' '
				with C('a', href='./335'): yield 'APL335 (proportional)'
			with C('blockquote'):
				with C('textarea', autofocus='', placeholder='Try it yourself ― type here!', spellcheck='false'): pass
			with C('p'):
				yield 'We want to rename this font and its sibling to have a catchier and easier name, and we want your input. In the first phase, which ends Dec 31, we\'re looking for suggestions on names; later the second phase will have you vote between all suggestions we received. The '
				with C('a', href='https://forms.gle/SRtE3D4wKVwdVPZk9'):
					with C('strong'): yield 'form for the first phase'
				yield ' contains more information about exactly what we\'re looking for.'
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
		with C('script', src='features.js', data_base=new): pass