"""Periksa props isi dan rentang adegan tanpa memuat React atau browser."""
import argparse
import json
from pathlib import Path


def unique(pairs):
    obj = dict(pairs)
    if len(obj) != len(pairs):
        raise ValueError('Nama field JSON berulang')
    return obj


def validate(preset, props):
    files = Path(__file__).parent.joinpath('presets').glob('*/*.md')
    path = next((p for p in files if p.stem == preset), None)
    if not path:
        raise ValueError('ID preset tidak ditemukan di katalog')
    example = json.loads(path.read_text(encoding='utf8').split('```json')[1].split('```')[0])
    if not isinstance(props, dict):
        raise ValueError('Props harus berupa objek JSON')
    missing = sorted(example.keys() - props.keys())
    extra = sorted(props.keys() - example.keys())
    invalid = [k for k in example if k in props and (not isinstance(props[k], str) or
               not props[k].strip() or props[k].strip().casefold() == example[k].casefold())]
    if missing or extra or invalid:
        raise ValueError(f'Kurang: {missing}; tambahan: {extra}; kosong, contoh atau bukan teks: {invalid}')


def boundaries(frames, cuts):
    points = [0, *cuts, frames]
    if any(a >= b for a, b in zip(points, points[1:])):
        raise ValueError('Batas adegan harus naik dan berada di dalam video')
    return sorted({0, frames - 1, *cuts, *(cut - 1 for cut in cuts)})


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('preset')
    parser.add_argument('props', type=Path)
    parser.add_argument('--frames', type=int)
    parser.add_argument('--cuts', nargs='+', type=int)
    args = parser.parse_args()
    if (args.frames is None) != (args.cuts is None):
        parser.error('Gunakan --frames dan --cuts bersama')
    try:
        props = json.loads(args.props.read_text(encoding='utf-8-sig'), object_pairs_hook=unique)
        validate(args.preset, props)
        result = {'preset': args.preset, 'fields': len(props)}
        if args.frames is not None:
            result['reviewFrames'] = boundaries(args.frames, args.cuts)
        print(json.dumps(result))
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
