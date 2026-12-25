import json
import re
import sys
from pathlib import Path

root = Path(__file__).resolve().parent
skill = root / 'custom-skills/remotion_video'
assert (root / 'WAJIBBACA.md').read_bytes() == (skill / 'WAJIBBACA.md').read_bytes()
assert list(skill.parent.glob('*/skill.yaml')) == [skill / 'skill.yaml']
sys.dont_write_bytecode = True
sys.path.insert(0, str(skill))
from preflight import validate, boundaries, unique

original = (root / 'your_files/50-skill-video-remotion.md').read_text(encoding='utf8')
ids = set(re.findall(r'\(`(remotion_\w+)`\)', original))
catalog = (skill / 'catalog.md').read_text(encoding='utf8')
assert len(ids) == 50 and len(list((skill / 'presets').glob('*/*.md'))) == 50
for file in ('references/bersama.md', 'SKILL.md', 'skill.yaml'):
    assert (skill / file).stat().st_size > 0, file
for category in ('islami', 'edukasi', 'komik', 'komedi', 'kreatif_bisnis'):
    assert (skill / 'references' / (category + '.md')).is_file()
    section = catalog.split('## ' + category + '\n')[1].split('## ')[0]
    items = re.findall(r'^- `(remotion_\w+)`: .*? \((.+)\)$', section, re.M)
    assert len(items) == 10
    for key, name in items:
        ids.remove(key)
        body = (skill / 'presets' / category / (key + '.md')).read_text(encoding='utf8')
        fields = json.loads(body.split('```json')[1].split('```')[0], object_pairs_hook=unique)
        validate(key, dict.fromkeys(fields, 'Contoh terisi'))
        assert name in body and 'Character sheet' in body and 'Scene 4.' in body, key
        props = json.loads(body.split('```json')[1].split('```')[0])
        assert isinstance(props, dict) and props and all(props), key
        assert all(f'Scene {i}.' in body for i in range(1, 5)), key
        assert '## Kebutuhan aset' in body and '{karakter}' not in body, key
assert boundaries(1524, [240, 600, 1032]) == [0, 239, 240, 599, 600, 1031, 1032, 1523]
for fn, args in [(validate, (key, fields)), (validate, (key, {})), (validate, ('../', fields)),
                 (validate, (key, dict.fromkeys(fields, 42))), (validate, (key, dict.fromkeys(fields, 'data') | {'extra': 'x'})),
                 (unique, ([('a', 1), ('a', 2)],)), (boundaries, (1524, [240, 240])), (boundaries, (1524, [1560]))]:
    try:
        fn(*args)
    except ValueError:
        continue
    raise AssertionError(args)
assert not ids
print('OK: 1 skill, 5 kategori, 50 ID, karakter, adegan, props dan pemberitahuan asli')
