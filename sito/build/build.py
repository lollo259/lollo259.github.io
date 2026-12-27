# Costruisce il sito dalle cartelle sito/dati e sito/build.
# Scrive index.html (la home) e cielo/index.html (la stessa pagina, nascosta ai motori di ricerca).
import os, re, subprocess, sys
B = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(B + '/../..')
TMP = os.path.abspath(B + '/../tmp')
os.makedirs(TMP, exist_ok=True)
for f in ('page.py', 'site3d.py'):
    r = subprocess.run([sys.executable, B + '/' + f], capture_output=True, text=True)
    if r.returncode:
        sys.exit(f + ' non riesce:\n' + r.stderr[-2000:])
t = open(TMP + '/sito3d.html', encoding='utf-8').read()
head = open(B + '/../dati/root-head.html', encoding='utf-8', newline='').read()
rw = lambda x: re.sub(r'''(["'`(=])(img|dos|cv|dream|i3)/''', r'\1cielo/\2/', x)
root = head + rw(t[t.index('<style'):]).replace('<title>prova 3D · ', '<title>')
open(ROOT + '/index.html', 'w', encoding='utf-8', newline='').write(root)
c = t.replace('<head>', '<head><meta name="robots" content="noindex">', 1).replace('<title>prova 3D · ', '<title>')
open(ROOT + '/cielo/index.html', 'w', encoding='utf-8', newline='').write(c)
print('sito costruito', len(root), len(c))
