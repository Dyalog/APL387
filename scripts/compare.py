import sys
import os
import shutil
from os import path
from PIL import Image
import numpy as np
import unicodedata
import base64
import requests
from tempfile import mkdtemp

old_dir = sys.argv[1]
new_dir = sys.argv[2]
output = sys.argv[3]
output_dir = mkdtemp()

old = set(os.listdir(old_dir))
new = set(os.listdir(new_dir))

removed = old - new
added = new - old
common = old & new
changed: set[str] = set()

for r in removed: shutil.copy(path.join(old_dir, r), path.join(output_dir, f'o_{r}'))
for a in added: shutil.copy(path.join(new_dir, a), path.join(output_dir, f'n_{a}'))

for c in common:
	oi = Image.open(path.join(old_dir, c))
	oi.load() # type: ignore
	o: np.ndarray[tuple[int, int], np.dtype[np.uint32]] = np.asarray(oi, dtype='uint32')
	
	ni = Image.open(path.join(new_dir, c))
	ni.load() # type: ignore
	n: np.ndarray[tuple[int, int], np.dtype[np.uint32]] = np.asarray(ni, dtype='uint32')

	sh = np.maximum(o.shape, n.shape)
	o = np.pad(o, [(0, x) for x in sh - o.shape])
	n = np.pad(n, [(0, x) for x in sh - n.shape])

	if np.all(np.equal(o, n)): continue

	changed.add(c)
	shutil.copy(path.join(old_dir, c), path.join(output_dir, f'o_{c}'))
	shutil.copy(path.join(new_dir, c), path.join(output_dir, f'n_{c}'))

	og = np.array(o & 0xff, dtype='uint8')
	ng = np.array(n & 0xff, dtype='uint8')
	diffs = 255 - np.array([ng, og, np.maximum(og, ng)]).transpose((1, 2, 0))
	Image.fromarray(diffs, mode='RGB').save(path.join(output_dir, f'd_{c}'))

def key(fn: str):
	return int(fn.removesuffix('.png'), base=16)

def character_col(fn: str):
	fn = fn.removesuffix('.png')
	cp = int(fn, base=16)
	return f'U+{fn} *{unicodedata.name(chr(cp))}*'

def b64(path: str):
	with open(path, 'rb') as f:
		data = f.read()
	return base64.b64encode(data).decode()

k = os.getenv('DIH_KEY')
if not k: raise RuntimeError('Key not provided')
k = k.strip()
print(len(k))
response = requests.post(f'https://starset.rubenverg.com/dih', json={
	'key': os.getenv('DIH_KEY'),
	'files': { fn: { 'data': b64(path.join(output_dir, fn)), 'extension': 'png' } for fn in os.listdir(output_dir) }
})
response.raise_for_status()
urls: dict[str, str] = { k: f'https://starset.rubenverg.com/dih/{v}' for k, v in response.json().items() }

with open(output, mode='w', encoding='utf-8') as f:
	if len(removed):
		f.write(f'''
## {len(removed)} removed

<details>
<summary>Glyphs</summary>

| Character | Old |
| --------- | --- |
''')
		for r in sorted(removed, key=key): f.write(f'| {character_col(r)} | ![Removed glyph: U+{r.removesuffix('.png')}]({urls[f'o_{r}']}) |\n')
		f.write('</details>\n\n')

	if len(added):
		f.write(f'''
## {len(added)} added

<details>
<summary>Glyphs</summary>

| Character | New |
| --------- | --- |
''')
		for a in sorted(added, key=key): f.write(f'| {character_col(a)} | ![Added glyph: U+{a.removesuffix('.png')}]({urls[f'n_{a}']}) |\n')
		f.write('</details>\n\n')
	
	if len(changed):
		f.write(f'''
## {len(changed)} changed

<details>
<summary>Glyphs</summary>

| Character | Old | New | Differences |
| --------- | --- | --- | ----------- |
''')
		for c in sorted(changed, key=key): f.write(f'| {character_col(c)} | ![Changed glyph before: U+{c.removesuffix('.png')}]({urls[f'o_{c}']}) | ![Changed glyph after: U+{c.removesuffix('.png')}]({urls[f'n_{c}']}) | ![Changed glyph differences: U+{c.removesuffix('.png')}]({urls[f'd_{c}']}) |\n')
		f.write('</details>\n\n')

	if len(added) == len(removed) == len(changed) == 0: f.write('No changes detected.')

print(f'{len(old)} old, {len(new)} new, {len(removed)} removed, {len(added)} added, {len(common)} in common, {len(changed)} changed')
