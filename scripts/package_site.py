"""Prepare an allowlisted static release plus Pages Functions. Does not deploy."""
from pathlib import Path
import argparse
import json
import shutil
ROOT=Path(__file__).resolve().parents[1]
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('output',help='New release directory outside the source site')
args=parser.parse_args()
out=Path(args.output).resolve()
if out.is_relative_to(ROOT):
    raise SystemExit('Choose an output directory outside the source site.')
if out.exists():
    shutil.rmtree(out)
static=out/'static'
static.mkdir(parents=True)
roots=['index.html','404.html','favicon.svg','robots.txt','sitemap.xml','ads.txt','llms.txt','manifest.webmanifest','_headers','_redirects']
roots += [p.name for p in ROOT.glob('google*.html')]
for filename in roots: shutil.copy2(ROOT/filename,static/filename)
extensions={'.html','.css','.js','.json','.png','.jpg','.jpeg','.webp','.svg','.ico','.woff','.woff2','.ttf','.pdf'}
manifest=json.loads((ROOT/'assets/asset-manifest.json').read_text(encoding='utf8'))
current_assets={x.lstrip('/') for x in manifest.values()}
for folder in ['assets','images','tools','pages','author','cv-builder']:
    for src in (ROOT/folder).rglob('*'):
        rel=src.relative_to(ROOT)
        if not src.is_file() or src.suffix.lower() not in extensions: continue
        if 'build' in rel.parts and rel.as_posix() not in current_assets: continue
        dest=static/rel; dest.parent.mkdir(parents=True,exist_ok=True); shutil.copy2(src,dest)
for src in (ROOT/'functions').rglob('*.js'):
    dest=out/src.relative_to(ROOT); dest.parent.mkdir(parents=True,exist_ok=True); shutil.copy2(src,dest)
(out/'README.txt').write_text('PREVIEW RELEASE — NOT DEPLOYED\nStatic output: static/\nCloudflare Pages Functions: functions/ (release project root)\nKeep both parts together. Do not publish functions as static files.\nWindows preview: open PowerShell here and run `py preview_server.py`, then open http://127.0.0.1:8787/\nProduction deployment requires the owner confirmation.\n',encoding='utf8')
shutil.copy2(ROOT / 'scripts' / 'preview_server.py', out / 'preview_server.py')
handover = ROOT.parent.parent
for filename in ['CHANGED-FILES.md', 'SOURCE-URL-STATUS.md', 'SOURCE-CLAIM-AUDIT.md', 'HYPERAGENT-DECISION.md', 'CLOUDFLARE-DEPLOYMENT-GUIDE.md', 'SOURCE-SYNC-PROCEDURE.md', 'MANUAL-BROWSER-TEST-CHECKLIST.md', 'CLS-CAPTURE-STEPS.md', 'UPDATED-CHANGE-SUMMARY.md']:
    source = handover / filename
    if source.exists(): shutil.copy2(source, out / filename)
print('Prepared local release:',out)
