"""Write MANIFEST.sha256 for the release (every file except the manifest itself, hidden files, PDFs and any
_referee_audit or source_pdfs folder; run it only in a clean staging copy of the release).
Run from the release root:  python -I code/make_manifest.py
"""
import hashlib, os
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
lines = []
for d, dirs, files in os.walk(root):
    dirs[:] = sorted(x for x in dirs if not x.startswith('.') and x not in ('__pycache__', '_referee_audit', 'source_pdfs'))
    for fn in sorted(files):
        if fn.startswith('.') or fn == 'MANIFEST.sha256' or fn.lower().endswith('.pdf'): continue
        p = os.path.join(d, fn)
        rel = os.path.relpath(p, root)
        lines.append(f'{hashlib.sha256(open(p, "rb").read()).hexdigest()}  {rel}')
open(os.path.join(root, 'MANIFEST.sha256'), 'w').write('\n'.join(sorted(lines, key=lambda x: x[66:])) + '\n')
print(f'{len(lines)} files')
