# Gdje? Plan po taskovima

Piše: Matej, po onome što smo dogovorili na satu. Kad je koji task i tko ga radi piše u `PLAN-RADA.md`.

Igru dijelimo na tri dijela:
- čista logika (`src/game`, `src/geo`) bez ikakvog HTML-a, sve s testovima
- karta (`src/map`) i ekrani (`src/ui`)
- Python skripte za pitanja (`scripts/`) i server (`server/`)

Tehnologija je u `TEHNOLOGIJA.md`.

## Pravila za sve taskove

- Sve besplatno, bez API ključeva i plaćenih servisa.
- Igra radi bez interneta. Nema CDN-ova, fontovi su lokalni.
- Područje: `BBOX_EXYU = { west: 13.3, south: 40.8, east: 23.1, north: 46.9 }`.
- 5 rundi dnevno (`ROUNDS_PER_DAY = 5`). Bodovi `round(5000 · e^(−d/150))`, `SCORE_MAX = 5000`, `SCORE_K_KM = 150`.
- Isti dan = ista pitanja za sve. `LAUNCH_DATE = "2027-04-19"` je dan broj 1.
- Jedan pokušaj po računalu na dan (vidi dizajn, točka 4.1).
- Tekst u igri na hrvatskom: naslov "Gdje?", gumbi "Kreni" i "Označi mjesto".
- U igru ulaze samo pitanja s `verified` = true.
- Atribucija OpenStreetMap i GeoNames mora se vidjeti u igri.
- Bez `crypto.subtle` i bez samog `navigator.clipboard` (preko `http` ne rade).
- `.pmtiles` datoteke ne idu u git.

Kako radimo svaki task: prvo test koji pada, onda kod, onda test mora proći, onda commit.

## Posebno paziti

1. Igra počne prije ponoći i nastavi se poslije: ostaje stari dan do kraja (Task 5).
2. Refresh usred runde s pinom: pin se vrati, nema novog pokušaja (Task 5).
3. Imena koja se ponavljaju ("Novo Selo", "Gradac"): izbaciti ili dodati općinu (Task 10).
4. Ako `localStorage` ne radi (privatni prozor), igra radi, ali se pokaže upozorenje (Task 5, 9).
5. Ako ima manje od 5 provjerenih pitanja: jasna greška, a ne beskonačna petlja (Task 4).

---

### Task 1: Struktura i konstante

Datoteke: `index.html`, `src/main.js`, `src/config.js`, `.gitignore`, `README.md`, `requirements-dev.txt`, `tests/assert.js`, `tests/index.html`, `tests/run_js_tests.py`, `tests/test_js.py`, `tests/config.test.js`.

`src/config.js` izvozi `BBOX_EXYU`, `ROUNDS_PER_DAY`, `SCORE_MAX`, `SCORE_K_KM`, `LAUNCH_DATE`, `LABELS_MODES`, `LABELS_DURING_GUESS = "major"`.

1. Test `config.test.js`: 5 rundi, faktor 150, okvir karte.
2. `python tests/run_js_tests.py` mora pasti (nema `config.js`).
3. Napraviti mape, `config.js`, `main.js`, `index.html`.
4. Testovi prolaze, i preko `python -m pytest`.
5. Commit.

### Task 2: Udaljenost i bodovi

Datoteke: `src/geo/distance.js`, `src/game/scoring.js`, testovi `tests/distance.test.js`, `tests/scoring.test.js`.

- `distanceKm(a, b)`: udaljenost dviju točaka `{lat, lon}` u km (haversine, R = 6371).
- `scoreForDistance(km)`: bodovi. Za negativno ili `NaN` baca `RangeError`.

Testovi: ista točka je 0 km; od (0,0) do (0,1) je 111.19 km (±0.1); Zagreb (45.815, 15.982) do Beograda (44.787, 20.449) je između 360 i 375 km (zračna linija je oko 368 km; prvo je pisalo 380–400, što je bliže udaljenosti cestom); 0 km daje 5000; 150 km daje 1839; 2000 km daje 0; 10 km daje više od 11 km; -1 i `NaN` bacaju `RangeError`.

### Task 3: Pitanja, provjera, CSV u JSON

Datoteke: `scripts/validate_questions.py`, `scripts/build_questions.py`, `data/questions/sample.csv` (20 geo + 5 pop), test `tests/test_validate_questions.py`.

`sample.csv` ima samo formalne primjere za testiranje. Prava pitanja (memovi, out of pocket) zna samo tim i ne idu u git, vidi dizajn, točka 6.1.

- `validate_questions(rows)` vraća `(valid, errors)`. Svaka greška počinje s `id` retka i imenom polja.
- `build_questions.py` čita sve `data/questions/*.csv`, nepoznate kolone preskače, piše `src/data/questions.json`. Ako ima grešaka, ispiše ih i izađe s kodom 1.

Testovi: dobar redak prolazi; isti `id` dvaput je greška; `id` mora biti kao `geo-0001` (`^(geo|pop|meme)-\d{4,}$`); `text` 5–200 znakova; Budimpešta (47.50, 19.04) odbijena zbog širine, Sofija (42.70, 23.32) zbog dužine; `difficulty` samo 1–3; `source` obavezan i pravi `http(s)` link kad kategorija nije `geo`; `verified` prima `"true"` i `"false"`; zarez unutar navodnika u CSV-u se dobro pročita.

### Task 4: Pitanja za svaki dan

Datoteka: `src/game/daily.js`, test `tests/daily.test.js`.

- `toDateKey(date)`: lokalni datum kao `"YYYY-MM-DD"`.
- `dayIndex(dateKey)`: koliko je dana prošlo od `LAUNCH_DATE` (najmanje 0).
- `pickDaily(bank, dateKey, count = 5)`: 5 pitanja za taj dan.

Kako `pickDaily` bira: uzme samo provjerena pitanja, poreda ih po `id`. Pitanja se izmiješaju jednom po "ciklusu" (Fisher–Yates s generatorom mulberry32, a sjeme je FNV-1a hash teksta `"cycle:" + broj ciklusa`). Svaki dan uzme sljedećih 5. Ako je provjerenih manje od 5, baca `Error("Premalo provjerenih pitanja")`.

Testovi (20 provjerenih pitanja): isti ulaz daje isti izlaz; 5 različitih pitanja na dan; dani 0–3 zajedno daju svih 20; dani 0 i 1 nemaju zajedničkih; neprovjerena nikad ne ulaze; s 4 provjerena baca grešku; `toDateKey(new Date(2027, 3, 19, 23, 59))` je `"2027-04-19"`; `dayIndex("2027-04-21")` je 2; `dayIndex("2027-04-01")` je 0.

### Task 5: Sesija i zaključavanje

Datoteke: `src/game/session.js`, `src/game/storage.js`, test `tests/session.test.js`.

- `createStore()`: vraća `{ store, persistent }`. Ako `localStorage` ne radi, koristi memoriju i `persistent: false`.
- `DailySession.load(dateKey, bank, store)` i na sesiji: `roundIndex`, `currentQuestion`, `pendingPin`, `results`, `totalScore`, `isFinished`, `placePin(p)`, `confirmGuess()`.
- Sprema se pod ključem `gdje:v1:<dateKey>`, zajedno s 5 pitanja tog dana.

Testovi: nova sesija ima rundu 0 i 0 bodova; pin + potvrda daje rezultat i rundu 1; potvrda bez pina baca "Nema pina"; nakon ponovnog učitavanja pin i runda ostaju; nakon 5 potvrda dan je gotov i ostaje gotov, a nova potvrda baca "Dan je završen"; pokvaren JSON u spremištu daje novu sesiju bez greške; spremište koje baca grešku ne ruši `placePin`.

### Task 6: Tekst za dijeljenje

Datoteka: `src/game/share.js`, test `tests/share.test.js`.

- `bandEmoji(km)`: 🟩 do 25 km, 🟨 do 100, 🟧 do 300, 🟥 više.
- `buildShareText(dateKey, results)`: npr. `"Gdje? #3\n12345/25000\n🟩🟨🟧🟥🟥"`.
- `copyText(text)`: kopira u međuspremnik. Preko `http` koristi skriveni `textarea` i `document.execCommand("copy")`. Vraća `false` ako ništa ne uspije.

Testovi: granice emojija (25, 26, 300, 301); `buildShareText("2027-04-21", ...)` počinje s `"Gdje? #3"`; bez `navigator.clipboard` se poziva `execCommand`.

### Task 7: Karta i server

Datoteke: `scripts/extract_map.py`, `server/serve.py`, `docs/MAPA.md`, `map/exyu.pmtiles` (ne ide u git), `map/fonts/`.

1. Skinuti `pmtiles` alat (go-pmtiles, za Pi verzija Linux arm64) i izmjeriti veličinu karte za zoom 10, 11, 12, 13 (`--dry-run`). Zapisati u `docs/MAPA.md`.
2. Stati i zajedno odlučiti zoom (`TILE_MAX_ZOOM`). Mora stati na Pi i u razumnu veličinu.
3. Izrezati kartu, skinuti fontove (moraju imati č ć š ž đ i ćirilicu).
4. `server/serve.py`: poslužuje datoteke i zna Range. Test: `curl -r 0-99` vraća `206`.

### Task 8: Prikaz karte

Datoteke: `src/map/style.js`, `src/map/mapView.js`, `vendor/` (MapLibre GL JS, pmtiles.js), test `tests/style.test.js`.

- `buildStyle(labels)`: stil karte za `"none"`, `"major"` ili `"all"`.
- `createMapView(container)`: karta s pinom (klik, povlačenje), prikazom rješenja i zumom do sela.

Testovi (bez crtanja): `"none"` nema slojeva s imenima mjesta, `"all"` ih ima, u `"major"` se imena vide samo do zooma 6.

### Task 9: Ekrani i tijek igre

Datoteke: `src/strings.js`, `src/ui/screens.js`, `src/styles/theme.css`, mijenja se `src/main.js`. Test `tests/screens.test.js`.

Početni ekran ("Kreni" ili "Nastavi"), igra ("Označi mjesto", "Sljedeće"), sažetak ("Kopiraj rezultat", "Danas si već odigrao. Novo izdanje sutra."). Upozorenje kad se napredak ne sprema.

Ručno isprobati: odigrati 5 rundi, refresh usred runde, refresh nakon kraja.

### Task 10: Geo pitanja iz GeoNamesa

Datoteke: `scripts/generate_geo_questions.py`, `data/questions/geo-generated.csv`, test `tests/test_generate_geo.py`.

Iz GeoNames podataka za HR, SI, BA, RS, ME, MK, XK uzmemo naselja. Težina: 100 000+ stanovnika je 1, 10 000+ je 2, ostalo 3. Imena koja se ponavljaju izbaciti ili dodati općinu. Ručno provjeriti 30 nasumičnih pitanja na OpenStreetMapu.

### Task 11: Pop/meme pitanja i statistika

Datoteke: `scripts/import_research.py`, `scripts/question_stats.py`, `docs/PITANJA.md`, `data/questions/pop-curated.csv`.

Uvoz pitanja iz istraživanja (svako s izvorom), `verified` je uvijek false dok ga netko drugi ne provjeri. Statistika ispisuje broj pitanja po kategoriji, težini i provjeri.

Ovo su prava pitanja za igru, više memovi nego formalna pitanja. Zna ih samo tim (iznenađenje za kraj), pa njihove CSV datoteke ne idu na GitHub. Statistika smije pokazati brojeve, ali ne i sama pitanja.

### Task 12: Izgled

`src/styles/theme.css` u stilu dokle.eu, bez kopiranja njihovih slika i koda.

### Task 13: Pokretanje na Raspberry Piju

`docs/POKRETANJE-PI.md`: kako na Pi 5 (Raspberry Pi OS 64-bit, i bez ekrana) pokrenuti `server/serve.py` na portu 8080, kako naći IP (`hostname -I`) i kako to otvoriti sa školskih računala. Proba: s drugog računala odigrati rundu, osvježiti, završiti dan.

### Task 14 (možda): server za zaključavanje

Samo ako se odlučimo. Server pamti tko je završio dan, pa se brava ne može zaobići brisanjem podataka.

### Task 15: Završna provjera

Svi testovi prolaze. Barem 1000 geo i 100 provjerenih pop/meme pitanja (ili koliko se dogovorimo). Igra radi s isključenim internetom. Atribucije se vide. Tag `v0.1`.
