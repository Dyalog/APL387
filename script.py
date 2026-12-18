from lib import *
import pages
import sys
import csv
import os
import json
import fontforge # type: ignore

path = sys.argv[1]
commit = sys.argv[2]

try:
	os.mkdir(f'{path}/output')
except:
	pass

apl387 = fontforge.open(f'{path}/APL387.ufo2')

apl387.version = commit
apl387.os2_version = 2

FEATURES = {
	'ss01': 'Dotless zeros',
	'ss02': 'Centered tilde in ⍱⍲⍫',
	'cv01': 'Diaeresis and dot composition in ∵∴',
}

control_pictures = {
	0x2400: 'NUL',
	0x2401: 'SOH',
	0x2402: 'STX',
	0x2403: 'ETX',
	0x2404: 'EOT',
	0x2405: 'ENQ',
	0x2406: 'ACK',
	0x2407: 'BEL',
	0x2408: 'BS',
	0x2409: 'HT',
	0x240a: 'LF',
	0x240b: 'VT',
	0x240c: 'FF',
	0x240d: 'CR',
	0x240e: 'SO',
	0x240f: 'SI',
	0x2410: 'DLE',
	0x2411: 'DC1',
	0x2412: 'DC2',
	0x2413: 'DC3',
	0x2414: 'DC4',
	0x2415: 'NAK',
	0x2416: 'SYN',
	0x2417: 'ETB',
	0x2418: 'CAN',
	0x2419: 'EM',
	0x241a: 'SUB',
	0x241b: 'ESC',
	0x241c: 'FS',
	0x241d: 'GS',
	0x241e: 'RS',
	0x241f: 'US',
	0x2420: 'SP',
	0x2421: 'DEL',
	0x2424: 'NL',
}

def is_math_component(name: str) -> bool:
	return ( name.endswith('.bottom')
				or name.endswith('.top')
				or name.endswith('.left')
				or name.endswith('.right')
				or name.endswith('.extender')
	)

def no_bearing(name: str, codepoint: int) -> bool:
	return ( name.startswith('part_')         # ignore parts
				or is_math_component(name)          # ignore math components
				or 0x2500 <= codepoint <= 0x259f    # ignore box drawing and related
				or 0x1fb00 <= codepoint <= 0x1fbff
				or 0x1ccc0 <= codepoint <= 0x1cebf
				or 0x2800 <= codepoint <= 0x28ff    # ignore braille
	)

@operation
def export_one(name: str, subset: list[str]) -> Op_:
	yield names(
		family_name=name,
		font_name=f'{name}{"".join(subset)}' if len(subset) else f'{name}',
		full_name=f'{name} Unicode {" ".join(subset)}' if len(subset) else f'{name} Unicode',
		sfnt_names={
			'Copyright': 'Public Domain',
			'Designer': 'Adám Brudzewsky',
			'Family': name,
			'SubFamily': 'Book',
			'Preferred Family': f'{name} Unicode {" ".join(subset)}' if len(subset) else f'{name} Unicode',
			'Preferred Styles': 'Regular',
		}
	)
	yield unlink()
	yield optical_bounds()
	file_name = f'{name}-{"-".join(subset)}' if len(subset) else name
	yield export(f'{path}/output/{file_name}')

@operation
def common_late() -> Op_:
	with open(f'{path}/compositions.tsv') as file:
		reader = csv.reader(file, delimiter='\t')
		for line in reader:
			if line[0] == '#': continue
			codepoint = int(line[0], base=16)
			yield multi_glyph(MultiLayout.COMBINING, glyph.ByCodepoint(codepoint), [])

@operation
def monospace() -> Op_:
	yield delete(lambda gl: is_math_component(gl.glyphname))
	yield common_late()

	with open(f'{path}/output/index.html', 'w', encoding='utf-8') as file:
		file.write(pages.index(old='APL385', new='APL387', propo=False, compare_name='compare', features=FEATURES))
	
	with open(f'{path}/output/compare.html', 'w', encoding='utf-8') as file:
		chars = sorted(gl.unicode for gl in (yield query.glyphs()) if gl.unicode != -1)
		file.write(pages.compare(old='APL385', new='APL387', propo=False, features=FEATURES, chars=chars))
	
	with open(f'{path}/output/chars.html', 'w', encoding='utf-8') as file:
		chars = sorted(gl.unicode for gl in (yield query.glyphs()) if gl.unicode != -1)
		file.write(pages.chars(old='APL385', new='APL387', chars=chars))

	yield baked(lambda subset: export_one('APL387', subset), lambda fea: fea.startswith('ss') or fea.startswith('cv'))

@operation
def proportional() -> Op_:
	yield swap(lambda gl: glyph.ByName(gl.glyphname.removesuffix('.propo')) if gl.glyphname.endswith('.propo') else None)
	
	yield bearings(50, 50, lambda g: not no_bearing(g.glyphname, g.unicode))
	yield bearings(200, None, lambda g: g.unicode in [0x20, 0xa0])

	yield math_anchors(lambda nam, ty, _x, _y: nam == 'Top' or (nam == 'Bottom' and ty == 'mark'), lambda _: True)

	with open(f'{path}/kerning.tsv') as file:
		reader = csv.reader(file, delimiter='\t')
		yield kerning((glyph.ByCodepoint(ord(line[0])), glyph.ByCodepoint(ord(line[1])), int(line[2])) for line in reader)

	with open(f'{path}/math.json', 'rb') as file:
		data = json.load(file)
		yield math(
			((k, int(v)) for k, v in data['properties'].items()),
			((glyph.ByName(k), ((glyph.ByName(g), x, s, e, a) for g, x, s, e, a in v)) for k, v in data['vconstruct'].items()),
			((glyph.ByName(k), ((glyph.ByName(g), x, s, e, a) for g, x, s, e, a in v)) for k, v in data['hconstruct'].items()),
		)

	yield common_late()

	with open(f'{path}/output/335.html', 'w', encoding='utf-8') as file:
		file.write(pages.index(old='APL333', new='APL335', propo=True, compare_name='compare335', features=FEATURES))
	
	with open(f'{path}/output/compare335.html', 'w', encoding='utf-8') as file:
		chars = sorted(gl.unicode for gl in (yield query.glyphs()) if gl.unicode != -1)
		file.write(pages.compare(old='APL333', new='APL335', propo=True, features=FEATURES, chars=chars))

	yield baked(lambda subset: export_one('APL335', subset), lambda fea: fea.startswith('ss') or fea.startswith('cv'))

@operation
def main() -> Op_:
	for braille_index in range(0x100):
		parts: list[Glyph] = []
		for bit_idx, bit in enumerate([ch == '1' for ch in bin(braille_index)[2:].rjust(8, '0')][::-1]):
			if bit: parts.append(glyph.ByName(f'part_braille_dot_{bit_idx + 1}'))
		yield multi_glyph(MultiLayout.STACK, glyph.ByCodepoint(0x2800 + braille_index), parts)

	for cp, letters in control_pictures.items():
		yield multi_glyph(MultiLayout.DIAGONAL_3, glyph.ByCodepoint(cp), (glyph.ByCodepoint(ord(ch)) for ch in letters))

	yield fork(monospace(), proportional())

Operation.run(apl387, main())
