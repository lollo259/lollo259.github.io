# Prepara i file caricati dall'editor, prima di costruire il sito:
#  - dossiers/<id>-<it|en>.pdf  ->  cielo/dos/<id>-<lingua>-<n>.webp (una immagine per pagina)
#                                   e sito/dati/pages.json (numero di pagine e colore del bordo)
#  - sito/disegni/<nome>.<png|jpg|webp>  ->  cielo/img/<nome>.webp e cielo/i3/<nome>.webp
#    (inchiostro su trasparente: il bianco della carta sparisce)
# Rifà solo i file cambiati: le impronte stanno in sito/dati/impronte.json.
import glob, hashlib, io, json, os, sys
from collections import Counter
from PIL import Image

ROOT = os.path.abspath(os.path.dirname(os.path.abspath(__file__)) + '/../..')
P = lambda *a: os.path.join(ROOT, *a)
IMP = P('sito', 'dati', 'impronte.json')
PAGES = P('sito', 'dati', 'pages.json')


def sha(f):
    return hashlib.sha1(open(f, 'rb').read()).hexdigest()


def bordo(im):
    """colore più frequente lungo il bordo della pagina, come #rrggbb"""
    w, h = im.size
    px = []
    for x in range(0, w, 4):
        px += [im.getpixel((x, 2)), im.getpixel((x, h - 3))]
    for y in range(0, h, 4):
        px += [im.getpixel((2, y)), im.getpixel((w - 3, y))]
    q = lambda p: tuple(v // 8 for v in p[:3])
    b = Counter(q(p) for p in px).most_common(1)[0][0]
    sel = [p for p in px if q(p) == b]
    return '#%02x%02x%02x' % tuple(round(sum(p[i] for p in sel) / len(sel)) for i in range(3))


def dossier(pdf, key, pages):
    import pymupdf
    doc = pymupdf.open(pdf)
    cols = []
    for i, pg in enumerate(doc):
        z = 1240 / pg.rect.width
        pm = pg.get_pixmap(matrix=pymupdf.Matrix(z, z), alpha=False)
        im = Image.open(io.BytesIO(pm.tobytes('png'))).convert('RGB')
        im.save(P('cielo', 'dos', '%s-%d.webp' % (key, i + 1)), 'WEBP', quality=80, method=6)
        cols.append(bordo(im))
    n = len(cols)
    for f in glob.glob(P('cielo', 'dos', key + '-*.webp')) + glob.glob(P('cielo', 'dos', key + '-*.jpg')):
        k = os.path.basename(f).rsplit('-', 1)[1].split('.')[0]
        if k.isdigit() and int(k) > n:
            os.remove(f)
    pages[key] = {'n': n, 'c': cols}
    print('dossier', key, n, 'pagine')


def disegno(src, nome):
    im = Image.open(src)
    im = im.convert('RGBA')
    im.thumbnail((1400, 1400))
    if im.getextrema()[3][0] == 255:  # niente trasparenza: la carta chiara diventa trasparente
        g = im.convert('L')
        a = g.point(lambda v: max(0, min(255, int((235 - v) * 255 / 175))))
        ink = Image.new('RGBA', im.size, (14, 18, 70, 0))
        ink.putalpha(a)
        im = ink
    for d in ('img', 'i3'):
        os.makedirs(P('cielo', d), exist_ok=True)
        im.save(P('cielo', d, nome + '.webp'), 'WEBP', quality=88, method=6)
    print('disegno', nome, im.size)


def main():
    imp = json.load(open(IMP)) if os.path.exists(IMP) else {}
    pages = json.load(open(PAGES))
    for pdf in sorted(glob.glob(P('dossiers', '*.pdf'))):
        rel = 'dossiers/' + os.path.basename(pdf)
        key = os.path.basename(pdf)[:-4]
        h = sha(pdf)
        if imp.get(rel) == h and key in pages:
            continue
        dossier(pdf, key, pages)
        imp[rel] = h
    for src in sorted(f for f in glob.glob(P('sito', 'disegni', '*')) if not f.endswith('.gitkeep')):
        rel = 'sito/disegni/' + os.path.basename(src)
        nome = os.path.splitext(os.path.basename(src))[0]
        h = sha(src)
        if imp.get(rel) == h and os.path.exists(P('cielo', 'img', nome + '.webp')):
            continue
        disegno(src, nome)
        imp[rel] = h
    json.dump(pages, open(PAGES, 'w'))
    json.dump(imp, open(IMP, 'w'), indent=1, sort_keys=True)


if __name__ == '__main__':
    main()
