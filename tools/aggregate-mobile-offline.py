#!/usr/bin/env python3
"""Write offline-catalog.json: which catalogue games can be saved for offline play, and how big each download is.

Local cabinets are saved by assets/site.js from assets/offline-manifest.json (tools/build_offline_manifests.py).
Games hosted on the sibling Pages sites are packaged by each site's own service worker, from its offline-manifest.js.
Run with the sibling repositories checked out beside this one, or pass the folder that holds them:

  python3 tools/aggregate-mobile-offline.py [--siblings DIR]
"""
from pathlib import Path
import json, re, sys

root = Path(__file__).resolve().parents[1]
siblings = Path(sys.argv[sys.argv.index('--siblings') + 1]) if '--siblings' in sys.argv else root.parent
SIBLINGS = ['arcade-hub', 'neon-game-arcade', 'playables']
PAGES = 'https://calebhomwe.github.io/'

local = json.loads((root / 'assets' / 'offline-manifest.json').read_text())['games']
groups = {}
for repo in SIBLINGS:
    path = siblings / repo / 'offline-manifest.js'
    if not path.is_file():
        raise SystemExit(f'{path} is missing: check out {repo} (with its offline packages) beside this repository')
    groups[repo] = json.loads(path.read_text().split(' = ', 1)[1].rsplit(';', 1)[0])['groups']

games = json.loads(re.search(r'const CATALOG = (\[[\s\S]*?\]);', (root / 'catalog.js').read_text())[1])
out = []
for game in games:
    repo, entry = 'arcade', game['src']
    if entry.startswith(PAGES):
        repo, entry = entry[len(PAGES):].split('/', 1)
    if repo == 'arcade':
        package = local.get(game['id'])
        size = package and package.get('bytes', 0)
    else:
        package = groups.get(repo, {}).get(game['id'])
        size = package and package['bytes']
    reason = '' if package else ('Desktop engine export; phone offline play has not been established.' if game.get('iphone') == 'no'
                                 else 'Separate maintained build; device and offline verification still needed.')
    out.append({'id': game['id'], 'title': game['title'], 'repo': repo, 'entry': entry,
                'supported': bool(package), 'bytes': size or 0, 'reason': reason})
(root / 'offline-catalog.json').write_text(json.dumps(out, ensure_ascii=False, indent=2) + '\n')
by = {}
for g in out:
    if g['supported']:
        by[g['repo']] = by.get(g['repo'], 0) + 1
print(f"{sum(by.values())} savable / {len(out)} catalogue entries: " + ', '.join(f'{k} {v}' for k, v in sorted(by.items())))
