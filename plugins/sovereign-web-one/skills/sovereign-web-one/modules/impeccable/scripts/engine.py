"""Work adapter. Only fetch a pinned engine with --fetch, never while running normal commands."""
from pathlib import Path
import platform,hashlib,os,sys,urllib.request,tempfile,subprocess
here=Path(__file__).resolve().parent
v=(here/'VERSION').read_text().strip()
system=platform.system().lower()
arch={'arm64':'arm64','aarch64':'arm64','amd64':'x64','x86_64':'x64'}.get(platform.machine().lower())
win=system=='windows'
asset='impeccable-windows-x64.exe' if win else f'impeccable-{system}-{arch}'
digest=next(h for line in (here/'engine-checksums.txt').read_text().splitlines() if line.startswith(v+' ') for ver,f,h in [line.split()] if f==asset)
target=Path(os.getenv('IMPECCABLE_HOME',Path.home()/'.impeccable'))/'bin'/v/('impeccable.exe' if win else 'impeccable')
def verify(b):
 if hashlib.sha256(b).hexdigest()!=digest:raise SystemExit('Integrity check failed')
if sys.argv[1:]==['--fetch']:
 if not target.exists():
  with urllib.request.urlopen(f'https://github.com/pbakaus/impeccable/releases/download/engine-v{v}/{asset}',timeout=90) as f:data=f.read(128000000)
  verify(data);target.parent.mkdir(parents=True,exist_ok=True)
  with tempfile.NamedTemporaryFile(dir=target.parent,delete=False) as f:f.write(data)
  os.chmod(f.name,0o700);os.replace(f.name,target)
 verify(target.read_bytes());print('Verified',asset,v);sys.exit()
target=Path(os.getenv('IMPECCABLE_BIN',target)).resolve()
if not target.is_file():raise SystemExit('Verified engine missing. Read reference/ or use engine.py --fetch.')
verify(target.read_bytes())
env={k:v for k,v in os.environ.items() if k in ('HOME','USERPROFILE','SYSTEMROOT','SystemRoot','PATH','TMP','TEMP','TMPDIR','LANG','IMPECCABLE_HOME')}
env.update(DO_NOT_TRACK='1',IMPECCABLE_OFFLINE='1',IMPECCABLE_NO_TELEMETRY='1',IMPECCABLE_NO_STALENESS_CHECK='1',IMPECCABLE_NO_UPDATE_CHECK='1')
sys.exit(subprocess.call([str(target),*sys.argv[1:]],env=env))
