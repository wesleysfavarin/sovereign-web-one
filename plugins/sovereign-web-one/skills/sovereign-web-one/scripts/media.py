"""Check the local media ledger for completeness. Rights require human review."""
import json,sys,hashlib
from pathlib import Path
root=Path(sys.argv[1]).resolve()
ledger=json.loads((root/'media.json').read_text())
issues=[]
for f in root.rglob('*'):
 if f.suffix.lower() not in '.jpg .jpeg .png .gif .webp .avif .mp4 .mov .webm .svg .mp3 .ogg .wav .glb .gltf .woff .woff2 .ttf .otf'.split():continue
 rel=f.relative_to(root).as_posix()
 d=ledger.get(rel,{})
 if not f.resolve().is_relative_to(root) or f.is_symlink() or not all(d.get(k) for k in ['source','author','license','sha256']) or d.get('approved') is not True or hashlib.sha256(f.read_bytes()).hexdigest()!=d.get('sha256'):issues.append(rel)
print(json.dumps({'missing_or_changed':issues}))
sys.exit(bool(issues))
