from lib import html
from typing import Iterable
from collections.abc import Generator

@html.document
def chars(*, old: str, new: str, chars: Iterable[int]) -> Generator[html.Node | str]:
	C = html.Child
	S = html.Self

	with C('html', lang='en'):
		with C('head'):
			yield S('meta', charset='utf-8')
			with C('title'): yield f'Characters - {old} vs new {new}'
			yield S('link', rel='shortcut icon', href='favicon.ico')
			with C('style'): yield '''
@font-face {font-family: 'APL385';src: url('APL385.ttf');}
@font-face {font-family: 'APL387';src: url('APL387.ttf');}
td{text-align:center;font-size:200}
td:first-child{font-family:APL385}
td:last-child{font-family:APL387}
span{white-space:pre}
			'''
		with C('body', onload='w=document.querySelector`span`.offsetWidth;document.querySelectorAll`span`.forEach(e=>e.style.opacity=0.2**(e.offsetWidth!=w))'):
			with C('table'):
				with C('tr'):
					with C('th'): yield old
					with C('th'): yield new
				for ch in chars:
					with C('tr'):
						with C('td'):
							with C('span'): yield f'&#{ch};'
						with C('td'):
							with C('span'): yield f'&#{ch};'
