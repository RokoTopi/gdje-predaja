# Tehnologija

Piše: Matej.

Dogovorili smo se da radimo samo u Pythonu i JavaScriptu. Bez Node.js-a, npm-a i TypeScripta, jer to nitko od nas dobro ne zna, a i ne treba za ovako malu igru.

## Što koristimo

- Igra: obični JavaScript (ES moduli), HTML i CSS. Bez bundlera. MapLibre GL JS (crta kartu) i pmtiles.js (čita kartu) skinemo u `vendor/` i zapišemo verzije u `vendor/VERSIONS.md`.
- Server: Python (`server/serve.py`). Mora znati HTTP Range jer se karta čita u komadima. Pythonov `http.server` to ne zna, pa radimo svoj. Vrti se na Raspberry Piju 5 u školi.
- Skripte: Python u `scripts/` (pitanja, karta). CSV čitamo modulom `csv`.
- Testovi: `pytest` za Python. JS testovi su na stranici `tests/index.html`, a pokreće ih Python skripta `tests/run_js_tests.py` preko Playwrighta. Tako jedna naredba (`python -m pytest`) pokrene sve.
- Jedini alat koji nije Python: `pmtiles` (gotov program za rezanje karte).

## Što gubimo

Nema provjere tipova i nema gotovog alata za testove, pa smo napravili svoj mali (`tests/assert.js`). MapLibre moramo sami skidati i ažurirati. Za ovu igru je to ok.
