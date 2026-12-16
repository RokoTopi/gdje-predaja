# Gdje? Dizajn igre

Piše: Matej. Ovo smo dogovorili na satu 2.12.2026. Što još nije odlučeno, piše na kraju.

## 1. Ideja

Na odmorima i kad nemamo što raditi svi skrolaju po mobitelu. Htjeli smo napraviti nešto što možemo igrati zajedno i usporediti tko je bolji. Igra je kao GeoGuessr, samo jednostavnija: svaki dan 5 pitanja, na karti označiš gdje misliš da je to mjesto i dobiješ bodove po udaljenosti.

Dio pitanja je čista geografija (gradovi, sela, rijeke), a dio je pop-kultura koju svi znamo: memovi, youtuberi, poznati događaji. Zasad je igra samo za nas i razred, a ako bude dobra, možda je kasnije objavimo.

## 2. Što hoćemo i što ne

Hoćemo:
- da radi bez interneta
- da ne košta ništa (samo besplatni alati i podaci)
- zoom kotačićem miša sve do sela
- puno pitanja
- izgled kao dokle.eu (tamno, žuta tabla s imenom)

Zasad nam ne treba: prijava i računi, zajednička rang-lista, aplikacija za mobitel, domena.

Ne smije: tražiti instalaciju na računalima na kojima se igra, imati krive lokacije, koristiti nešto što bi kasnije spriječilo objavu.

## 3. Kako radi

Web stranica s kartom. Nema pravog backenda, samo mali Python server koji poslužuje datoteke.

Za igranje u školi server se vrti na **Raspberry Pi 5** (Raspberry Pi OS 64-bit, može i bez ekrana). Pi je spojen u školsku mrežu, a svatko na svom računalu otvori `http://IP-od-Pija:8080`. Ništa se ne instalira na školska računala, dovoljan je preglednik.

## 4. Pravila igre

- 5 rundi dnevno. Svi isti dan dobiju ista pitanja (bira se po datumu, ne treba server).
- Bodovi: 5000 · e^(−d / 150 km), zaokruženo. Najviše 25 000 na dan. Broj 150 možemo promijeniti kad vidimo kako ide.
- Pin staviš klikom na kartu ili povučeš ikonu pina. Možeš ga micati dok ne stisneš "Označi mjesto".
- Nakon toga se vidi pravo mjesto, crta do tvog pina, udaljenost i bodovi. Na kraju dana zbroj i tekst koji možeš poslati drugima.

### 4.1 Jedan pokušaj na dan

- Stanje se sprema nakon svakog poteza. Ako osvježiš stranicu ili zatvoriš preglednik, nastavljaš istu rundu s istim pinom. Potvrđenu rundu ne možeš ponoviti.
- Kad završiš dan, na tom računalu je gotovo do sutra. Vidi se samo rezultat.
- Novi dan počinje u ponoć po satu računala.
- Ovo se može zaobići (obrisati podatke preglednika, privatni prozor, drugi preglednik, promijeniti sat). Zovemo to "meka brava". Pravu zaštitu bi dao server koji pamti tko je igrao (Task 14, odlučujemo kasnije).

## 5. Karta

- Područje: Slovenija, Hrvatska, BiH, Srbija, Crna Gora, Kosovo, Sjeverna Makedonija. Okvir: dužina 13.3–23.1, širina 40.8–46.9.
- Karta je iz OpenStreetMapa (Protomaps), izrezana u jednu `.pmtiles` datoteku. Što veći zoom, to veća datoteka, pa prvo izmjerimo pa odlučimo.
- Sve je lokalno, i fontovi za imena mjesta. Bez CDN-ova.
- Imena mjesta: ako karta pokazuje sva imena, na pitanje "Gdje je Mostar?" samo tražiš natpis. Zato dok pogađaš vidiš samo države i velike gradove ("major"), a sva imena tek kod rješenja. To se mijenja u `src/config.js`.

## 6. Pitanja

- Geografska pitanja radi skripta iz GeoNames podataka, tako da su koordinate točne, a ne napamet. Imena koja se ponavljaju ("Novo Selo") izbacujemo ili dodamo općinu. Težina ovisi o tome koliko je mjesto veliko.
- Pop i meme pitanja svako ima izvor (link) i mjesto koje se može provjeriti. U igru ulaze samo ona s `verified=true`, a to stavlja netko drugi, ne onaj tko je pitanje napisao.
- Pravila: samo javne osobe i događaji koji su javno poznati. Nema privatnih osoba, maloljetnika, kućnih adresa ni neprovjerenih optužbi. Psovke su ok, ali ih označimo s `offensive=true` da ih možemo isključiti.
- CSV kolone: `id,text,placeName,lat,lon,category,difficulty,source,verified,offensive,note` (category: geo/pop/meme, difficulty: 1–3).

### 6.1 Prava pitanja nisu "normalna" (da se zna)

Ovo nije novo, tako je od početka, ali pišemo jasnije da ne bude zabune:
- Pitanja koja se spominju u dokumentaciji i testovima ("Gdje je Mostar?", "Gdje je Split?") su samo **formalni primjeri** da se vidi kako sustav radi. To nisu prava pitanja iz igre.
- Prava pitanja neće biti obična geografija. Bit će više kao **memovi, out of pocket** pitanja: stvari s interneta koje svi znamo i kojima ćemo se smijati.
- Prava pitanja zna **samo tim**. To je iznenađenje za kraj, pa ne idu na GitHub ni u dokumentaciju (vidi `.gitignore`). U repou je samo `data/questions/sample.csv` s formalnim primjerima.
- Pravila iz točke 6 vrijede i za njih: samo javne osobe i javno poznate stvari, bez privatnih osoba, maloljetnika, adresa i neprovjerenih optužbi, a psovke se označe s `offensive=true`.

## 7. Izgled

Tamna podloga, naslov kao žuta tabla s imenom mjesta, zeleni gumb sa žutim rubom, mono font. Ideja je s dokle.eu, ali njihove slike i kod ne kopiramo.

## 8. Na što paziti

- Svi moraju koristiti isti URL, jer preglednik sprema napredak po adresi. Druga adresa = kao da je novo računalo.
- Preko lokalne mreže je `http`, a ne `https`, pa kopiranje u međuspremnik (`navigator.clipboard`) ne radi. Treba rezervni način.
- Karta se čita u komadima (HTTP Range), pa server to mora znati (odgovor `206`).

## 9. Rizici

Karta može biti prevelika. Pitanja mogu imati krive lokacije. Pitanja o stvarnim ljudima treba dobro provjeriti. Meka brava se da zaobići. Školska mreža možda blokira port 8080.

## 10. Otvoreno

- točne boje i fontovi
- je li 150 dobar faktor za bodove
- radimo li server za zaključavanje (Task 14)
