# W12 – Ellenőrzés és nyitott hibák

**Gazdája:** Süle Szilvia · **Indult:** 2026. november 24. · **Leadási határidő:** 2026. december 5. (szombat) 00:00

Ez a fájl a két korábbi ellenőrzési fájlt váltja fel. A régiek a repó történetében változatlanul megmaradnak, rögzített linkkel:
[W12_vizsgalati_osszefoglalo_SzS_2026-11-23.md](https://github.com/bandi137/w12-trendfigyelo/blob/0598356/eval/W12_vizsgalati_osszefoglalo_SzS_2026-11-23.md) ·
[errors.md](https://github.com/bandi137/w12-trendfigyelo/blob/0598356/eval/errors.md).
Az azóta kijavított hibák listája a [dokumentáció 6. pontjában](../W12_DOCUMENTATION.md#6-ismert-hibák-szükséges-módosítások-és-továbbfejlesztési-lehetőségek) van („Javítva”).

A fájl élő: a megállapítások dátummal kerülnek bele, a fájl neve nem változik. Így a dokumentáció mindig ugyanide hivatkozhat.

---

## 1. Tesztelési feladat (2026. november 25-től)

A november 23-i ellenőrzés óta változott részek kipróbálása **valódi adaton**. Az *Eredmény* oszlopba: **OK**, vagy **hiba** és egy rövid leírás (ha lehet, képernyőképpel a `screenshots/` mappába). A fájl a GitHub webes felületén szerkeszthető (ceruza ikon).

### 1.1. Előkészítés

| # | Mit csinálj | Mit kell látnod | Eredmény |
|---|---|---|---|
| E1 | Ha a 2. pont szerint **te** töltöd le az új adatot: nyisd meg a notebookot frissen a GitHubról (README: „Open in Colab”), majd **Runtime → Run all**. Ha András tölti le, előbb a megosztott mappát kell beállítani (2. pont), és csak utána futtatni. | Az 1. szakaszban `PER_MONTH = 3000`. A 2. szakasz hónaponként kiírja: „… 10/30 nap, N cikk”, végül „ÉÉÉÉ-HH N cikk letöltve”; a 12 hónap kb. 25–40 perc, összesen kb. 20–25 ezer cikk. A vektorizálás és a térkép egyszer teljesen újraszámolódik (néhány perc). Második futáskor minden a Drive-ról töltődik. | OK|
| E2 | Új kódcellában: `!cd /content/repo && python -m pytest -q` | `77 passed` (a figyelmeztetések nem számítanak). | OK|
| E3 | Nézd meg a jelentés fejlécében az „adat letöltve” dátumot, és a 6. szakasz (kiértékelés) figyelmeztetéseit. | Az új letöltés napja. Ha egy tesztkérdés várt cikke nincs az új adatban, a kiértékelés figyelmeztet; ezeket a kérdéseket írd ide (az `eval/kerdesek.csv` várt azonosítóját át kell nézni). | OK|

### 1.2. A felület védelme

| # | Mit csinálj | Mit kell látnod | Eredmény |
|---|---|---|---|
| V1 | A Colab 🔑 Secrets fülön kapcsold ki a notebook hozzáférését a `UI_PASSWORD`-höz, és futtasd a 7. szakaszt. | A cella hibaüzenettel leáll („A nyilvános felület jelszó nélkül nem indul el…”), nincs `gradio.live` link. | OK|
| V2 | Kapcsold vissza, és futtasd újra. | Bejelentkező ablak; `w12` + a jelszó után a felület betölt. | OK|

### 1.3. Kérdezz fül

| # | Mit csinálj | Mit kell látnod | Eredmény |
|---|---|---|---|
| K1 | Tegyél fel egy kérdést. | Kattintás után a gomb „⏳ Kérdezek…” lesz és letiltódik, a válasz helyén várakozó üzenet; a végén a gomb visszaáll. A fülön **nincs** térkép. | OK|
| K2 | „Csak ettől a hónaptól”: **2026-10**, „Hány cikket kapjon a modell”: **10**. | Minden forrás 2026-10-es. | OK|
| K3 | Angol kérdés „MI” vagy „van der Waals” szóval, a válasz nyelve **automatikus**, majd ugyanez **angol** beállítással. | Automatikusnál lehet magyar a válasz (ez az ismert korlát); „angol” választásnál angol. | OK|
| K4 | Egy témán kívüli kérdés (pl. „Mi Franciaország fővárosa?”). | Ha a válasz egyetlen forrásra sem hivatkozik, figyelmeztetés jelenik meg: „A válasz egyetlen átadott forrásra sem hivatkozik…”. | OK|
| K5 | Tegyél fel egy kérdést bekapcsolt „Hivatkozások tartalmi ellenőrzése” mellett. Olvasd el a választ és a hivatkozott absztraktokat (a forráslinkeken). | A válasz alatt: „Hivatkozások tartalmi ellenőrzése (N hivatkozott állítás): ✅ … · ⚠️ … · ❌ …”, alatta a részben vagy nem alátámasztott állítások indoklással. Egyetértesz-e az ítéletekkel? Az eltéréseket írd a 4. pontba (állítás, ítélet, a te véleményed). | |
| K6 | Ugyanez kikapcsolt jelölőnégyzettel, majd a közzétett jelentés kérdés–válasz kártyái. | Kikapcsolva nincs ellenőrzés (gyorsabb). A jelentésben a kártyán lenyitható „Hivatkozások tartalmi ellenőrzése” sor; ha van gyanús állítás, piros. | |

### 1.4. Tématérkép fül

| # | Mit csinálj | Mit kell látnod | Eredmény |
|---|---|---|---|
| T1 | A felület indulása után, a Kérdezz fülön feltett kérdés **előtt** nyisd meg a fület (a notebook 4. szakaszának kérdései nem számítanak). | „A kérdés és a források a tématérképen” jelölőnégyzet üres és szürke, nem választható. | OK|
| T2 | „Témák összehúzása”: **0**, majd **0,8** (a csúszka elengedése után a térkép újrarajzolódik). | 0-nál szétterülő, egymásba folyó felhő; 0,8-nál tömör foltok. A foltok helye és a térkép iránya nem változik. | OK|
| T3 | Tegyél fel két kérdést a Kérdezz fülön, majd gyere vissza. | A jelölőnégyzet aktív és bejelölt; a térképen a **legutóbbi** kérdés: ★, karikák, vonalak és „1”–„5” címkék. | OK|
| T4 | Vidd az egeret a címkékre és a karikákra. | Az „1.”–„5.” források címe és sorrendje megegyezik a Kérdezz fül forráslistájával. | OK|
| T5 | A térkép bal felső menüjében válts a másik kérdésre, majd „(egyik kérdés sem)”. | A csillag, a karikák és a címkék a kiválasztott kérdéshez váltanak, illetve eltűnnek. | OK|
| T6 | Vedd ki a pipát a jelölőnégyzetből. | A kérdések eltűnnek a térképről. | OK|
| T7 | A térkép alatti hónapcsúszkával válassz egy hónapot. | Az adott hónap pontjai kiemelődnek; a kérdés jelölései megmaradnak. | OK|

### 1.5. Trendek fül

| # | Mit csinálj | Mit kell látnod | Eredmény |
|---|---|---|---|
| R1 | „Témák számítása”, majd „Összefoglaló írása”. | Mindkettőnél „⏳ …” gomb és várakozó üzenet, a végén visszaáll. | OK|
| R3 | Nézd meg az 5. szakasz és a Trendek fül táblázatát. | Minden témának van „leírás”-a (egy mondat). Ha nincs, a notebook kiírja: „⚠ … témánál nincs leírás…”; ekkor a Drive-on a `valasz_temanevek.txt` tartalmát másold a 4. pontba. | OK|
| R4 | Olvasd el a Trendek fül és a közzétett jelentés Trendek részének bevezetőjét, és a grafikon alcímét. | A növekedés leírása kiírja a 0,5 százalékpontos simítást és a példát (1 % → 10 %: 7×, nem 10×). | OK|
| R2 | Olvasd el az összefoglalót. | Ismert hiba (nyitott): minőségi, ok-okozati állításokat tehet („olcsóbbá, okosabbá”). Ha ilyet látsz, másold ide. | |

### 1.5b. Kiértékelés fül

| # | Mit csinálj | Mit kell látnod | Eredmény |
|---|---|---|---|
| KI1 | Nyisd meg a fület, és olvasd el a bevezetőt. | Laikusként is érthető, mit mér a fül és hogyan olvasd az ábrát. Ami nem világos, ide. | OK|
| KI2 | „Kiértékelés futtatása”. | Összefoglaló mondat; négyzetrács két sorral (magyar, angol), a négyzetekben a jó cikk helye; táblázat a helyezésekkel. Egy négyzetre mutatva a kérdés és a várt cikk. A számok egyeznek a táblázattal. | OK|
| KI3 | Görgess le. | „A válaszok kézi pontozása”: 8 sáv, átlag 4,1; egy sávra mutatva az indoklás. | OK|
| KI4 | A közzétett jelentés Kiértékelés része, telefonon és sötét módban is. | Ugyanez a két ábra, olvashatóan; a táblázatban színes helyezésjelölők. | |

### 1.5c. Közzététel fül

| # | Mit csinálj | Mit kell látnod | Eredmény |
|---|---|---|---|
| P1 | Tegyél fel néhány kérdést (köztük egy próbakérdést), majd nyisd meg a Közzététel fület. | Minden kérdés jelölőnégyzettel, alapból kijelölve; mellette „notebook” vagy „felület”, és a hivatkozás-ellenőrzés eredménye (✅ ⚠️ ❌). A „Mind” és az „Egyik sem” gomb működik. | OK|
| P2 | Vedd ki a próbakérdést, és kérj előnézetet. | A letöltött jelentésben és a tématérkép kérdésmenüjében a próbakérdés nincs benne. Ha utána új kérdést teszel fel, az a listában alapból kijelölt, a kivett próbakérdés kivéve marad. | |
| P3 | Tegyél közzé kétszer egymás után (legalább egy perc különbséggel). | Az üzenet kiírja a kérdés–válaszok számát és az archív oldal nevét (pl. `2026-11-25_1712`). A jelentés „Korábbi jelentések” listájában mindkettő szerepel („2026-11-25 17:12”, „2026-11-25 17:14”), a korábbi nem íródott felül. A jelentés időpontja magyar idő. | OK|
| P4 | A Közzététel fül alján: „Archív jelentések törlése” → „Archívum listázása”, jelölj ki egy régi, felesleges archív jelentést, a megerősítés nélkül próbáld törölni, majd megerősítéssel. | Megerősítés nélkül nem töröl. Utána: „🗑 Törölve: …”, commit-link. 1–2 perc múlva a weboldal archívumlistájából eltűnt, és a megmaradó archív oldalakon sincs rá link. Ha bizonytalan vagy, mit törölj, egy próba-közzététel (P3) archív példányát töröld. | OK|

### 1.6. A közzétett jelentés (a Közzététel fül után, https://bandi137.github.io/w12-trendfigyelo/)

| # | Mit csinálj | Mit kell látnod | Eredmény |
|---|---|---|---|
| J1 | Kattints egy pontra a tématérképen. | Új lapon megnyílik a cikk az arXivon. | OK|
| J2 | A térkép bal felső menüje és a ▶ lejátszás. | A menü a kérdések között vált; a lejátszás végiglépteti a hónapokat („■ állj” megállítja). | OK|
| J3 | Telefonon (vagy keskeny ablakban). | A trendgrafikon alatt jelmagyarázat van, nem lóg ki; a térkép kitölti a szélességet, alatta nincs üres sáv; a kérdésválasztó a csúszka alatt van. | OK|
| J4 | Sötét módban (telefon vagy böngésző beállítás). | A térkép feliratai, a karikák, a címkék és a menü olvashatók. | OK|
| J5 | Méretezd át az ablakot széles → keskeny → széles. | A térkép egyszer sem marad üres. | OK|
| J6 | Olvasd el a Trendek és a Tématérkép bevezetőjét, és a térkép címét. | A Trendeknél: „Havonta legfeljebb 3000 cikk szerepel, a hónap minden napjáról…”. A térképnél a tengelyek magyarázata és a vektorok dimenziója (768); a címben „… cikk (a képen kb. 6000 pont, véletlen minta)”. | OK|

### 1.7. Dokumentáció

| # | Mit csinálj | Mit kell látnod | Eredmény |
|---|---|---|---|
| D1 | Olvasd át a [W12_DOCUMENTATION.md](../W12_DOCUMENTATION.md) 4.7. és 6. pontját. | Megegyezik azzal, amit a felületen és a jelentésben látsz. Ami nem, ide. | |

---

## 2. Az adatállomány: új, közös letöltés

**Előzmény.** A közzétett jelentések nem ugyanabból a letöltésből készültek, mert mindenki a saját Drive-ján tárolja az adatot:

| Jelentés | Ki tette közzé | Adat letöltve | A leggyorsabban növő téma |
|---|---|---|---|
| 2026-11-15, 2026-11-23 | Szilvia | 2026-11-12 | „Keresőoptimalizálás és értékelés”, 10,1× |
| 2026-11-24 | András | 2026-11-04 | „Bizonyítékalapú értékelés”, 9,25× |

Mindkettő a régi, havi 400 cikkes minta volt, amely csak a hónap utolsó napjait fedte le („400 cikk”-hiba). A kiértékelés (hit@1 0,60 · hit@5 0,80 · hit@10 0,80) mindkettőnél azonos.

**Döntés (2026. november 24.).** Az új kód napi bontásban tölt le, havonta legfeljebb 3000 cikket a hónap minden napjáról (a cs.CL-ben ez szinte a teljes havi anyag). A régi hónapok ezért mindkettőnknél újratöltődnének. Javaslat:

1. **Egyikünk tölt le** (E1) a saját Drive-jára, és a `MyDrive/W12_trendfigyelo` mappát megosztja a másikkal (szerkesztési joggal).
2. A másik a megosztott mappára parancsikont tesz a saját *Saját meghajtó*-jába (*Hozzáadás a Saját meghajtóhoz* / *Add shortcut to Drive*), ugyanazzal a névvel (`W12_trendfigyelo`); a saját régi mappáját előtte átnevezi (pl. `W12_trendfigyelo_regi`). Így a notebook útvonala változatlan, és mindketten ugyanazt az adatot használjuk.
3. A végleges jelentés és a dokumentáció számai ebből az egy letöltésből készülnek; a dátumát ide írjuk: **…**

---

## 2b. Új kiértékelés a közös adaton (2026. november 26-tól)

Az új `eval/kerdesek.csv`: 60 kérdés (30 magyar, 30 angol; ebből 20 a korábbi, 40 új). A korábbi kiértékelés (hit@5 = 0,80, 8 pontozott válasz) a régi, 4800 cikkes adatból készült, ezért újra kell futtatni.

**Az időablak.** Az adat az utolsó 12 lezárt hónap: most 2025-11 – 2026-10. Három kérdés várt cikke 2026 novemberi (`2611.…`, a fájl 10., 11. és 41. sora), ezek most nincsenek az adatban: a kiértékelés **kihagyja** őket (figyelmeztetéssel), így 57 kérdés számít. December 1. után az `auto` frissítés letöltené a novembert, és kiesne 2025 novembere: akkor a négy `2511.…` kérdés (22., 23., 42., 43. sor) esne ki. Javaslat: a beadásig **rögzítsük az adatot** (`FRISSITES = "soha"` a notebook 1. szakaszában, mindkettőnknél), és a három novemberi kérdést cseréld le egy-egy, az időablakba eső cikkre (vagy hagyd, és a dokumentáció 57 kérdést említ).

| # | Mit csinálj | Mit kell látnod | Eredmény |
|---|---|---|---|
| U1 | A notebook 1. szakaszában `FRISSITES = "soha"`, majd Run all (vagy első cella + Run after). | A letöltés kimarad, a Drive-on lévő közös adat töltődik be. | |
| U2 | A 6. szakasz (vagy a felület Kiértékelés fülén a „Kiértékelés futtatása”). | „57 tesztkérdés betöltve … (3 kihagyva, lásd fent)”, előtte a három kihagyott sor. Ha más sor is kimarad, elírás lehet az azonosítóban: javítsd a `kerdesek.csv`-ben. | |
| U3 | Nézd meg az ábrát. | Nyelvenként három sor, soronként 10 négyzet, a nyelvek között szaggatott vonal, bal oldalt „első 5-ben x/30”. Írd ide az összefoglaló mondatot (hit@1/5/10, nyelvenként). | |
| U4 | Kézi pontozás: a felület Kiértékelés fülén nyisd le a „Válaszlap a kézi pontozáshoz” részt, állítsd be: 6 magyar, 6 angol kérdés (bekapcsolt hivatkozás-ellenőrzéssel), és „Válaszlap készítése”. | Kb. 2–4 perc után letölthető `valaszlap_ÉÉÉÉ-HH-NN_ÓÓPP.md` (a Drive-on is). Benne kérdésenként: a kérdés kódja (HU03, EN08…), a várt cikk és a helye a keresésben, a válasz kattintható arXiv-hivatkozásokkal, a modellnek átadott források (★ = a várt cikk), a hivatkozás-ellenőrzés ítéletei, végül üres „Pont (1–5)” és „Megjegyzés” sor. | |
| U5 | Töltsd ki kérdésenként a „Pont (1–5):” sort (egy egész szám) és a „Megjegyzés:” sort. A pontozás szempontjai, a pontskála és a határesetek (pl. forráshiány: 3 pont) a fájl elején vannak: kérlek, ezek szerint pontozz, hogy az eredmény összevethető legyen. Ha a hivatkozás-ellenőrzés ítéletével nem értesz egyet, írd a megjegyzésbe (K5). Töltsd fel a GitHubra `eval/qa_pontozas.md` néven. | Az első cella + Run after után a Kiértékelés fül alján és a jelentésben a pontozás ábrája a kitöltött 12 válaszból (a régi `qa_pontozas.csv` helyett). | |
| U5b | A pontozás után számold ki: az átlagot; az átlagot a „forráshiány” megjegyzésű válaszok nélkül; a legalább 4 pontos válaszok számát; az 1–2 pontos válaszok számát. Írd ide mind a négyet. | Az előre rögzített mérce (dokumentáció 4.6): átlag 4,0 felett jó, 3,5–4,0 elfogadható, 3,5 alatt gyenge; jó, ha a 12-ből legalább 9 válasz legalább 4 pontos, és legfeljebb 1 válasz 1–2 pontos. | |
| U6 | A végén: Közzététel (csak a szükséges kérdés–válaszokkal), és írd ide az archív oldal nevét. | A dokumentáció 4.4–4.6 számai ebből frissülnek. | |

**Eredmény (2026. november 28.).** Szilvia mind a 60 választ pontozta ([válaszlap](https://github.com/bandi137/w12-trendfigyelo/blob/4af6766/eval/valaszlap_2026-11-28_1246.md), rögzített link, összesítéssel az elején). A számokat és az elemzést a [dokumentáció 4.6 pontja](../W12_DOCUMENTATION.md#46-kiértékelés) tartalmazza: keresés hit@5 = 32/60 (magyar 10/30, angol 22/30); pontozás átlaga 3,58 (forráshiány nélkül 3,80), legalább 4 pontos 27/60, 1–2 pontos 7/60 – az előre rögzített mérce szerint elfogadható. A hét 2 pontos válaszból öt a prompt mintaazonosítóját másolta; a promptot javítottuk, ezek újramérése: **U7**.

| # | Mit csinálj | Mit kell látnod | Eredmény |
|---|---|---|---|
| U7 | Első cella + Run after. A Kiértékelés fül „Válaszlap a kézi pontozáshoz” részében a „Kérdések egyenként” listában jelöld ki: HU08, HU25, EN05, EN08, EN17 (a „Legfeljebb 2 pontosak” gomb mind a hetet kijelöli; az EN15 és EN23 nem a prompthiba miatt kapott 2 pontot, azokat vedd ki, vagy hagyd bent, ha azokat is újra szeretnéd nézni), majd „Válaszlap készítése”. Pontozd ugyanazzal a mércével, töltsd fel a fájlt **saját nevén** az `eval/` mappába, végül nyomd meg a „qa_pontozas.csv frissítése a GitHubon” gombot. Írd ide a pontokat. | Új fájl keletkezik (`valaszlap_ÉÉÉÉ-HH-NN_ÓÓPP.md`), a november 28-i megmarad. A válaszok a kapott cikkek valódi azonosítójára hivatkoznak, nem a `2501.01234`-re. A frissítés után a listában és az ábrán az öt kérdésnél az új pont látszik, a `qa_pontozas.csv` `valaszlap` oszlopa az új fájlt mutatja. | |
| U8 | A végleges közzététel előtt: Kiértékelés fül → „Kiértékelés futtatása”, Trendek fül → témák és összefoglaló, Közzététel fül → csak a szükséges kérdés–válaszok, majd Közzététel. Írd ide az archív oldal nevét. | A jelentés Kiértékelés részében 60 kérdés (10-es sorokban) és a pontozás eloszlása; az összefoglaló nem állít okot vagy minőséget; a lábléc az adat ellenőrzőösszegét is mutatja. A `docs/futas.json` megjelenik a repóban. | |

**Eredmény (2026. november 28., este).**
- **U7:** Szilvia a javított prompttal újramérte és újrapontozta az öt kérdést, és az új válaszokat a 60 kérdéses válaszlapba egyesítve töltötte fel: [valaszlap_2026-11-28_1805.md](valaszlap_2026-11-28_1805.md); a `qa_pontozas.csv` ebből készült. Mind az öt válasz a kapott cikkek valódi azonosítójára hivatkozik (a tartalmi ellenőrző mind a 14 állítást alátámasztottnak találta). Pontok: HU08 4, HU25 5, EN05 5, EN08 5, EN17 3 (forráshiány). A végleges pontozás: átlag 3,78 (forráshiány nélkül 4,09, 43 válasz), legalább 4 pontos 31/60, 1–2 pontos 2/60 (EN15, EN23) – a mérce szerint elfogadható.
- **U8:** végleges közzététel: `2026-11-28_1824` (kódverzió `94e69d0`, `docs/futas.json` megjelent, a lábléc az adat ellenőrzőösszegét mutatja). A kiértékelés: hit@1 22/60, hit@5 32/60, hit@10 32/60. Az összefoglaló nem állít okot vagy minőséget (R2 rendben). A korábbi archív jelentések törölve, a végleges képernyőképek feltöltve.
- A dokumentáció 4.4–4.6. pontja és a napló ezekkel a számokkal frissült.

## 3. Még nyitott a korábbi ellenőrzésből

A [dokumentáció 6. pontja](../W12_DOCUMENTATION.md#6-ismert-hibák-szükséges-módosítások-és-továbbfejlesztési-lehetőségek) szerint (2026. november 24.):

- ~~**Növekedési mutató leírása.**~~ **Javítva (november 25.):** a jelentés Trendek része, a felület Trendek füle és a notebook 5. szakasza kiírja a simítást (mindkét részarány +0,5 százalékpont), példával: 1 %-ról 10 %-ra nőve 7×, nem 10×. A grafikon alcíme is jelzi. Ellenőrzés: R4.
- ~~**Óvatosabb összefoglaló.**~~ **Javítva (november 28.):** a `SUMMARY_PROMPT` csak a mért részarány-változásokról kér szöveget, és kifejezetten tiltja az ok-okozati és minősítő állításokat. Ellenőrzés: a következő közzététel összefoglalója (U8).
- ~~**Futásrekord.**~~ **Javítva (november 28.):** minden közzététel mellé `docs/futas.json` (és `archiv/<címke>.json`) kerül; az adat ellenőrzőösszege a jelentés láblécében is látszik.
- ~~**Hivatkozás-ellenőrzés.**~~ **Javítva (november 25.):** a hivatkozott állításokat egy második modellhívás a hivatkozott cikkek absztraktjával veti össze (✅ / ⚠️ / ❌, indoklással). Ellenőrzés: K5–K6.
- ~~**Közzététel.**~~ **Javítva (november 25.):** a Közzététel fülön kijelölhetők a közzéteendő kérdés–válaszok; minden közzététel külön archív oldalt kap (dátum és időpont). Ellenőrzés: P1–P3.
- **Témanevek.** A gyűjtőtéma jelölése; a nevek futásonként változhatnak (lásd a 2. pontot). Az új, nagyobb adaton érdemes kipróbálni több témát is (`N_TOPICS` 35–40).

---

## 4. Új megállapítások

| Dátum | Hol | Mit tapasztaltál | Javaslat |
|---|---|---|---|
| 2026-11-25 | `trendfigyelo/tmap.py`, `_fingerprint()` – a térkép-gyorsítótár | A gyorsítótár ellenőrzése a teljes vektorállományt, a cikkazonosítókat, a vetítési módszert és az UMAP-paramétereket figyeli, a véletlen kezdőértéket (`seed`) azonban nem. Más `seed` mellett a program a korábban kiszámított térképet töltheti be. Prioritás: alacsony, az alapbeállításokkal nem okoz hibát. | A `seed` kerüljön az ellenőrző adatok közé. **Javítva (november 25.):** a `seed` a `terkep.json`-ba kerül, eltérés esetén a térkép újraszámolódik; a korábbi, `seed` nélküli tárolás az alapértékkel (42) készültnek számít, ezért nem számolódik újra feleslegesen. Teszt: `test_map_coords_cached_and_recomputed`. |
| 2026-11-25| gradio.live Közzététel fül| A »Közzéteendő kérdések és válaszok« egyetlen közös konténerben (dobozban), egymás után ömlesztve, strukturálatlanul jelennek meg. Ugyanígy az »Archív jelentések« is egybefolyva, tagolás nélkül kerülnek listázásra.| Alakítsd át a megjelenítést úgy, hogy minden egyes elem különálló kártyaként vagy jól elkülönített listaelemként jelenjen meg, egyértelmű vizuális tagolással. **Javítva (november 28.):** soronként egy elem, elválasztó vonallal.|
| 2026-11-25|  Közzétett HTML |             Telefonon keskeny képernyőn a Térképen a kérdésválasztó a csúszka alatt van. Ez OK, de nem lehet kérdést választani, mert a térkép boxából lefelé kilóg a lista, és nem látszik.             |          A kérdésválasztót úgy kell elhelyezni, hogy legördítéskor az opciók láthatók legyenek. **Javítva (november 28.):** keskeny képernyőn felfelé nyílik.          |
| 2026-11-28 | notebook 7. szakasz | „Could not create share link … login to server failed: session shutdown”: a gradio.live link nem jött létre, a felület nem volt elérhető. | **Javítva (november 28.):** a cella ilyenkor kiírja az okot, és tartalék nyilvános linket nyit Cloudflare-alagúttal (`https://….trycloudflare.com`, jelszóval védve); ezt kell továbbadni. A Colab saját linkje csak a futtatónak működik (Szilviánál 404). |
