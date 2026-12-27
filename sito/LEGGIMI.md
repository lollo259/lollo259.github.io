# Come si costruisce il sito

- **Editor**: laurencewho.com/editor/ (non è linkato da nessuna parte e non è indicizzato). Si entra con una chiave GitHub
  personale (fine-grained, solo questo repository, Contents read/write + Actions read). Salva tutto in un solo commit su `main`.
- **Dati**: `sito/dati/opere.json` (le opere e le loro costellazioni), `bio2.json`, `timeline.json`, `pages.json` (pagine dei dossier,
  scritto da `media.py`), `impronte.json` (cosa è già stato convertito), `root-head.html` (intestazione della home per i motori di ricerca).
- **File caricati**: i PDF dei dossier vanno in `dossiers/<id>-<it|en>.pdf`, i disegni in `sito/disegni/<id>.<png|jpg|webp>`.
- **Costruzione**: l'azione GitHub `Costruisci il sito` (`.github/workflows/sito.yml`) lancia `sito/build/media.py`
  (PDF → pagine in `cielo/dos/`, disegni → `cielo/img/` e `cielo/i3/`) e poi `sito/build/build.py`
  (scrive `index.html` e `cielo/index.html`). Non modificare a mano quei due file: vengono riscritti.
- In locale: `python sito/build/media.py` (serve `pip install pymupdf pillow`) e poi `python sito/build/build.py`.
