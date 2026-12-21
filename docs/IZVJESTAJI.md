# Izvještaji za provjere

Piše: Matej. Svaka 2 tjedna (utorkom) pokazujemo što smo napravili. Ovdje ide samo ono što je stvarno napravljeno. Uzimam to iz dnevnika (`DNEVNIK.md`) i iz `git log`.

Predložak:
```
## Razdoblje N: DD.MM.–DD.MM.YYYY. (provjera DD.MM.)
Plan: (iz PLAN-RADA.md)
Napravljeno:
- Roko:
- Patrik:
- Petar:
- Nikola:
- Matej:
Što pokazujemo:
Dokazi: (commit, naredba)
Što nije išlo po planu:
Problemi:
Sljedeće razdoblje:
```

## Razdoblje 1: 2.12.–8.12.2026. (provjera 8.12.)
Plan: dokumentacija, plan rada i Task 1 (struktura projekta i testovi).

Napravljeno:
- Roko: sustav za testove (`tests/`), JS testovi se pokreću iz Pythona preko Playwrighta. Git repo.
- Patrik: konstante igre (`src/config.js`), početna stranica (`index.html`, `src/main.js`), `.gitignore`.
- Petar: pročitao kako izgledaju GeoNames podaci i licencu, pomogao oko strukture mapa.
- Nikola: plan rada i rokovi (`docs/PLAN-RADA.md`), pokrenuo testove na svom računalu.
- Matej: dizajn igre, plan po taskovima, tehnologija, README, ovaj izvještaj.

Što pokazujemo:
- `docs/gdje-dizajn.md` i `docs/PLAN-RADA.md`
- `python -m pytest` -> `1 passed` i `python tests/run_js_tests.py` -> `6 passed, 0 failed`
- `index.html` u pregledniku

Dokazi: `git log --oneline` (commitovi od 2.12. do 7.12.), dnevnik.
Što nije išlo po planu: ništa, Task 1 je gotov.
Problemi: git bez imena i maila, Python bez pip-a. Oboje riješeno (vidi dnevnik 2.12. i 4.12.).
Sljedeće razdoblje: udaljenost i bodovi (Task 2), provjera pitanja i CSV u JSON (Task 3), početak Taska 4.

## Razdoblje 2: 9.12.–22.12.2026. (provjera 22.12.)
Plan: Task 2 (udaljenost i bodovi), Task 3 (provjera pitanja, CSV u JSON), početak Taska 4.

Napravljeno:
- Roko: testovi za Task 2 i Task 4, cijeli Task 3 (`scripts/validate_questions.py`, `scripts/build_questions.py`, 13 testova). JS testovi sad rade i bez Chromea.
- Patrik: `distanceKm` i `scoreForDistance` (Task 2), `toDateKey` i `dayIndex` (početak Taska 4).
- Petar: počeo pisati pitanja za `sample.csv` po uputama, još nisu gotova.
- Nikola: pokretao testove nakon svakog dijela, testove probao na Raspberry Piju, ažurirao plan.
- Matej: README (pitanja, Chromium), ispravak u planu (Zagreb–Beograd), ovaj izvještaj.

Što pokazujemo:
- `python -m pytest` -> `14 passed`
- `python tests/run_js_tests.py` -> `21 passed, 0 failed`
- `python3 scripts/build_questions.py` s krivim retkom -> ispiše grešku po polju, izlazni kod 1

Dokazi: `git log --oneline` (commitovi od 9.12. do 21.12.), dnevnik.
Što nije išlo po planu: Petrova pitanja (20 geo + 5 pop) nisu gotova, prebačena su u razdoblje 3. Plan je za razdoblje 2 tražio `questions.json` s 25 pitanja, a mi imamo skriptu koja radi, ali još bez pitanja.
Problemi: test Zagreb–Beograd je imao krivi raspon u planu (stvarno je oko 368 km). Na Piju nema Google Chromea, pa testovi sad koriste Chromium. Oboje riješeno (dnevnik 10.12. i 13.12.).
Napomena o pitanjima: primjeri u repou ("Gdje je Mostar?") su samo formalni. Prava pitanja nisu takva, bit će više kao memovi (out of pocket). Zna ih samo tim, jer su iznenađenje za kraj igre, pa ne idu na GitHub. To nije promjena plana, samo smo to sad jasno zapisali (dizajn, točka 6.1).
Sljedeće razdoblje: `pickDaily` (ostatak Taska 4), sesija i zaključavanje (Task 5), Petrova pitanja. Praznici od 24.12. do 5.1.
