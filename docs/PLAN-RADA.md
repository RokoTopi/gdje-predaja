# Gdje? Plan rada i rokovi

Piše: Nikola. Plan je cilj, nije zapis. Ako nešto kasni ili ide drugačije, mijenjam plan, a razlog ide u dnevnik.

## Tko što radi

- Roko: najviše koda, i kod za testove.
- Patrik: kod (logika igre, ekrani, izgled).
- Petar: kod i pitanja. Specijalizira se za pitanja (CSV, provjera lokacija). Prava pitanja (memovi, out of pocket) zna samo tim i ona su iznenađenje za kraj, vidi `gdje-dizajn.md`, točka 6.1.
- Nikola (ja): plan i rokovi, pokrećem testove i javljam što pada, pomažem Petru s kodom.
- Matej: dokumentacija i izvještaji za provjere.

## Vrijeme

- Krenuli smo 2.12.2026. Rok je 31.5.2027.
- U školi imamo 2 sata (2 × 45 min) tjedno. Kad smo popodne, to je srijeda, a kad smo ujutro, utorak.
- Ostalo radimo doma, svatko okvirno 1–2 h tjedno.
- Provjere su svaka 2 tjedna, u utorak u jutarnjem tjednu. Prva je 8.12.2026.
- Praznici (Odluka ministarstva za 2026./2027.):
  - zimski: 24.12.2026.–5.1.2027., nastava od 7.1.
  - zimski, drugi dio: 22.2.–26.2.2027., nastava od 1.3.
  - proljetni: 25.3.–2.4.2027., nastava od 5.4.
- Datume provjera poslije praznika računao sam kao da se smjene samo nastave mijenjati svaki tjedan. To još treba provjeriti u školi.

## Razdoblja

| # | Razdoblje | Provjera | Što radimo | Što pokazujemo |
|---|---|---|---|---|
| 1 | 2.12.–8.12.2026. | uto 8.12. | plan, dokumentacija, Task 1 | plan, dizajn, struktura projekta, testovi rade |
| 2 | 9.12.–22.12. | uto 22.12. | Task 2, Task 3, početak Taska 4 | bodovi po udaljenosti, provjera pitanja i CSV u JSON |
| 3 | 23.12.–19.1.2027. | uto 19.1. | ostatak Taska 4, Task 5 (praznici do 5.1.) | ista pitanja za isti dan, refresh nastavlja rundu |
| 4 | 20.1.–2.2. | uto 2.2. | Task 6, Task 7 | tekst za dijeljenje, veličina karte, server vraća `206` |
| 5 | 3.2.–16.2. | uto 16.2. | Task 8 | karta u pregledniku bez interneta, pin |
| 6 | 17.2.–2.3. | uto 2.3. | početak Taska 9 (praznici 22.–26.2.) | prvi ekrani |
| 7 | 3.3.–16.3. | uto 16.3. | ostatak Taska 9, početak Taska 10 | prva verzija koja se može igrati |
| 8 | 17.3.–13.4. | uto 13.4. | Task 10, Task 11 (praznici 25.3.–2.4.) | više od 1000 geo pitanja, pop pitanja, statistika |
| 9 | 14.4.–27.4. | uto 27.4. | Task 12, Task 13, beta od 19.4. | igra na Raspberry Piju u školi, novi izgled |
| 10 | 28.4.–11.5. | uto 11.5. | beta, ispravci, faktor bodova, odluka o Tasku 14 | popis grešaka i što je popravljeno |
| 11 | 12.5.–25.5. | uto 25.5. | samo ispravci, Task 15 | završna verzija (rok 31.5.) |

## Tko radi koji task

| Task | Tko | Procjena |
|---|---|---|
| 1 Struktura i konstante | Roko (testovi), Patrik (konstante, stranica) | 3 h |
| 2 Udaljenost i bodovi | Patrik, testove piše Roko | 2 h |
| 3 Pitanja, provjera, CSV u JSON | Roko (kod), Petar (pitanja) | 5 h |
| 4 Pitanja za svaki dan | Patrik, testove piše Roko | 3 h |
| 5 Sesija i zaključavanje | Roko | 5 h |
| 6 Tekst za dijeljenje | Patrik | 2 h |
| 7 Karta i server | Roko (server), Petar i ja (mjerenje karte) | 5 h |
| 8 Prikaz karte | Roko, Patrik | 8 h |
| 9 Ekrani | Roko, Patrik | 8 h |
| 10 Geo pitanja | Roko (skripta), Petar (provjera) | 6 h |
| 11 Pop/meme pitanja | Petar, ja pomažem | 4 h |
| 12 Izgled | Patrik | 3 h |
| 13 Raspberry Pi | Roko i ja | 4 h |
| 14 Server za zaključavanje | samo ako stignemo | 6 h |
| 15 Završna provjera | svi | 3 h |

Testove nakon svakog taska pokrećem ja na svom računalu. Kad nešto padne, javim onome tko je pisao kod. Dokumentaciju i izvještaje za svaku provjeru piše Matej.

## Ako kasnimo, režemo ovim redom

1. Task 14 (ostaje meka brava).
2. Manje pop/meme pitanja (50 umjesto 100).
3. Task 12 samo osnovno (boje u CSS varijablama).

## Naredbe na Raspberry Piju (Raspberry Pi OS 64-bit)

| Što | Naredba |
|---|---|
| testovi | `python3 -m pytest` i `python3 tests/run_js_tests.py` |
| server | `python3 server/serve.py` (port 8080, sluša na svim adresama) |
| IP adresa Pija | `hostname -I` |
| provjera Range-a | `curl -s -r 0-99 -o /dev/null -w "%{http_code}" http://localhost:8080/map/exyu.pmtiles` treba dati `206` |
| vatrozid | Raspberry Pi OS ga nema uključenog. Ako je uključen `ufw`: `sudo ufw allow 8080/tcp` |
| pmtiles | Linux arm64 verzija s GitHuba (go-pmtiles), provjeriti u Tasku 7 |

Testove smo probali na Piju 13.12. (vidi dnevnik). Ostalo još nismo, probat ćemo u tasku gdje treba.

## Promjene plana

- 20.12.2026. Razdoblje 2 je išlo po planu: Task 2 i Task 3 (kod) su gotovi, od Taska 4 su gotovi `toDateKey` i `dayIndex`. `pickDaily` je ostao za razdoblje 3, kako je i bilo planirano.
- 20.12.2026. Petrova pitanja za `sample.csv` (20 geo + 5 pop) još nisu gotova. Radi ih po uputama koje je dobio na satu 16.12. Kad ih pošalje, ja ih provjeravam i tek onda stavljam `verified=true`. Prebacujemo ih u razdoblje 3. Ne smetaju ostalom, jer se `pickDaily` može testirati i s izmišljenim pitanjima u testu.
- 20.12.2026. Testovi rade i na Raspberry Piju (s Chromiumom umjesto Chromea), pa ćemo ih tamo pokretati prije svake provjere.
