import json
import re
from pathlib import Path

root = Path(__file__).resolve().parent
skill = root / 'custom-skills/remotion_video'
assert (root / 'WAJIBBACA.md').read_bytes() == (skill / 'WAJIBBACA.md').read_bytes()
assert list(skill.parent.glob('*/skill.yaml')) == [skill / 'skill.yaml']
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
        assert name in body and 'Character sheet' in body and 'Scene 4.' in body, key
        props = json.loads(body.split('```json')[1].split('```')[0])
        assert isinstance(props, dict) and props and all(props), key
        assert all(f'Scene {i}.' in body for i in range(1, 5)), key
        assert '## Kebutuhan aset' in body and '{karakter}' not in body, key
assert not ids
print('OK: 1 skill, 5 kategori, 50 ID, karakter, adegan, props dan pemberitahuan asli')
