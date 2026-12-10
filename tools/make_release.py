"""Maintainer: create delta-only release data from original files and a mod."""
import argparse
import json
from pathlib import Path
from delta import create, apply, sha
from dq11_blz import decompress


def normalize(data):
    if data[:4] == b'PACA':
        data = b'PACK' + decompress(data)[4:]
    return data


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--base', type=Path, required=True, help='Folder containing original romfs/ and exefs/code.bin')
    parser.add_argument('--mod', type=Path, required=True, help='Existing mod folder containing romfs/ and exefs/')
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--version',default='1.0.1')
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=False)
    rows = []
    # Standalone BCH textures (for example localized area-title artwork) use
    # the same verified delta path as PACK archives.
    romfs_files = sorted(p for p in (args.mod/'romfs').rglob('*')
                         if p.is_file() and p.suffix.lower() in {'.pack', '.bch', '.bffnt'})
    mod_files = [args.mod/'exefs/code.ips', *romfs_files]
    if (args.mod/'exheader.bin').is_file():
        mod_files.append(args.mod/'exheader.bin')
    for mod in mod_files:
        if not mod.is_file():
            continue
        rel = mod.relative_to(args.mod).as_posix()
        target = mod.read_bytes()
        if rel == 'exefs/code.ips':
            source = (args.base/'exefs/code.bin').read_bytes()
            payload = target
            kind = 'ips'
            name = 'code.patchdata'
            source_rel = 'exefs/code.bin'
        elif rel == 'exheader.bin' or (rel.startswith('romfs/') and mod.suffix.lower() in {'.pack', '.bch', '.bffnt'}):
            source_rel = rel
            source = normalize((args.base/rel).read_bytes())
            if source == target:
                continue
            payload = create(source, target)
            if apply(source, payload) != target:
                raise ValueError('Delta verification failed')
            kind = 'delta'
            name = f'{len(rows):04d}.dqdelta'
        else:
            raise ValueError('Unexpected mod file: '+rel)
        (args.output/name).write_bytes(payload)
        rows.append(dict(path=rel, source=source_rel, kind=kind, payload=name,
                         source_sha256=sha(source), target_sha256=sha(target),
                         payload_sha256=sha(payload), target_size=len(target)))
        if len(rows) % 100 == 0:
            print('Verified', len(rows), 'files', flush=True)
    manifest = dict(format='dqxi-translation-deltas-v1', title_id='0004000000199200',
                    version=args.version,status='Substantially complete; report major gameplay issues on GitHub.', files=rows)
    (args.output/'manifest.json').write_text(json.dumps(manifest, indent=2)+'\n', encoding='utf8')
    print('Release verified:', len(rows), 'files;', sum(p.stat().st_size for p in args.output.iterdir()), 'bytes')


if __name__ == '__main__':
    main()
