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
