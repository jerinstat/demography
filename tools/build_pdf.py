#!/usr/bin/env python3
"""Build the PDF without R: pandoc + xelatex.
Usage (from the project folder):  python3 tools/build_pdf.py
Needs pandoc (>= 2.11) and a TeX distribution with xelatex."""
import re, subprocess, pathlib, yaml, sys
root = pathlib.Path(__file__).resolve().parent.parent
cfg = yaml.safe_load((root/'_bookdown.yml').read_text())
parts = []
for i, f in enumerate(cfg['rmd_files']):
    if not (root/f).exists():
        print('skipping missing', f); continue
    t = (root/f).read_text()
    if i == 0:
        meta, body = re.match(r'^---\n(.*?)\n---\n(.*)$', t, re.S).groups()
        parts.append('---\n' + meta + '\n---\n'); t = body
    t = re.sub(r'^# \(PART\) (.+?) \{-\}\s*$', lambda m: '\n```{=latex}\n\\part{' + m.group(1) + '}\n```\n', t, flags=re.M)
    t = re.sub(r'^# \(APPENDIX\) (.+?) \{-\}\s*$', lambda m: '\n```{=latex}\n\\appendix\n```\n', t, flags=re.M)
    parts.append(t)
build = root/'_build'; build.mkdir(exist_ok=True)
(build/'book.md').write_text('\n\n'.join(parts))
out = root/'docs'/(cfg['book_filename'] + '.pdf')
cmd = ['pandoc', str(build/'book.md'), '-o', str(build/'book.tex'), '--standalone',
       '--top-level-division=chapter', '-V', 'fontfamily=fontspec', '--toc', '--toc-depth=1', '--pdf-engine=xelatex',
       '--lua-filter', str(root/'tools'/'latex-div.lua'),
       '-H', str(root/'preamble.tex'), '--resource-path', str(root)]
subprocess.run(cmd, check=True)
for _ in range(2):
    r = subprocess.run(['xelatex', '-interaction=nonstopmode', '-halt-on-error', 'book.tex'],
                       cwd=build, capture_output=True, text=True)
    if r.returncode:
        print(r.stdout[-3000:]); sys.exit(1)
out.parent.mkdir(exist_ok=True)
(build/'book.pdf').replace(out)
print('Written', out)
