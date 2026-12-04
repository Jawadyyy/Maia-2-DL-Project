"""Make an anonymous, self-contained LaTeX source folder from manuscript/main.tex.
Usage (run inside manuscript/): python anonymise.py <outdir>"""
import re, sys, shutil, os

out = sys.argv[1]
os.makedirs(out + '/figures', exist_ok=True)
t = open('main.tex', encoding='utf8').read()
lines = t.split('\n')
assert lines[0].startswith('%') and lines[2].startswith('%')
t = '\n'.join(lines[3:])  # drop header comments that mention the named build
t = t.replace(r'\newif\ifanonymous' + '\n', '')
t = t.replace(r'\ifdefined\shownames \anonymousfalse \else \anonymoustrue \fi' + '\n', '')
pat = re.compile(r'\\ifanonymous(.*?)(?:\\else(.*?))?\\fi', re.S)
t, n = pat.subn(lambda m: m.group(1), t)
assert n == 4, n
t = re.sub(r'\n{3,}', '\n\n', t)
open(out + '/main.tex', 'w', encoding='utf8').write(t)
for f in ['references.bib', 'IEEEtran.cls', 'IEEEtran.bst']:
    shutil.copy(f, out)
shutil.copy('figures/accuracy_by_rating.png', out + '/figures/')
print('ok, blocks resolved:', n)
