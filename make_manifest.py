"""Run after changing any card file in cards/: writes cards/manifest.json (each file's size and CRC-32, and the next
version number). Then commit and push both. SPUT (SputSave v11) downloads a file only when it differs from the
player's copy, and only if it matches the size and CRC-32 written here."""
import json, os, zlib, sys
here = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'cards')
path = os.path.join(here, 'manifest.json')
old = json.load(open(path, encoding='utf-8')) if os.path.exists(path) else {'version': 0, 'files': []}
files = []
for name in sorted(os.listdir(here)):
    if not name.endswith('.json') or name == 'manifest.json': continue
    data = open(os.path.join(here, name), 'rb').read()
    try: json.loads(data.decode('utf-8-sig'))
    except Exception as e: sys.exit('%s is not valid JSON: %s' % (name, e))
    files.append({'name': name, 'size': len(data), 'crc32': '%08x' % (zlib.crc32(data) & 0xFFFFFFFF)})
changed = files != old.get('files')
m = {'version': old.get('version', 0) + (1 if changed else 0), 'files': files}
open(path, 'w', encoding='utf-8', newline='\n').write(json.dumps(m, indent=1) + '\n')
print('manifest version %d, %d files%s' % (m['version'], len(files), '' if changed else ' (nothing changed)'))
