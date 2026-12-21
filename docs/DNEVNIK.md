# Programerski dnevnik

Piše Roko. Upisujem što smo napravili taj dan, koji su bili problemi i kako smo ih riješili. Ako problema nije bilo, tako i napišem. Stare zapise ne diram, ako sam nešto krivo napisao, ispravak ide u novi zapis.

## 2026-12-02 (srijeda, škola + doma)
Na satu (2 sata) smo se dogovorili oko igre: 5 pitanja dnevno, pin na kartu ex-YU, bodovi po udaljenosti. Server će se vrtiti na Raspberry Piju 5 u školi. Odlučili smo da radimo samo u Pythonu i JS-u jer Node nitko ne zna. Matej je bilježio i doma napisao `docs/gdje-dizajn.md`. Nikola je krenuo s planom.

Doma sam napravio git repo i commitao Matejev dizajn.

Problemi: prvi `git commit` je pao s `fatal: unable to auto-detect email address`. Nisam imao postavljen `user.name` i `user.email`. Postavio sam ih s `git config` i onda je prošlo.
Provjera: `git log --oneline` -> 1 commit.
Dalje: plan po taskovima (Matej) i rokovi (Nikola).

## 2026-12-03 (četvrtak, doma)
Matej je poslao `docs/gdje-plan.md` (svi taskovi od 1 do 15) i `docs/TEHNOLOGIJA.md`. Nikola je poslao `docs/PLAN-RADA.md` s rokovima. Za datume praznika je gledao odluku ministarstva za 2026./2027. Ja sam to samo commitao.

Odluka: `LAUNCH_DATE` (prvi dan igre) je 19.4.2027., kad počinje beta. Prije toga igra ionako neće biti gotova.
Problemi: nije bilo.
Dalje: Task 1. Ja radim testove, Patrik konstante i stranicu.

## 2026-12-04 (petak, doma)
Radio sam sustav za JS testove: `tests/assert.js` (naš mali assert jer ne koristimo npm), `tests/index.html` koji pokrene sve testove, `tests/run_js_tests.py` koji otvori tu stranicu u Chromeu bez prozora (Playwright) i `tests/test_js.py` da i `pytest` pokrene JS testove. Napisao sam i `tests/config.test.js`, iako `config.js` još ne postoji.

Problemi: `python3 -m pip install pytest` -> `No module named pip`. Napravio sam virtualno okruženje (`python3 -m venv .venv`) i tamo instalirao `pytest` i `playwright`. Verzije sam zapisao u `requirements-dev.txt`. Playwright koristi Chrome koji je već instaliran (`channel="chrome"`), pa ne treba skidati njegov preglednik.
Provjera: `.venv/bin/python tests/run_js_tests.py` -> `FAIL ./config.test.js > (load)`, izlazni kod 1. Tako i treba biti dok Patrik ne napravi `config.js`.
Dalje: Patrik radi `src/config.js`.

## 2026-12-05 (subota, doma)
Patrik je napravio `src/config.js`, `src/main.js`, `index.html` i `.gitignore` i poslao mi ih. Ubacio sam ih i pokrenuo testove. Napravili smo i prazne mape `vendor/`, `server/`, `scripts/`, `data/questions/` (s `.gitkeep` da ih git spremi).

Problemi: nije bilo.
Provjera: `.venv/bin/python tests/run_js_tests.py` -> `6 passed, 0 failed`; `.venv/bin/python -m pytest -q` -> `1 passed`. `index.html` preko `python3 -m http.server` pokazuje "Gdje? 5 rundi dnevno. Igra je još u izradi."
Dalje: Nikola da pokrene testove kod sebe.

## 2026-12-06 (nedjelja, doma)
Poslao sam Nikoli projekt kao zip (repo još nije na GitHubu). Napravio je `.venv` po README-u i pokrenuo testove. Kod njega sve prolazi. Matej je napisao `README.md`. Petar je pročitao kako izgledaju GeoNames podaci i licencu (CC BY 4.0, treba atribucija). To smo dodali u README.

Problemi: nije bilo.
Provjera (Nikola): `python -m pytest -q` -> `1 passed`.
Dalje: izvještaj za utorak.

## 2026-12-07 (ponedjeljak, doma)
Matej je napisao `docs/IZVJESTAJI.md` s izvještajem za prvu provjeru. Prošli smo ga preko poruka i dogovorili što tko pokazuje sutra. Ja pokazujem testove, Nikola plan.

Problemi: nije bilo.
Dalje: provjera 8.12. Poslije toga Task 2 (Patrik) i Task 3 (ja).

## 2026-12-08 (utorak, škola, prva provjera)
Prva provjera. Pokazali smo dizajn, plan rada i testove (`python -m pytest` -> `1 passed`, `tests/run_js_tests.py` -> `6 passed, 0 failed`). Nikola je objasnio raspored do svibnja. Isti dan smo repo pushali na GitHub.

Na drugom satu smo podijelili posao za razdoblje 2: Patrik Task 2 i početak Taska 4, ja testove za to i Task 3, Petar pitanja za `sample.csv`, Nikola pokreće testove i pomaže Petru, Matej README i izvještaj.
Problemi: nije bilo.

## 2026-12-09 (srijeda, doma)
Napisao sam testove za Task 2 (`tests/distance.test.js`, `tests/scoring.test.js`) po planu i dodao ih u `tests/index.html`. Patrik još nije poslao kod.
Provjera: `.venv/bin/python tests/run_js_tests.py` -> `6 passed, 2 failed`. Obje datoteke padaju na `(load)` jer `distance.js` i `scoring.js` ne postoje. Tako i treba.
Dalje: Patrik piše `src/geo/distance.js` i `src/game/scoring.js`.

## 2026-12-10 (četvrtak, doma)
Patrik je poslao `distance.js` (haversine formula) i `scoring.js`. Nikola je pokrenuo testove.

Problemi: pao je jedan test: `FAIL ./distance.test.js > Zagreb - Beograd je između 380 i 400 km: dobiveno 367.539...`. Prvo smo mislili da Patrikova formula ne valja, ali ostali testovi za udaljenost prolaze (ista točka 0 km, 1° na ekvatoru 111.19 km). Provjerio sam na kalkulatoru udaljenosti na internetu: zračna linija Zagreb–Beograd je stvarno oko 368 km. Kriv je bio raspon u planu, 380–400 je više kao udaljenost cestom. Promijenio sam test na 360–375, a Matej je ispravio `docs/gdje-plan.md`.
Provjera (Nikola): `python tests/run_js_tests.py` -> `15 passed, 0 failed`.
Dalje: Task 3.

## 2026-12-12 (subota, doma)
Krenuo sam s Taskom 3. Napisao sam testove `tests/test_validate_questions.py` (13 testova, sve što piše u planu) i `data/questions/sample.csv` koji ima samo zaglavlje. U njega će Petar upisivati pitanja.

Odluka: pitanja pišemo u CSV, ne odmah u JSON, jer CSV Petar može otvoriti u tabličnom programu, a JSON je lako pokvariti jednim zarezom.
Provjera: `.venv/bin/python -m pytest -q` -> greška kod učitavanja `tests/test_validate_questions.py`: `No module named 'build_questions'`. Skripte još ne postoje, pa je to očekivano.
Dalje: `scripts/validate_questions.py` i `scripts/build_questions.py`.

## 2026-12-13 (nedjelja, doma)
Nikola je probao testove na Raspberry Piju 5 (Raspberry Pi OS 64-bit, bez ekrana, spojen preko SSH-a), jer će tamo biti server. Napravio je `.venv` i instalirao pakete po README-u.

Problemi: `python3 tests/run_js_tests.py` je pao s `Chromium distribution 'chrome' is not found`. Google Chrome ne postoji za Linux na ARM-u, a mi smo u `run_js_tests.py` tražili baš Chrome. Dodao sam funkciju `_launch_browser`: prvo proba Chrome, a ako ga nema, uzme Playwrightov Chromium. Nikola je na Piju jednom pokrenuo `python3 -m playwright install --with-deps chromium`.
Provjera (Nikola, na Piju): `python3 tests/run_js_tests.py` -> `15 passed, 0 failed`. Kod mene i dalje ide preko Chromea: `15 passed, 0 failed`.
Dalje: skripte za pitanja.

## 2026-12-14 (ponedjeljak, doma)
Napisao sam `scripts/validate_questions.py` (provjera svakog retka: id, tekst, koordinate unutar okvira karte, težina, izvor, true/false) i `scripts/build_questions.py` (čita sve `data/questions/*.csv` i piše `src/data/questions.json`; ako ima grešaka, ispiše ih i izađe s kodom 1).

Odluka: okvir karte je sad zapisan na dva mjesta, u `src/config.js` i u `validate_questions.py`, jer Python ne može čitati JS datoteku. Uz oba je komentar da se mijenjaju zajedno. `questions.json` ne ide u git, jer se uvijek napravi iz CSV-a.
Problemi: nije bilo.
Provjera: `.venv/bin/python -m pytest -q` -> `14 passed`; `python3 scripts/build_questions.py` -> `0 pitanja -> src/data/questions.json` (`sample.csv` je još prazan). Probao sam i s jednim namjerno krivim retkom (Budimpešta bez izvora) -> ispisao je `lat` i `source` grešku, izlazni kod 1.
Dalje: Task 4.

## 2026-12-16 (srijeda, škola)
Na satu su Nikola i Petar prošli kroz upute za pitanja koje sam Petru poslao: CSV kolone, kako se koordinate uzmu s OpenStreetMapa i pravila za pop pitanja. Petar je krenuo s geo pitanjima. S Patrikom sam dogovorio početak Taska 4: on piše `toDateKey` i `dayIndex`, ja testove. Matej je pitao kako se pokreće `build_questions.py`, da to upiše u README.

Ponovili smo ono što smo od početka govorili: pitanja u dokumentaciji i testovima su samo formalni primjeri, a prava pitanja će biti više kao memovi, out of pocket. Zna ih samo tim i iznenađenje su za kraj. Zato sam u `.gitignore` dodao da se od CSV-ova u `data/questions/` u git sprema samo `sample.csv` s primjerima, a Matej je to napisao u dizajn (točka 6.1) i plan.
Odluka: prava pitanja idu u posebnu datoteku (npr. `data/questions/tajna.csv`) koju git ne vidi, a na Pi se kopira ručno.
Problemi: nije bilo.

## 2026-12-17 (četvrtak, doma)
Napisao sam testove `tests/daily.test.js` (6 testova) i dodao ih u `tests/index.html`.

Problemi: u prvom testu sam napisao `new Date(2027, 4, 19)` za 19. travnja, ali u JS-u mjeseci idu od 0, pa je to 19. svibnja. Primijetio sam kad sam testu dodavao komentar. Ispravio sam na `new Date(2027, 3, 19, 23, 59)` i ostavio komentar u testu da se to ne ponovi.
Provjera: `.venv/bin/python tests/run_js_tests.py` -> `15 passed, 1 failed` (`./daily.test.js > (load)`, `daily.js` još ne postoji).

## 2026-12-18 (petak, doma)
Patrik je poslao `src/game/daily.js` s `toDateKey` i `dayIndex`. `dayIndex` računa razliku u UTC-u, da prelazak na ljetno vrijeme ne pomakne broj dana. Nikola je pokrenuo sve testove.
Problemi: nije bilo.
Provjera (Nikola): `python -m pytest -q` -> `14 passed`; `python tests/run_js_tests.py` -> `21 passed, 0 failed`.
Dalje: `pickDaily` u razdoblju 3.

## 2026-12-19 (subota, doma)
Matej je ažurirao `README.md`: Chromium na Piju, kako se rade pitanja (`build_questions.py`).
Problemi: nije bilo.

## 2026-12-20 (nedjelja, doma)
Nikola je ažurirao `docs/PLAN-RADA.md` (dio "Promjene plana"): razdoblje 2 je išlo po planu, `pickDaily` ostaje za razdoblje 3, a Petrova pitanja još nisu gotova.
Problemi: nije bilo.

## 2026-12-21 (ponedjeljak, doma)
Matej je napisao izvještaj za drugu provjeru. Dogovorili smo da sutra ja pokazujem testove i provjeru pitanja s krivim retkom, Patrik bodove, a Nikola plan.

U `data/questions/sample.csv` je upisano prvih 25 pitanja (5 geo, 10 pop, 10 meme), da profesor vidi kako će pitanja izgledati. Svako pitanje ima izvor (Wikipedia), a koordinate su provjerene na OpenStreetMapu.
Problemi: dvije lokacije su bile pomaknute. Kringa je bila oko 5 km sjevernije, a kod Jamnice su koordinate bile za centar Pisarovine, iako je punionica u Jamnici Pisarovinskoj. Ispravljeno po OSM-u. Za bunker ARK D-0, kanjon Rugovu i kućicu na Drini stavljene su koordinate samog mjesta, a ne obližnjeg grada.
Odluka: sva pitanja imaju `verified=true` već sada, a Nikola ih još provjerava. Ona koja ne prođu izbacit ćemo ili staviti na `false`. Plan je tražio 20 geo + 5 pop, ali ovaj set ima više pop i meme pitanja, jer bolje pokazuje kakva će pitanja biti u igri.
Provjera: `python3 scripts/build_questions.py` -> `25 pitanja -> src/data/questions.json`.
Dalje: provjera 22.12., onda praznici do 5.1.
