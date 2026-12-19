# Gdje?

Igra u pregledniku. Svaki dan dobiješ 5 pitanja tipa "Gdje je Mostar?", staviš pin na kartu bivše Jugoslavije i dobiješ bodove po tome koliko si blizu. Igra radi bez interneta. Za igranje u razredu pokrećemo je na Raspberry Pi-ju, a svi ostali je otvore u pregledniku na svom računalu.

Zasad je gotova osnova (konstante, testovi), računanje udaljenosti i bodova i provjera pitanja. Karte i ekrana još nema.

Sva dokumentacija je u `docs/`.

## Što treba

- Python 3
- Google Chrome ili Chromium (za JS testove)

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

JS testovi prvo traže instalirani Google Chrome. Ako ga nema (npr. na Raspberry Piju), uzmu Playwrightov Chromium. Njega jednom instaliraš ovako:

```bash
.venv/bin/python -m playwright install --with-deps chromium
```

Radi i na Piju bez ekrana, jer se preglednik ne otvara u prozoru.

JS testove možeš otvoriti i sam u pregledniku (`tests/index.html`), ali samo preko lokalnog servera, ne dvoklikom.

## Pitanja

Pitanja su u `data/questions/*.csv`. Kolone: `id,text,placeName,lat,lon,category,difficulty,source,verified,offensive,note`.

```bash
python3 scripts/build_questions.py
```

Ova naredba provjeri sva pitanja i napravi `src/data/questions.json`. Ako neko pitanje ima grešku, ispiše koje i u kojem polju, a JSON se ne radi. `questions.json` ne ide u git jer se uvijek može napraviti iz CSV-a.

U repou je samo `sample.csv` s formalnim primjerima. Prava pitanja nisu takva: bit će više kao memovi. Zna ih samo tim, jer su iznenađenje za kraj, pa sve ostale CSV datoteke u `data/questions/` git preskače.

## Pokretanje

Zasad je na stranici samo tekst. U glavnoj mapi:

```bash
python3 -m http.server 8000
```

pa otvori http://localhost:8000. Pravi server (`server/serve.py`) radimo kasnije.

## Atribucija

Podaci karte © OpenStreetMap suradnici (ODbL). Geografski podaci: GeoNames (CC BY 4.0).
