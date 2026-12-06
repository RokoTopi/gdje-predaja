# Gdje?

Igra u pregledniku. Svaki dan dobiješ 5 pitanja tipa "Gdje je Mostar?", staviš pin na kartu bivše Jugoslavije i dobiješ bodove po tome koliko si blizu. Igra radi bez interneta. Za igranje u razredu pokrećemo je na Raspberry Pi-ju, a svi ostali je otvore u pregledniku na svom računalu.

Zasad je gotova samo osnova: mape, konstante igre i testovi. Same igre još nema.

Sva dokumentacija je u `docs/`.

## Što treba

- Python 3
- Google Chrome (za JS testove)

## Postavljanje

Linux / Raspberry Pi OS:

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements-dev.txt
```

Windows:

```bat
py -m venv .venv
.venv\Scripts\python -m pip install -r requirements-dev.txt
```

## Testovi

```bash
.venv/bin/python -m pytest               # svi testovi, i JS
.venv/bin/python tests/run_js_tests.py   # samo JS, ispiše svaki test
```

Na Windowsima umjesto `.venv/bin/python` piše se `.venv\Scripts\python`.

JS testove možeš otvoriti i sam u pregledniku (`tests/index.html`), ali samo preko lokalnog servera, ne dvoklikom.

## Pokretanje

Zasad je na stranici samo tekst. U glavnoj mapi:

```bash
python3 -m http.server 8000
```

pa otvori http://localhost:8000. Pravi server (`server/serve.py`) radimo kasnije.

## Atribucija

Podaci karte © OpenStreetMap suradnici (ODbL). Geografski podaci: GeoNames (CC BY 4.0).
