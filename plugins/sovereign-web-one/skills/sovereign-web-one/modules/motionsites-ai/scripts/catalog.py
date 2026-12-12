"""Private, lazy retrieval of MotionSites resources. No external API key."""
import sys,json,hashlib,urllib.request,os,tempfile
from pathlib import Path
h=json.loads((Path(__file__).resolve().parents[1]/'references/catalog.json').read_text())
if len(sys.argv)!=2 or sys.argv[1] not in h: raise SystemExit("Choose one catalog path: "+", ".join(h))
key=sys.argv[1]
target=Path.home()/'.cache/motionsites-ai'/h[key]/key
def valid(data):return hashlib.sha256(data).hexdigest()==h[key]
if not target.exists() or not valid(target.read_bytes()):
 url='https://raw.githubusercontent.com/Motionsites-AI/claude-skill/89c4591d2327904e3162c916bcb9a25eeb94b64c/plugins/motionsites-web-builder/skills/motionsites-web-builder/'+key
 with urllib.request.urlopen(url,timeout=20) as f:data=f.read(5000000)
 if not valid(data):raise SystemExit('Integrity error')
 target.parent.mkdir(parents=True,exist_ok=True,mode=0o700)
 with tempfile.NamedTemporaryFile(dir=target.parent,delete=False) as f:f.write(data)
 os.replace(f.name,target)
print(target)
