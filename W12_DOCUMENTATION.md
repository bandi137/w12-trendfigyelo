# W12 – Kutatási trendfigyelő RAG-gal

**Tárgy:** Alkalmazott mesterségesintelligencia-modellek (BME) · **Első leadás:** 2026. november 16. · **Végleges változat:** 2026. november 28. (a határidő 2026. december 5-ig meghosszabbítva; az azóta történteket a 3. pont utolsó bekezdése, a 4.4–4.7., az 5.10–5.15., a 6. és a 7. pont írja le)

| | |
|---|---|
| **Git-repó** | https://github.com/bandi137/w12-trendfigyelo |
| **Közzétett jelentés (statikus HTML, GitHub Pages)** | https://bandi137.github.io/w12-trendfigyelo/ |
| **Webes felület (Gradio)** | a notebook 7. szakasza indítja; a nyilvános `….gradio.live` link csak a futó Colab-munkamenet idejére él, és minden indításnál új, ezért állandó link nem adható meg. Jelszóval védett (felhasználónév `w12`, a jelszó a Colab Secrets `UI_PASSWORD` titka). Ha a Gradio megosztó szervere éppen nem érhető el, a cella tartalék nyilvános linket nyit egy Cloudflare-alagúttal (`….trycloudflare.com`, ugyanúgy jelszóval védve). A felület képei: [screenshots/](screenshots/). |
| **Notebook** | [megnyitás Colabban](https://colab.research.google.com/github/bandi137/w12-trendfigyelo/blob/main/W12_trendfigyelo_rag.ipynb) |

## 1. A feladat

**Feladatazonosító:** W12
**Cím:** Kutatási trendfigyelő RAG-gal
**Készítők:** Sümegi András ([bandi137](https://github.com/bandi137)) és Süle Szilvia ([SuleSz](https://github.com/SuleSz))

A prototípus az arXiv `cs.CL` kategóriájának cikkcímeiből és absztraktjaiból magyar és angol kérdésekre válaszol, forrásmegjelöléssel. Emellett témákba csoportosítja a cikkeket, és megmutatja a vizsgált mintában növekvő témák részarányát. A megoldás elkészítése mellett azt is vizsgáltuk, hogyan használhatók az MI-eszközök a fejlesztés, a hibakeresés és a dokumentálás támogatására.

## 2. Munkamegosztás

| Készítő | Fő feladatok |
|---|---|
| **Sümegi András** | A kód és a notebook fejlesztésének összefogása (Claude Code-dal); adatgyűjtés, témacsoportosítás és trendág; a webes felület és a közzététel integrációja; GitHub-repó és GitHub Pages; a leadás után a tématérkép (4.7), a napi bontású letöltés, a kiértékelés megjelenítése és a válaszlap kidolgozása, Szilvia megállapításainak javítása és a dokumentáció vezetése. |
| **Süle Szilvia** | A RAG-ág kipróbálása és tesztelése; a tesztkérdések és a várt cikkek összeállítása (az első leadáshoz 20, a végleges méréshez 60 kérdés); a kiértékelés futtatása, a válaszok kézi pontozása (8, majd mind a 60 válasz, indoklással; a prompthiba javítása után az öt érintett válasz újramérése és újrapontozása); tesztfuttatások, válaszok és képernyőképek rögzítése (a végleges képernyőképek is); a november 15-i, 23-i, 25-i és a november 28-i végleges közzététel; a kódhibák felderítése ([eval/errors.md](https://github.com/bandi137/w12-trendfigyelo/blob/0598356/eval/errors.md)); a leadás utáni teljes ellenőrzés: kód, notebook, dokumentáció és közzétett jelentés, böngészős és mobilos próbákkal, majd a javítások kipróbálása valódi adaton ([eval/ellenorzes.md](eval/ellenorzes.md)) ([ellenőrzési összefoglaló, 2026-11-23](https://github.com/bandi137/w12-trendfigyelo/blob/0598356/eval/W12_vizsgalati_osszefoglalo_SzS_2026-11-23.md)). |

A megoldásról és az elakadásokról folyamatosan egyeztettünk. A GitHub biztosította a közös kód és az eredményfájlok átadását; a fejlesztési szakaszok közötti folytatást a Claude részösszefoglalói és a személyes megbeszélések segítették.

## 3. A megoldás körülményei

A kiadott feladatok közül ezt találtuk a legérdekesebbnek, és más szakterületeken is láttunk felhasználási lehetőséget. Nem olyan látványos, mint a korábbi órai bemutatóink, a kétsugaras oszcilloszkóp és a macskaszőr-szimulátor, de a megvalósítás komolyabb kihívás. Ennél a feladatnál a keresési és értékelési folyamat megismerése került előtérbe. Az eredeti tervben OpenAlex adatforrás szerepelt; a megvalósult változat az arXiv adataival dolgozik.

Az első elképzelésünk egy állandóan elérhető webalkalmazás volt. A rendelkezésre álló tárhelyen nem volt GPU, és a kísérleti fázisban a működtetéshez kapcsolódó erőforrás- és tokenköltségeket is korlátozni akartuk. A saját gépen futó Python és az Ollamával használt helyi nyelvi modell továbbra is érdekes irány számunkra, de ennek kiépítését a házifeladat keretein túlmutató feladatnak tekintettük. Végül Google Colab-prototípust készítettünk: a notebook böngészőből használható, a vektorizáláshoz GPU rendelhető hozzá, a válaszokat pedig Gemini API-hívások állítják elő.

A közös notebook és a GitHub mindkettőnk számára hozzáférhetővé tette a megoldást. A Colab-munkamenet megszűnése miatt a letöltött adatokat és a számított vektorokat Google Drive-on tároljuk. A Gradio-felület a futó munkamenethez kapcsolódik, a statikus HTML-jelentés pedig GitHub Pages-en is megtekinthető. A futásokban egységesen a `gemini-3.5-flash-lite` modellt használtuk. A vektorok előállításához ez megfelelőnek bizonyult, és elegendő ingyenes keretet ad. A RAG részhez később érdemes lesz fejlettebb modelt kipróbálni.

A november 16-i leadás után az oktató meghosszabbította a határidőt (2026. december 5.). A meglévő megoldást ekkor átnéztük azzal a céllal, hogy látványosabb és jobban áttekinthető legyen; ebből a szakaszból a cikkek interaktív tématérképe (4.7) és a kiértékelés szemléletes megjelenítése (4.6) valósult meg. 

Szilvia független ellenőrzése közben kiderült, hogy a letöltés havonta csak a hónap utolsó napjainak cikkeit vette át, és hogy a két Google Drive-on két eltérő adatállomány volt (4.4). Ezért az adatot újra letöltöttük, most már a hónap minden napjáról és közösen: a végleges eredmények egyetlen, 25 625 cikkes állományból készültek, a kiértékelést pedig 60 tesztkérdéssel és mind a 60 válasz kézi pontozásával megismételtük (4.6). A pontozás egy prompthibát is feltárt; a javítás után az érintett öt választ újramértük, és november 28-án ezzel az állapottal tettük közzé a végleges jelentést. Az első leadás eredményei összevetésként szerepelnek.

## 4. A megoldás

### 4.1. Felépítés

```
arXiv API (cs.CL, 12 lezárt hónap × legfeljebb 3000 cikk, a hónap minden napjáról) ──► honapok/ÉÉÉÉ-HH.csv, papers.csv (Google Drive)
        │
        ▼
multilingual-e5-base vektorok (cikkszám × 768) ──► embeddings.npy
        │                                  │
        ▼                                  ▼
RAG-ág: visszakeresés (top 5)        Trendág: KMeans 25 téma + c-TF-IDF kulcsszavak
→ Gemini válasz forrásokkal          → havi részarány, növekedés
→ hivatkozás-ellenőrzés (azonosító   → Gemini témanév + leírás + összefoglaló
  + tartalom: 2. Gemini-hívás)             │
        │                                  ├──► Tématérkép: UMAP 2D-vetítés → terkep.npy
        │                                  │    (megjelenítéskor: témák összehúzása, széthúzás)
        └──────────► Gradio-felület ◄──────┘
                (Kérdezz · Tématérkép · Trendek · Kiértékelés · Közzététel)
                            │
                            ▼
                     statikus HTML-jelentés → GitHub Pages
```

| Elem | Megoldás |
|---|---|
| Futtatókörnyezet | Google Colab (T4 GPU); a notebook első cellája a GitHubról frissíti a kódot |
| Adat | arXiv `cs.CL`, 2025-11 – 2026-10, havonta legfeljebb 3000 cikk, napi bontású letöltéssel a hónap minden napjáról (naponta legfeljebb kb. 100); a cs.CL-ben ez szinte a teljes havi anyag (kb. 2000 cikk/hó), összesen 25 625 cikk. Hónaponként tárolva egy közös, megosztott Drive-mappában, `FRISSITES` kapcsolóval (auto / mindig / soha; a végleges mérésekhez `soha`). Az első leadás a havi 400 cikkes, hónap végi mintával készült (4800 absztrakt, 4.4). |
| Vektorizálás | `intfloat/multilingual-e5-base` (768 dimenzió), cím + absztrakt; a vektorok a Drive-on, cikkenkénti ellenőrzőösszeggel: csak az új vagy módosult cikkek vektorizálódnak újra, más modellnél mind |
| Nyelvi modell | `gemini-3.5-flash-lite` a Gemini API-n (Colab Secrets: `GEMINI_API_KEY`), újrapróbálás kvótahibánál |
| Visszakeresés | koszinusz-hasonlóság, a kérdéshez legközelebbi 5 cikk; opcionális hónapszűrés |
| Válasz | a kérdés nyelvén (a kód állapítja meg: magyar / angol, a felületen választható), minden állítás után a forrás azonosítója; az azonosító-ellenőrző jelzi, ha a modell meg nem kapott azonosítóra vagy egyikre sem hivatkozik, a tartalmi ellenőrző (második Gemini-hívás) pedig állításonként, hogy a hivatkozott absztrakt alátámasztja-e |
| Témák | KMeans, 25 téma; kulcsszavak class-based TF-IDF-fel (csak legalább 5 cikkben előforduló szavak) |
| Növekedés | lásd 4.5 |
| Tématérkép | felügyelet nélküli UMAP (`umap-learn`, koszinusz-távolság), a koordináták a Drive-on; a témák összehúzása megjelenítéskor, állítható erősséggel; interaktív Plotly-térkép hónapcsúszkával (lásd 4.7) |
| Felület | Gradio (nyilvános `gradio.live` link, jelszóval védve: Colab Secrets `UI_PASSWORD`; ha a megosztó szerver nem érhető el, Cloudflare-alagút, `trendfigyelo/tunnel.py`) |
| Közzététel | a jelentés egyetlen commitban kerül a repó `docs/` mappájába a GitHub REST API-val (Colab Secrets: `GITHUB_TOKEN`); a közzéteendő kérdés–válaszok kijelölhetők, előnézet letölthető; minden közzététel külön archív oldalt kap (dátum és helyi időpont, pl. `2026-11-25_1712`) a futás rekordjával (`futas.json`); archív jelentések törölhetők (a linkek is kikerülnek) |
| Tesztek | 77 offline teszt (`tests/`), kitalált adaton, szimulált nyelvi modellel és letöltővel; hálózat nélkül futnak |

### 4.2. A megoldás és az ellenőrzés dokumentumai

- **Git-repozitórium:** https://github.com/bandi137/w12-trendfigyelo
- **Notebook:** [W12_trendfigyelo_rag.ipynb](W12_trendfigyelo_rag.ipynb) ([megnyitás Colabban](https://colab.research.google.com/github/bandi137/w12-trendfigyelo/blob/main/W12_trendfigyelo_rag.ipynb))
- **Python-csomag:** [trendfigyelo/](trendfigyelo/) – `data` (letöltés), `embed`, `rag`, `verify` (a hivatkozások tartalmi ellenőrzése), `trends`, `prompts`, `llm`, `evaluate`, `evalviz` (a kiértékelés ábrái), `answersheet` (válaszlap a kézi pontozáshoz), `app` (Gradio), `report` (HTML + grafikon), `tmap` (tématérkép), `publish`
- **Közzétett jelentés:** https://bandi137.github.io/w12-trendfigyelo/ – a végleges, november 28-i jelentés (archív példánya: [2026-11-28 18:24](docs/archiv/2026-11-28_1824.html), a futás rekordjával: [futas.json](docs/futas.json)). A korábbi archív jelentéseket (november 13., 15. – az első leadásé –, 23., 24., 25. és 25. 19:17) a végleges közzététel előtt töröltük a weboldalról, mert más adatból és régebbi kóddal készültek; a git-előzményekben [rögzített linken](https://github.com/bandi137/w12-trendfigyelo/tree/67b3536/docs/archiv) megtalálhatók.
- **Képernyőképek:** [screenshots/](screenshots/) – a végleges futás Gradio-felülete (november 28.): a Kérdezz fül egy válasszal és a hivatkozások tartalmi ellenőrzésével ([question.png](screenshots/question.png)), a tématérkép a kérdéssel és a számozott forrásokkal ([topic_map.png](screenshots/topic_map.png)), a trendek grafikonnal, táblázattal és összefoglalóval ([trends.png](screenshots/trends.png)), a Kiértékelés fül a 60 kérdés keresési eredményével és a kézi pontozás eloszlásával ([evaluation.png](screenshots/evaluation.png)), a végleges közzététel ([publish.png](screenshots/publish.png)); a notebook teljes végleges futása (kódverzió `94e69d0`, [Colab_code_ver_94e69d0.png](screenshots/Colab_code_ver_94e69d0.png)) és összevetésként az első futás ([Colab v01](screenshots/W12_trendfigyelo_rag.ipynb%20-%20Colab%20v01%20elso%20futas.png)). A korábbi képernyőképek (az első leadásé és a tématérkép első változata) rögzített linken: [screenshots/ (3035bde)](https://github.com/bandi137/w12-trendfigyelo/tree/3035bde/screenshots).
- **Tesztkérdések és eredmények:** [eval/kerdesek.csv](eval/kerdesek.csv) (60 kérdés), [eval/eval.csv](eval/eval.csv) (a keresés eredménye kérdésenként), [eval/valaszlap_2026-11-28_1805.md](eval/valaszlap_2026-11-28_1805.md) (a 60 kérdés, a válaszok, az átadott források, a hivatkozás-ellenőrzés ítéletei és Szilvia pontjai indoklással; az öt újramért kérdésnél már az új válasz és pont), [eval/qa_pontozas.csv](eval/qa_pontozas.csv) (ugyanez táblázatban). Az újramérés előtti pontozás: [valaszlap_2026-11-28_1246.md](https://github.com/bandi137/w12-trendfigyelo/blob/4af6766/eval/valaszlap_2026-11-28_1246.md) (rögzített link). Az első leadás eredményei rögzített linken: [eval.csv](https://github.com/bandi137/w12-trendfigyelo/blob/3035bde/eval/eval.csv), [qa_pontozas.csv](https://github.com/bandi137/w12-trendfigyelo/blob/3035bde/eval/qa_pontozas.csv), [qa_naplo.csv](https://github.com/bandi137/w12-trendfigyelo/blob/3035bde/eval/qa_naplo.csv), [teljes példaválaszok](https://github.com/bandi137/w12-trendfigyelo/tree/05fb39a/test_questions)
- **Ellenőrzés és nyitott hibák:** [eval/ellenorzes.md](eval/ellenorzes.md) – Szilvia élő ellenőrzési fájlja: a tesztelési feladat, a még nyitott hibák és az új megállapítások. A korábbi két fájl ([errors.md](https://github.com/bandi137/w12-trendfigyelo/blob/0598356/eval/errors.md), [a november 23-i ellenőrzés összefoglalója](https://github.com/bandi137/w12-trendfigyelo/blob/0598356/eval/W12_vizsgalati_osszefoglalo_SzS_2026-11-23.md)) rögzített linken érhető el.
- **Közzétételi útmutató:** [docs/KOZZETETEL.md](docs/KOZZETETEL.md)

### 4.3. Promptok

A promptok a [trendfigyelo/prompts.py](trendfigyelo/prompts.py) fájlban találhatók, innen idézhetők:

| Prompt | Feladata |
|---|---|
| `RAG_PROMPT` és `LANGUAGE_RULES` | Válaszadás kizárólag a kapott cikkek alapján, forrásazonosítókkal, a kérdés nyelvén; a bizonyítékhiány jelzése; legfeljebb 200 szavas válasz. A válasz nyelvét a kód állapítja meg, és a célnyelven írt külön sor kéri (a csak magyarul megfogalmazott kérés mellett a modell angol kérdésre is magyarul válaszolt). Az azonosító mintája november 28. óta szándékosan nem valódi azonosító (`[ÉÉHH.SSSSS]`): a korábbi „pl. [2501.01234]” mintát a modell öt válaszban szó szerint átvette (4.6, 5.14). |
| `NAMING_PROMPT` | Rövid magyar témanevek (angol szakkifejezéssel) és egymondatos leírások a kulcsszavak és a példaként megadott cikkcímek alapján, JSON-ban. |
| `SUMMARY_PROMPT` | A növekvő témák 4–5 mondatos, közérthető összefoglalása a növekedési mutató leírásával (4.5). November 28. óta kifejezetten tiltja az ok-okozati és minősítő állításokat, és kéri annak jelzését, hogy a számok a témaarányokról szólnak (5.8). |
| `VERIFY_PROMPT` | A hivatkozások tartalmi ellenőrzése: a válasz hivatkozást tartalmazó mondatait egy második hívás a hivatkozott cikkek absztraktjával veti össze, és állításonként ítél (igen / részben / nem) rövid magyar indoklással, JSON-ban. Csak az absztraktot veheti figyelembe, a saját tudását nem. |

### 4.4. A vizsgált állomány és a futás adatai

A végleges eredmények egyetlen, közös letöltésből készültek: a Drive-mappát megosztottuk, így mindketten ugyanazzal az adattal dolgoztunk, és a beadásig a frissítést kikapcsoltuk (`FRISSITES = "soha"`).

| | |
|---|---|
| Cikkek | 25 625 cikk az arXiv `cs.CL` kategóriájából, 2025 novemberétől 2026 októberéig (12 lezárt hónap) |
| Mintavétel | napi bontású letöltés, havonta legfeljebb 3000 cikk (naponta legfeljebb kb. 100); a cs.CL-ben ez gyakorlatilag a teljes havi anyag |
| Adat letöltve | 2026. november 24–25. (a jelentés fejlécében is szerepel) |
| Vektormodell | `intfloat/multilingual-e5-base` (768 dimenzió), cím + absztrakt |
| Nyelvi modell | `gemini-3.5-flash-lite` |
| Beállítások | 25 téma, a modell 5 cikket kap, növekedési ablak 3 hónap |
| Végleges közzététel | 2026. november 28., 18:24 (Szilvia; kódverzió `94e69d0`, a jelentés láblécében) |
| Az adat ellenőrzőösszege | `papers.csv`: `e7c402bc4d2b` · `embeddings.npy`: `e36d02281d1e` (SHA-256 eleje, a jelentés láblécében és a futásrekordban) |
| A futás rekordja | november 28. óta minden közzététel mellé `docs/futas.json` (és az archív példány mellé `archiv/<címke>.json`) kerül: kódverzió, modellek, beállítások, a közzétett kérdések, a kiértékelés összesítése és az adat SHA-256 ellenőrzőösszege; az ellenőrzőösszeg a jelentés láblécében is látszik |

**A trendek.** A végleges (november 28-i) jelentés leggyorsabban növő témái ([trends.png](screenshots/trends.png)):

| Téma (a nyelvi modell elnevezése) | Cikkek | Növekedés |
|---|---:|---:|
| Modell-auditálás és megbízhatóság | 1871 | 10,06× |
| Tudásdesztilláció | 363 | 2,78× |
| Autonóm ügynökök | 1680 | 1,79× |
| Beszédfelismerés és hangfeldolgozás | 1073 | 1,32× |
| Hosszú távú memória ügynököknél | 573 | 1,32× |
| Figyelmi mechanizmusok optimalizálása (KV-gyorsítótár) | 1296 | 1,26× |

Az első helyezett téma kulcsszavai általánosak (answer, accuracy, does, evidence, test, points), és ez a legnagyobb témák egyike: inkább értékelési jellegű cikkek gyűjtőtémájának látszik, mint egy körülhatárolt kutatási iránynak. Ugyanez a jelenség a korábbi futásokban is megjelent, más néven (5.8). A november 25-i, ugyanebből az adatból készült jelentéshez képest a témák és a sorrend azonosak, a témák végleges közzététel előtti újraszámolása után a cikkszámok néhány cikkel eltérnek (pl. 1878 helyett 1871). A növekedés értelmezéséhez lásd a 4.5-öt.

**Előzmény: a hónap végi minta és a két letöltés.** Az első leadás 4800 cikkel dolgozott: a letöltés havonta a 400 legutoljára beküldött cikket vette át, ami csak a hónapok utolsó 3–11 napját fedte le (például szeptemberben szeptember 28–30-át). A trendek így a hónapvégi mintára vonatkoztak, nem a kategória egészére. Emellett mindketten a saját Drive-unkon tároltuk az adatot, és a közzétett jelentések két különböző letöltésből készültek (november 4., illetve 12.): a leggyorsabban növő téma az egyikben a „Keresőoptimalizálás és értékelés” (10,1×), a másikban a „Bizonyítékalapú értékelés” (9,25×) lett, hasonló általános kulcsszavakkal. Mindkét hibát Szilvia ellenőrzése tárta fel; a napi bontású letöltés és a közös mappa megszüntette őket (6. pont).

### 4.5. A növekedési mutató

A témák növekedése az utolsó 3 hónap átlagos részarányának és az első 3 hónap átlagos részarányának hányadosa, mindkét oldalon 0,005 (0,5 százalékpont) simítással:

```
növekedés = (átlag(részarány, utolsó 3 hónap) + 0,005) / (átlag(részarány, első 3 hónap) + 0,005)
```

A simítás célja, hogy az eleinte 0 részarányú témák ne kapjanak végtelen, néhány cikkből álló témák pedig ne kapjanak irreálisan nagy növekedést. Következménye, hogy a kijelzett érték az egyszerű hányadosnál kisebb: például 1 %-ról 10 %-ra emelkedés kijelzett értéke 7×, nem 10×. A jelentés, a grafikonok, a felület Trendek füle és a notebook november 25. óta ezt a pontos leírást adja (6. pont, „Javítva”); a szöveg egy helyen, a `trends.growth_note()` függvényben van. A grafikon vonalainak 2 havi mozgóátlaga ettől külön, csak a megjelenítést szolgáló simítás.

### 4.6. Kiértékelés

A végleges mérés a közös, 25 625 cikkes állományon (4.4) 60 tesztkérdéssel készült: 30 magyar és 30 angol kérdés, mindegyikhez előre kijelölt várt cikkel. A kérdéssor az első leadás 20 kérdésének átfogalmazott változatát és 40 új kérdést tartalmaz ([eval/kerdesek.csv](eval/kerdesek.csv)). Két dolgot mértünk külön: a keresést (megtalálja-e a rendszer a várt cikket) és a válaszokat (kézi pontozás). Az első leadás 20 kérdéses mérése a pont végén, összevetésként szerepel.

**A keresés.** A hit@k azt méri, hogy a várt cikk szerepel-e az első k találatban; a nyelvi modell alapbeállításban az első 5-öt kapja meg.

| Mérőszám | Összesen | | magyar kérdések | angol kérdések |
|---|---:|---:|---:|---:|
| hit@1 | 22/60 | 37% | 8/30 | 14/30 |
| hit@5 | 32/60 | 53% | 10/30 | 22/30 |
| hit@10 | 32/60 | 53% | 10/30 | 22/30 |

A mérés forrása: [eval/eval.csv](eval/eval.csv) (kérdésenként a várt cikk helyezése; a válaszlap ugyanazzal a keresési függvénnyel számolja, mint a Kiértékelés fül). Három megfigyelés:

- **A 6–10. helyre egyetlen várt cikk sem került:** a keresés a várt cikket vagy az első 5 között hozza (32 kérdés), vagy az első 10 között sem (28). Több cikk átadása ezért nem javítana, a keresés minőségén kellene javítani.
- **A magyar kérdések jóval gyengébbek** (hit@5: 10/30, az angoloké 22/30). A cikkek angolul vannak, a magyar kérdésnél tehát nyelvek közötti keresés történik, és a magyar kérdések köznyelvibbek is. A magyar és az angol kérdések témája eltér, így a különbség nem csak a nyelv hatása; erre a 6. pontban javaslatot teszünk.
- **Az első leadáshoz képest jóval alacsonyabb az eredmény** (akkor hit@5 = 80%, 20 kérdés, 4800 cikk). Két dolog változott egyszerre: az állomány 5,3-szer nagyobb lett, így egy kérdéshez sokkal több hasonló cikk versenyez, és a kérdéseket Szilvia átfogalmazta, kevesebb szakkifejezéssel. A két hatás részben elválasztható. A régi 20 kérdés az új állományon (a november 25-i jelentés kiértékelése) 13/20 hit@5-öt adott; két várt cikkünk az időablakon kívül esett, így a többi 18 kérdésből 13 talált (a régi állományon ugyanezekből 15). Ugyanerre a 18 várt cikkre az átfogalmazott kérdésekkel 8/18 lett. A nagyobb állomány tehát kissé, az átfogalmazás jelentősen rontott.

**A válaszok.** Szilvia mind a 60 választ pontozta 1–5 skálán, kérdésenként indoklással ([válaszlap](eval/valaszlap_2026-11-28_1805.md)). A pontozás szempontjai a válaszlap elején és a lenti bekezdésben állnak, a „jó” eredmény küszöbét a pontozás előtt rögzítettük.

**Hogyan készült a kézi pontozás?** A pontozást és a cikkek átnézését Szilvia kézzel végezte: kérdésenként elolvasta a választ és a hivatkozott cikkek absztraktját az arXivon, az állításokat egyenként összevetette a forrásokkal, a pontot és az indoklást pedig maga írta a válaszlapba. A gépi hivatkozás-ellenőrzés ítéleteit csak kiindulópontnak tekintette, és ahol nem értett velük egyet, az indoklásban jelezte. A szakcikkek értelmezésében egyes fogalmak megértéséhez a ChatGPT (GPT-6.2 Astra) interaktív módban nyújtott neki segítséget; a pontokról és az indoklásokról ő döntött.

| | Összesen | magyar | angol |
|---|---:|---:|---:|
| Átlag | 3,78 | 3,70 | 3,87 |
| Átlag a forráshiányos válaszok nélkül | 4,09 (43 válasz) | | |
| Legalább 4 pont | 31/60 (52%) | 14/30 | 17/30 |
| 1–2 pont | 2/60 (3%; mind 2 pont) | 0/30 | 2/30 |
| A pontok megoszlása (5 / 4 / 3 / 2 / 1) | 18 / 13 / 27 / 2 / 0 | 7 / 7 / 16 / 0 / 0 | 11 / 6 / 11 / 2 / 0 |

![A Kiértékelés fül: a keresés eredménye kérdésenként és a kézi pontozás eloszlása](screenshots/evaluation.png)

Az előre rögzített mércéhez mérve (a 12 válaszra megadott küszöbök arányosan: legalább 75% legyen legalább 4 pontos, és legfeljebb kb. 8% 1–2 pontos) az átlag az **elfogadható** sávba esik (3,5–4,0), az 1–2 pontos válaszok aránya (3%) teljesíti a feltételt, a legalább 4 pontosaké (52%) nem: az eredmény **elfogadható**, a „jó” szintet a legalább 4 pontos válaszok aránya miatt nem éri el. A részletek:

- **A keresés a szűk keresztmetszet.** A 27 darab 3 pontos válaszból 17 forráshiányos: a modell helyesen jelezte, hogy a kapott cikkekből nem derül ki a válasz (ez a szempontok szerint 3 pont). Ahol a várt cikk az átadott 5 között volt (32 kérdés), a válaszok átlaga 4,28; ahol nem (28 kérdés), 16-szor forráshiányt jelzett a modell, 12-szer más átadott cikkekből válaszolt (átlag 3,5). A forráshiányos válaszok nélkül az átlag 4,09, és a legalább 4 pontosak aránya 31/43 (72%): a nyelvi modell a kapott forrásokból közel „jó” szinten dolgozik, az eredményt a keresés húzza le. A forráshiányos válaszok többsége magyar kérdésre jött (12, az angoloknál 5), ez a keresés nyelvi különbségét tükrözi (hit@5: 10/30, illetve 22/30).
- **A prompthiba javítása bevált.** Az első pontozásban hét 2 pontos válasz volt; ebből öt (HU08, HU25, EN05, EN08, EN17) tartalmilag helyes volt, de minden állítását ugyanarra, a feladathoz nem tartozó azonosítóra hivatkozta: a `RAG_PROMPT` „pl. [2501.01234]” mintájára, amely történetesen egy neutroncsillagokról szóló cikk. Az azonosító-ellenőrző és a tartalmi ellenőrző is jelezte a hibát. A mintát november 28-án nem valódi alakra cseréltük (6. pont, 5.14), és Szilvia az öt kérdést a javított prompttal újramérte és újrapontozta. Az új válaszok mind a kapott cikkek valódi azonosítójára hivatkoznak, a tartalmi ellenőrző mind a 14 hivatkozott állításukat alátámasztottnak találta, pontjaik: HU08 4, HU25 5, EN05 5, EN08 5, EN17 3 (átlag 4,4, korábban mind 2). Az EN17 válasza helyes, de nem mondja ki egyértelműen, hogy a forrás tartósan működő eljárást nem igazol, ezért Szilvia forráshiányként 3 pontot adott. Az újramérés előtt az átlag 3,58 volt (forráshiány nélkül 3,80), a legalább 4 pontosak száma 27/60, az 1–2 pontosaké 7/60 ([korábbi válaszlap](https://github.com/bandi137/w12-trendfigyelo/blob/4af6766/eval/valaszlap_2026-11-28_1246.md)); a mostani számok a végleges állapotot mutatják.
- **A két megmaradt 2 pontos válasz** (EN15, EN23) nem a prompthiba miatt kapott 2 pontot: a válasz többet állít, mint amit az absztrakt alátámaszt, és az EN23-ban a modell egy azonosító számjegyét is elírta (`2600.00848` a `2607.00848` helyett).

**A hivatkozások tartalmi ellenőrzése** (második modellhívás, 6. pont) a végleges válaszlapon 50 válasz 130 hivatkozott állítását értékelte: 121 alátámasztott, 4 részben, 5 nem alátámasztott. Az 5-ből 2 az EN23 elírt azonosítója (ezt az azonosító-ellenőrző is jelezte), 3 pedig egy-egy összegző zárómondat (HU03, HU17, EN01); ezeknél Szilvia az ellenőrző kifogását részben indokoltnak, a hibát kisebbnek ítélte (HU17-nél az elutasítást túl szigorúnak tartotta). Az újramérés előtt a 132 állításból 20 volt „nem alátámasztott”, ebből 15 a fenti mintaazonosító: ezeket az ellenőrző helyesen szűrte ki. Szilvia ugyanakkor két esetben (EN15, EN23) nem értett egyet az ellenőrző „alátámasztott” ítéletével: az absztrakt kevesebbet mondott, mint a válasz. A gépi ellenőrzés tehát hasznos szűrő, de engedékenyebb az embernél: jelzés, nem bizonyíték.

**Válaszlap a kézi pontozáshoz (2026. november 26.).** A kézi pontozáshoz a kérdéseket eddig egyenként kellett feltenni és a válaszokat táblázatba másolni. A Kiértékelés fül „Válaszlap a kézi pontozáshoz” része gombnyomásra sorban felteszi a kiválasztott tesztkérdéseket (nyelvenként megadott számú, a fájlban egyenletesen elosztva, állandó kódokkal: HU01…, EN01…), és egyetlen Markdown-fájlba írja a kérdést, a várt cikket és a helyét a keresésben, a választ kattintható arXiv-hivatkozásokkal, a modellnek átadott forrásokat és a hivatkozás-ellenőrzés ítéleteit. A fájl elején a pontozás szempontjai állnak (forráshűség, hivatkozások, válasz a kérdésre, érthetőség), az 1–5 pont jelentése és a határesetek (pl. ha a modell helyesen jelzi a forráshiányt: 3 pont), hogy a pontozás több alkalommal is azonos mércével történjen. A pontozó a fájlban tölti ki a „Pont” és „Megjegyzés” sorokat, és `eval/qa_pontozas.md` néven tölti vissza; a pontozás ábrája ebből készül. A válaszlap kérdései nem kerülnek a közzétételi listába, és egy kérdés hibája (pl. kvóta) nem állítja meg a többit. Szilvia ezzel a válaszlappal pontozta mind a 60 választ. **Újramérés (november 28.):** a kérdések egyenként is kijelölhetők (a lista mutatja a legutolsó pontot, és egy gomb kijelöli a legfeljebb 2 pontosakat); minden készítés új, időcímkés fájlt ad (`valaszlap_ÉÉÉÉ-HH-NN_ÓÓPP.md`, azonos percben `-2`), a korábbit nem írja felül. A kitöltött válaszlap saját nevén kerül az `eval/` mappába. Az `eval/qa_pontozas.csv` kérdésenként mindig a **legutolsó** értékelést tartalmazza (a legújabb válaszlap, amelyben a kérdés pontot kapott); a korábbi értékeléseket csak a válaszlapok őrzik. A CSV-t a Kiértékelés fül „qa_pontozas.csv frissítése a GitHubon” gombja állítja elő a feltöltött válaszlapokból, a felület és a jelentés ábrája pedig közvetlenül a válaszlapokból, ugyanezzel a szabállyal készül. Szilvia az öt kérdés újramérése után az új válaszokat és pontokat a 60 kérdéses válaszlapba egyesítette (`valaszlap_2026-11-28_1805.md`), és ezt töltötte fel a korábbi helyett; a korábbi válaszlap a git-előzményekben megmaradt (rögzített link fent).

**A „jó” eredmény küszöbe – a pontozás előtt rögzítve (2026. november 26.).** Az 1–5 pontos skálára nincs általánosan elfogadott határ, ezért a mércét a pontozás előtt rögzítettük, hogy ne az eredményhez igazítsuk. Az eredményt három mutatóval együtt ítéljük meg: (1) az átlag – 4,0 felett jó, 3,5–4,0 elfogadható, 3,5 alatt gyenge; (2) a legalább 4 pontos válaszok aránya – jónak akkor tekintjük, ha a 12-ből legalább 9; (3) az 1–2 pontos (hibás, alá nem támasztott) válaszok száma – legfeljebb 1. A harmadik a legfontosabb: forrásokra épülő rendszernél a félrevezető válasz súlyosabb hiba, mint az átlag kis eltérése. A forráshiány miatt 3 pontot kapott válaszok a keresés hibái, ezért az átlagot nélkülük is megadjuk (ez mutatja, mennyire jól dolgozik a nyelvi modell abból, amit kap). 12 válasznál az átlag bizonytalansága kb. ±0,4–0,5 pont, így a korábbi 4,1-es átlaggal (8 válasz, régi adat) csak nagyvonalakban vethető össze. Szilvia végül nem 12, hanem mind a 60 választ pontozta; a küszöböket ezért arányosan alkalmaztuk (fent), és az átlag bizonytalansága így kb. ±0,2 pont.

**A kiértékelés megjelenítése (2026. november 25.).** A kiértékelés kérdésenként a jó cikk helyezését is rögzíti (az első 10 találat között, vagy hogy nincs köztük), a kérdés nyelvét és a várt cikket. A felület Kiértékelés fülén, a jelentésben és a notebook 6. szakaszában egy négyzetrács mutatja az eredményt: egy négyzet egy kérdés, nyelvenként egy sor, a szín a helyezés (sötétkék: első, kék: 2–5., világoskék: 6–10., szürke: nincs az első 10-ben), a szám a helyezés, és a sor végén az első 5-be került kérdések aránya. A színek egy kék árnyalat lépései, mert a kategóriák sorrendet jelentenek (a sötétebb a jobb); a „nincs” semleges szürke. Mellette a kézi pontozás ábrája áll: 20 válaszig válaszonként egy sáv (a sávra mutatva az indoklás), több válasznál a pontok eloszlása nyelvenként és összesen (a két rossz pont meleg, a semleges 3 szürke, a két jó pont kék színnel; a sávra mutatva a kérdéskódok). A Kiértékelés fül és a jelentés közérthető bevezetőt kapott: mit mér a fül, miért a keresést mérjük, és hogyan olvasható az ábra.

A leadás után Szilvia a teljes megoldást újra átnézte ([ellenőrzési összefoglaló](https://github.com/bandi137/w12-trendfigyelo/blob/0598356/eval/W12_vizsgalati_osszefoglalo_SzS_2026-11-23.md)): a Python-kódot, a notebookot, a dokumentációt és a közzétett jelentést, tesztekkel, modellválaszokkal és böngészős, mobilméretű próbákkal. Mind a 32 offline teszt lefutott. Több olyan hibát is reprodukált, amelyet a tesztek nem fednek le; ezek a 6. pontba kerültek. A legfontosabb új hibák: a nyilvános felület jelszó nélkül is elindulhat, a tématérképen a kattintásra nyíló arXiv-hivatkozás nem működik, és mobilméretben a trendgrafikon használhatatlanná szűkül. Ezeket az általa javasolt első körben még aznap kijavítottuk (6. pont, „Javítva”). Az azóta változott részek kipróbálása Szilvia tesztelési feladata ([eval/ellenorzes.md](eval/ellenorzes.md)).

**Az első leadás mérése (összevetésként).** A november 16-i leadáskor a keresést 20 kérdésen (10 magyar, 10 angol) értékeltük a 4800 cikkes, hónap végi mintán; 8 kiválasztott válasz kézi pontozásának átlaga 4,1 volt (pontok: 5, 5, 5, 5, 4, 3, 3, 3). Az eredmények rögzített linken: [eval.csv](https://github.com/bandi137/w12-trendfigyelo/blob/3035bde/eval/eval.csv), [qa_pontozas.csv](https://github.com/bandi137/w12-trendfigyelo/blob/3035bde/eval/qa_pontozas.csv).

| Mérőszám | Találatot adó kérdések | Eredmény | magyar kérdések | angol kérdések |
|---|---:|---:|---:|---:|
| hit@1 | 12/20 | 60% | 4/10 | 8/10 |
| hit@5 | 16/20 | 80% | 6/10 | 10/10 |
| hit@10 | 16/20 | 80% | 6/10 | 10/10 |

### 4.7. Tématérkép

A megoldást látványosabbá akartuk tenni. Ennek első eredménye a cikkek interaktív tématérképe ([topic_map.png](screenshots/topic_map.png): a végleges adat térképe a Gradio-felületen, egy feltett kérdéssel és az öt átadott forrás számozott címkéjével). A térkép a Gradio-felület Tématérkép fülén, a notebook 5. szakaszában és a közzétett jelentésben is megjelenik.

- **Mit mutat:** minden pont egy cikk. A 768 dimenziós vektorokat a UMAP-módszer vetíti síkba, így a hasonló tartalmú cikkek egymás mellé kerülnek. A pont színe a cikk témájának növekedése (4.5): piros, ha a téma részaránya nőtt, kék, ha csökkent. A témák neve a téma foltja fölött áll, a három leggyorsabban növő témáé félkövér.
- **Tengelyek:** a két tengelynek nincs jelentése és mértékegysége. Nem két kiválasztott tulajdonságot mérnek: ez az a két szám, amellyel a UMAP a vektorok szomszédságait a legjobban vissza tudja adni. A vektorok dimenziója a vektorizáló modelltől függ: az általunk használt `multilingual-e5-base` 768 dimenziós vektort ad, más modell (`EMB_MODEL`) mást; a jelentés a ténylegesen használt értéket írja ki. A koordináták normáltak (átlag 0, szórás 1), a két tengely léptéke azonos, és a térkép a megjelenítéskor el is fordul, ezért egyik irány sem kitüntetett. Leolvasni azt lehet, mi van közel egymáshoz: a közeli cikkek és témák tartalmilag hasonlók. A távoli foltok közti távolság nem mérőszám, mert a UMAP a távoli viszonyokat kevésbé őrzi meg, és a foltok széthúzása is módosítja őket.
- **Kérdés a térképen:** a Gradio-felület Tématérkép fülén egy jelölőnégyzettel a Kérdezz fülön feltett kérdések is a térképre tehetők (amíg ott nincs kérdés, a jelölőnégyzet inaktív és üres; a notebookban feltett kérdések ezt nem kapcsolják be); a legutóbbi kérdés látszik, a többi a térkép bal felső menüjéből választható. A ★ a kérdés helye, a karikák a modellnek átadott források, vonallal a kérdéshez kötve, és mindegyikhez egy számozott címke („1”–„5”), amely a kérdés köré legyezve áll és a saját forrására mutat. A számozásra azért van szükség, mert a források gyakran egyetlen kis foltba esnek, közvetlenül a csillag alá, és külön karikaként nem különböztethetők meg. A közzétett jelentés térképén a „Kérdések és válaszok” összes kérdése szerepel ugyanígy; a notebookban az 5. szakasz egy cellája rajzolja ki a 4. szakasz kérdéseit. A kérdés helye a hozzá leghasonlóbb 10 cikk térképhelyének súlyozott átlaga (a hasonlóság szerint egyre nagyobb súllyal). Így a kérdés ugyanazokon a megjelenítési lépéseken megy át, mint a cikkek, és nem kell hozzá újra futtatni a UMAP-ot; a helye ezért közelítő. A térképről leolvasható, hogy a modell egy témából vagy több, egymástól távoli témából kapott-e forrásokat.
- **Használat:** a térkép alatti csúszkával egy hónap cikkei emelhetők ki; a közzétett jelentésben a lejátszás végiglépteti a hónapokat. Egy pontra mutatva látszik a cikk címe, hónapja és témája; a jelentésben kattintásra megnyílik a cikk az arXivon. A jelentésben a térkép mobilméretben és sötét módban is olvasható.
- **Megjelenítés:** a nyers vetítésben a témák egymásba folynak. Hogy kivehetők legyenek, megjelenítéskor minden cikk a témája közepe felé húzódik, a távolság állítható hányadával (alapérték 0,5; 0 = a nyers felhő). Ezután a témák foltjai kissé széthúzódnak, hogy ne torlódjanak egymásra, majd a térkép fekvő tájolásba fordul. Ezek a lépések csak a megjelenítést érintik: a Drive-on tárolt koordináták nem változnak, a pontok pedig a vektorok szerinti szomszédaik közelében maradnak. A térkép felirata ezt jelzi is.
- **Számítás:** a koordináták kiszámítása az első futáskor 1–2 perc, utána a Drive-ról töltődnek be (`terkep.npy`). Az összehúzás erőssége a notebookban (`MAP_PULL`) és a Gradio-felület csúszkáján újraszámolás nélkül állítható.

A végleges megoldáshoz három, valódi adaton kipróbált változaton keresztül jutottunk el (5.10):

1. A felügyelet nélküli vetítés egyetlen, nehezen olvasható „mákos felhőt” adott, a témák keveredtek.
2. A témacímkékkel felügyelt UMAP jól elkülönülő szigeteket adott, de ezek túl élesek voltak: a valóságban a témák egymásba folynak. Kiderült, hogy a UMAP felügyelete nem fokozatos, már a legkisebb súly is éles szigeteket ad.
3. A végleges változat a felügyelet nélküli vetítést használja, és a témákat megjelenítéskor, állítható erővel húzza össze.

Egy technikai akadály is felmerült. A Colab és a Gradio a Plotly régebbi, 2.x változatát használja, amelyben a hónapok animációja eltüntette a pontokat. A hónapcsúszka ezért animáció helyett egyszerű átszínezéssel működik, a lejátszást pedig a közzétett jelentésben egy rövid JavaScript végzi.

## 5. Tanulságok

### 5.1. A feladat határainak kijelölése technikai döntés

Kezdetben a feladatot túldimenzionáltuk. A folyamatosan működő webalkalmazás, a saját gépes futtatás és a helyi nyelvi modell mind lehetséges irány volt, de további üzemeltetési feladatokat is hozott volna. A Colab választásával a rendelkezésre álló időt a RAG-folyamat megismerésére és a prototípus ellenőrzésére tudtuk fordítani.

A Google Colab prototípusfejlesztésre és tanulásra bevált. Egy hasonló feladatot legközelebb is egy végigfuttatható, körülhatárolt prototípussal kezdenénk. Az állandó szolgáltatás kialakítását külön fejlesztési szakaszként kezelnénk, saját erőforrás- és költségtervvel.

### 5.2. A futtatókörnyezet az alkalmazás része

A programozási feladatot nem éreztük különösen bonyolultnak; az MI által javasolt megoldások többnyire már az első futtatáskor működtek. Az elakadások jelentős része a környezethez és a hozzáférésekhez kapcsolódott: nem elérhető modellnevet állítottunk be (a `gemini-2.5-flash` néhány hónap alatt elérhetetlenné vált az új felhasználóknak), nem volt megadva az API-kulcs, illetve kódfrissítés után nem definiált változó okozott hibát. A Colab Pythonja sem azonos egy helyi Pythonnal: az IPython autoreload a hiányzó `imp` modul miatt el sem indult, ezt helyi teszt nem fogta volna meg. Esti használatkor átmeneti, szervertúlterhelésnek tulajdonított fennakadás is előfordult, amely néhány perc várakozás után megszűnt.

A Gemini ezekhez használható hibakeresési tanácsokat adott. A tapasztalatból azt visszük tovább, hogy az induló ellenőrzésnek a modell elérhetőségére, a kulcsokra, a jogosultságokra és a munkamenet állapotára is ki kell terjednie. A frissítést követő teljes, sorrendhelyes próba különösen fontos notebookos munkánál.

### 5.3. A munkamenet és a tartós adatok külön kezelést igényelnek

A Colab-munkamenet megszűnhet, miközben a cikkállományra és a számított vektorokra a következő alkalommal is szükség van. Ez indokolta a Drive-os mentést, a hónaponkénti adattárolást és a vektorok gyorsítótárazását. A projekt újraindításához így felhasználhatók a már letöltött adatok és az elkészült vektorok.

Egy következő projektben már a tervezéskor rögzítenénk, mi számítható újra, minek az előállítása időigényes, és mely eredményeket kell változatlanul megőrizni. A futtatókörnyezet, a kód, az adat és a mérési eredmény helyét külön is dokumentálnánk.

### 5.4. A fiókok és erőforrások áttekintése időt takarít meg

Mindketten több Google-fiókkal rendelkezünk. Zavart okozott a különböző fiókokhoz tartozó tárhelyek áttekintése, valamint az, hogy melyik fiókkal milyen MI-modellhez férünk hozzá. A futásokhoz végül egységesen a `gemini-3.5-flash-lite` modellt használtuk. Csak később derült ki, hogy Szilvia egy másik fiókjával Pro modellhez is hozzáférhetett volna.

Legközelebb az induláskor elkészítenénk egy rövid erőforrástérképet: melyik fiókhoz tartozik a notebook, az adattárhely, az API-hozzáférés és a használható modell. Ez segítené a fejlesztési erőforrások tudatos összpontosítását és az azonos beállításokkal végzett tesztelést.

### 5.5. Az együttműködéshez közös kód és közös helyzetkép is kell

A GitHub megkönnyítette a közös munkát és a fájlok átadását. A fejlesztési fázisok összehangolását és a folytatást a Claude részösszefoglalói nagyban segítették. Ezekhez szóbeli egyeztetés is társult: két szomszédos íróasztalnál dolgoztunk, így az elakadásokat közvetlenül is meg tudtuk beszélni.

Ezt a munkamódszert megtartanánk. Egy fejlesztési szakasz végén érdemes röviden rögzíteni az aktuális állapotot, a kipróbált megoldást, a nyitott hibákat és a következő lépést. Így a folytatásnak ellenőrizhető kiindulópontja van, és könnyebb átadni a feladatot egymásnak vagy egy MI-asszisztensnek.

### 5.6. A visszakeresést és a válaszgenerálást külön kell értékelni

A tesztek az előre várt hibafajtákra adtak konkrét példákat. A képi bizonyíték és a hétköznapi tudás ütközéséről szóló magyar kérdésnél a megfelelő CDH-Bench cikk nem került az öt átadott forrás közé. A modell jelezte a forráshiányt. Más esetben, az angol–maráthi fordítás kérdésénél a megfelelő cikk az első találat volt, és a válasz tartalma is megfelelt az absztraktnak, de a modell `2601.09725` helyett `2501.09725` azonosítóra hivatkozott. Ezt a hivatkozás-ellenőrző jelezte. Ugyanez a hibatípus a november 5-i első futásban is előfordult (`2602.21262` → `2601.21262`): a hivatkozásokat géppel kell ellenőrizni, szemmel nem tűnik fel.

Az első példa a visszakeresés korlátját, a második a generált hivatkozás hibáját mutatja. A hit@k ezért a keresést jellemzi; a válasz minőségének megítéléséhez az állításokat és a hivatkozásokat is össze kell vetni a forrásokkal. Az adatbázisban szereplő cikk csak akkor segítheti a válaszgenerálást, ha bekerül az átadott kontextusba.

### 5.7. A megbízhatóság követelménye a felhasználástól függ

Az ilyen hibákra számítottunk. A prototípus tesztelése konkrétan megmutatta, milyen pontokon lenne szükség további ellenőrzésre. A forráshiány korrekt jelzése fontos viselkedés, ugyanakkor a felhasználó eredeti kérdése ilyenkor megválaszolatlan marad.

Egy továbbfejlesztett vagy érzékenyebb alkalmazásnál mindenképpen többszintű ellenőrzést tartanánk szükségesnek. Ennek részletes megtervezése még további feladat. A mostani megoldásban a visszakeresési mérés, a forrásazonosítók ellenőrzése és a kiválasztott válaszok tartalmi összevetése ad támpontot a korlátok megismeréséhez.

A trendek értelmezésénél is fontos a mérés határa. Az első leadás havi 400 cikkes mintája csak a hónapok utolsó napjait fedte le; a végleges, napi bontású letöltés ezt megszüntette (4.4). A növekedési mutató simítást alkalmaz (4.5), és a témák gépi címkék, ezért egy téma növekedése a témaarány változását jelenti, nem egy kutatási irány „sikerét”. A tesztkérdésekben a magyar és angol kérdések eltérő témájúak, így eredményeik különbségéből a nyelv önálló hatása nem állapítható meg.

### 5.8. A nyelvi modell által írt összefoglaló többet állít, mint amit a mérés alátámaszt

A november 15-i közzétett összefoglaló a témák gyakoriságából arra is következtet, hogy „a technológia nemcsak olcsóbbá, de okosabbá is válik”, és egy téma „robbanásszerű, tízszeres növekedését” emeli ki. A november 23-i, újragenerált összefoglaló ugyanezt a hibát mutatja: szerinte a növekvő témák célja, hogy a modelleket „olcsóbbá, pontosabbá és könnyebben kezelhetővé” tegyék. A mérés csak részarányok változását mutatja a vizsgált mintában; ok-okozati vagy minőségi állítást nem támaszt alá. A tízszeres növekedésű téma („Keresőoptimalizálás és értékelés”, 318 cikk, kulcsszavai: answer, accuracy, evidence, points, does, judge) ráadásul inkább gyűjtőtémának látszik, mint egy jól körülhatárolt kutatási iránynak. A kulcsszavas témacímkék korábban is félrevezetőek voltak: az első futás leggyorsabban növő témájának kulcsszavai („tajik, sealed, odrl”) egyetlen cikkből származó ritka szavak voltak, ezt a legalább 5 cikkben előforduló szavak szűrése javította. A november 25-i, már a végleges adatból készült összefoglaló is ugyanígy fogalmazott: szerinte a terület „határozottan elmozdult az egyszerű modellépítéstől a megbízhatóság felé”, és a legnagyobb növekedés „azt jelzi, hogy a kutatók felerősítették” a hibák kiszűrését – miközben a legnagyobb növekedésű téma ezúttal is gyűjtőtémának látszik (4.4). Az összefoglaló promptját november 28-án szigorítottuk: csak a mért részarányokról írhat, okot és minősítést nem állíthat, és jeleznie kell, hogy a számok a témaarányokról szólnak (6. pont). A november 28-i végleges jelentés összefoglalója már ennek megfelelően fogalmaz: az elején kimondja, hogy a számok a témaarányok változását mutatják, és nem tükrözik a kutatások minőségét vagy hatását, utána csak a témák részarányának változását sorolja fel, ok-okozati vagy minősítő állítás nélkül. A prompt azonban csak kérés, nem garancia: egy újabb futásnál ugyanezt ellenőrizni kell.

### 5.9. Ugyanaz a projekt eltérő tudást adott kettőnknek

**András:** az MI-vel támogatott fejlesztésben és a Colab használatában már volt tapasztalatom. Számomra elsősorban a RAG és a Gradio-alkalmazás jelentett újdonságot. A projektben egy közös folyamat részeként tudtam kipróbálni az adatgyűjtést, a vektorizálást, a visszakeresést, a válaszgenerálást és az értékelést.

**Szilvia:** korábban főleg ChatGPT-t használtam, a Claude-dal most kezdtem dolgozni. Több programozási tapasztalatom volt Matlabban, a Python-ismereteim a feladat során gazdagodtak. Újdonság volt számomra a GitHubbal összekapcsolt Claude és a Colab használata is.

A következő közös fejlesztésben megtartanánk a Colabot a prototípus kipróbálásához, a GitHubot az együttműködéshez, valamint a részösszefoglalókat a folytatás megkönnyítésére. A fiókok, hozzáférések és fejlesztési erőforrások rendezését viszont már a munka elején elvégeznénk.

### 5.10. A látványos megjelenítés is értelmezés

A tématérkép három változatán keresztül jutottunk el egy olyan képhez, amely egyszerre olvasható és nem állít többet az adatnál (4.7). Az éles, jól elkülönülő szigetek a legrendezettebb képet adták, de ez a rendezettség a témacímkékből származott, nem a cikkek tartalmából: azt sugallta, hogy a témák élesen elválnak, holott a valóságban egymásba folynak. A végleges változatban a pontok helyzete a vektorokból adódik, a témák kiemelése pedig egyetlen, megnevezett és állítható megjelenítési lépés, amelyet a térkép felirata is jelez.

A tapasztalatból azt visszük tovább, hogy egy vizualizáció minden olyan lépését, amely nem közvetlenül az adatból következik, meg kell nevezni, és lehetőleg állíthatóvá kell tenni. A megfelelő beállítást valódi adaton, a felhasználó szemével kell kiválasztani: a kitalált próbaadatokon mindhárom változat elfogadhatónak látszott.

### 5.11. A független ellenőrzés olyan hibát is talál, amelyet a tesztek nem

Az offline tesztek mind lefutottak, Szilvia ellenőrzése mégis több valódi hibát talált (4.6). A tématérkép kattintható hivatkozásánál a teszt csak azt ellenőrizte, hogy a szkript bekerül-e a jelentésbe, azt nem, hogy működik-e; a JavaScript-minta hibás escape-elése így észrevétlen maradt. Hasonló a Plotly-verzió esete: a fejlesztői környezetben a hónapok animációja működött, a Colab régebbi Plotly-verziójával nem.

Az automatikus tesztek és a böngészőben, a tényleges futtatókörnyezetben végzett kipróbálás tehát kiegészítik egymást. A munkamegosztásunkban ez a szerep természetesen adódott: aki nem írta a kódot, más szemmel nézi az eredményt.

### 5.12. Az MI-támogatás legnagyobb haszna: elmaradnak a zsákutcák

Személyes tapasztalatunk szerint az MI-vel támogatott fejlesztés hangsúlyos előnye, hogy a felmerülő kérdésekre és hibaüzenetekre gyorsan megvan a válasz: nem kell órákig kézikönyveket lapozni és fórumokat böngészni. A projektben ez a Colab-környezet hibáinál (elérhetetlenné vált modellnév, hiányzó modul, túlterhelt szerver, hiányzó GPU), a Plotly-változatok eltérésénél és a GitHub-közzététel beállításánál is így volt: a hibaüzenet bemásolása után többnyire percek alatt kiderült az ok és a javítás.

Ez a kényelem felületességgel is fenyegethet. Aki csak azt kérdezi meg, mit kell csinálni, működő megoldáshoz jut, de nem érti, miért működik, és a következő hasonló helyzetben ugyanott tart. Ezt el lehet kerülni, ha az MI-től nemcsak a teendőt kérdezzük meg, hanem azt is, hogy miért, és a magyarázatot megpróbáljuk megérteni. Mi is így jártunk el például a tématérkép tengelyeinél (mit mutat a két tengely, és miért 768 dimenziósak a vektorok) vagy a növekedési mutató simításánál; ezek a magyarázatok a dokumentációba is bekerültek (4.5, 4.7). A kézi pontozásnál Szilvia ugyanígy használta a ChatGPT-t (GPT-6.2 Astra, interaktív módban): a szakcikkek egyes fogalmait magyaráztatta el vele, a válaszok és a cikkek összevetését és a pontozást viszont maga végezte (4.6).

Az MI nagy értéke, hogy megspórolja a kézikönyvek és fórumok bújásának fárasztó és sokszor céltalan zsákutcáit. A felszabaduló idő a megértésre és az eredmények ellenőrzésére fordítható.

### 5.13. A nagyobb adat nehezebb keresési feladat

A végleges, 25 625 cikkes állományon a keresés eredménye jóval rosszabb lett, mint az első leadás 4800 cikkén (hit@5: 53%, illetve 80%; 4.6). A mérés két hatást mutatott: a több cikk között több a hasonló versenytárs, és az átfogalmazott, köznyelvibb kérdésekhez nehezebb megtalálni a szakcikket. Az első leadás jobb eredménye tehát részben a kis és szűk állománynak volt köszönhető. A válaszok pontozása azt is megmutatta, hogy a szűk keresztmetszet a keresés: ahol a várt cikk az átadott forrásokba került, a válaszok átlaga 4,28 volt, ahol nem, ott a modell legtöbbször csak a forráshiányt tudta őszintén jelezni.

Ebből azt visszük tovább, hogy egy RAG-rendszer keresését a valódi méretű adaton és a valódi felhasználók megfogalmazásával kell mérni, és hogy a magyar kérdések (angol cikkekhez) külön figyelmet igényelnek: a kérdés angolra fordítása a keresés előtt, vagy a kulcsszavas és a szemantikus keresés összekapcsolása a legkézenfekvőbb javítás (6. pont).

### 5.14. A prompt mintája is utasítás

A `RAG_PROMPT` a hivatkozás formáját egy mintával mutatta meg („pl. [2501.01234]”). Hetekig nem okozott gondot, a 60 kérdéses mérésben azonban öt válasz minden állítását erre az azonosítóra hivatkozta, amely történetesen egy valódi, neutroncsillagokról szóló cikké. A válaszok tartalma helyes volt, a hivatkozásuk nem; mindkét gépi ellenőrző jelezte, és Szilvia 2 ponttal értékelte őket (4.6). A nyelvi modell a mintát nem szemléltetésnek, hanem behelyettesítendő értéknek tekintette.

A javítás egyszerű volt: a minta most nem valódi azonosító alakú (`[ÉÉHH.SSSSS]`), és a prompt kifejezetten kéri, hogy csak a listában szereplő azonosítót használja. Az öt kérdés újramérésekor egyik válasz sem hivatkozott a mintára, a pontjuk 2-ről átlagosan 4,4-re nőtt. A tanulság általánosabb: a promptban álló példát a modell bemásolhatja, ezért a példának a valódi adatoktól egyértelműen különböznie kell, és a kimenet gépi ellenőrzése akkor is kell, ha a hiba ritka.

### 5.15. A gépi ellenőrzés és az emberi pontozás egymást egészíti ki

A hivatkozások tartalmi ellenőrzése (egy második modellhívás) az első pontozáskor a 132 hivatkozott állításból 20-at jelölt nem alátámasztottnak, és ebből 15 valódi hiba volt (a fenti mintaazonosító); a végleges válaszlapon már csak 5 ilyen maradt a 130-ból. Szilvia pontozása ugyanakkor két olyan állítást is talált, amelyet a gépi ellenőrző elfogadott, pedig az absztrakt kevesebbet mondott (4.6). A gépi ellenőrzés tehát gyors, minden válaszra lefuttatható szűrő, amely a durva hibákat megtalálja, de engedékenyebb az embernél; a finomabb túlzásokhoz emberi olvasás kell. A válaszlap ezért a gépi ítéleteket is a pontozó elé teszi: a pontozó ezekből indul ki, de a végső ítélet az övé.

## 6. Ismert hibák, szükséges módosítások és továbbfejlesztési lehetőségek

Az első leadás előtt a kódot szándékosan nem változtattuk meg (kivéve a felület jelszavas védelmét), hogy a repó megegyezzen azzal, amivel a közzétett eredmények készültek. A határidő meghosszabbítása után a tématérkép (4.7) és a kiértékelés megjelenítése (4.6) készült el, és kijavítottuk Szilvia leadás utáni ellenőrzésének ([ellenőrzési összefoglaló](https://github.com/bandi137/w12-trendfigyelo/blob/0598356/eval/W12_vizsgalati_osszefoglalo_SzS_2026-11-23.md)) és a november 25–28-i próbáinak megállapításait. Az ellenőrzés menetét és eredményét az [eval/ellenorzes.md](eval/ellenorzes.md) rögzíti; a tesztfeladatok mind lefutottak.

### Javítva (2026. november 23–28.)

Szilvia ellenőrzésének első és második köre (a gyorsítótárak és a modellválaszok feldolgozása), későbbi megállapításai, valamint a futás közben előjött hibák (a Gemini túlterheltsége, a Gradio megosztó szerverének kiesése). Mindegyikhez új offline teszt tartozik, a böngészőben látható javításokat a Colabéval azonos Plotly-verzióval (2.35) asztali és mobilméretben, világos és sötét módban is kipróbáltuk.

| Hol | Hiba | Javítás |
|---|---|---|
| `app.py` – a felület indítása | `UI_PASSWORD` nélkül a nyilvános felület is elindult, csak figyelmeztetett; beállított `GITHUB_TOKEN` mellett a link birtokosa közzétehetett volna, és az API-keretet is használhatta volna. | Nyilvános (`share`) indításnál jelszó nélkül hibaüzenettel leáll; helyi indításnál jelszó nélkül is elindul. |
| `rag.py` – hónapszűrés | Ha a kiválasztott időszakban kevesebb cikk volt a kértnél, a hiányt régebbi cikkekkel töltötte fel (−1 ponttal); üres időszaknál is adott találatot ([errors.md](https://github.com/bandi137/w12-trendfigyelo/blob/0598356/eval/errors.md)). | Előbb szűr, és csak a szűrt cikkek közül választ; kevesebb cikknél kevesebb találatot ad. Üres időszaknál a nyelvi modellt meg sem hívja, és jelzi, hogy nincs forrás. |
| `tmap.py` – kattintás a térképen | A cikkazonosítót ellenőrző JavaScript-mintában duplán escape-elt `\d` miatt minden azonosítót elutasított, így a kattintásra nem nyílt meg a cikk (5.11). | Nyers szövegként kerül a jelentésbe; a teszt a jelentésből kiolvasott mintát valódi azonosítókkal (és ha elérhető, Node.js-sel) ki is próbálja. A régi kódon a teszt elbukik. |
| `tmap.py` – tématérkép a böngészőben | Keskenyre méretezés után üres maradt; sötét módban a szürke dobozokban a szürke feliratok nehezen voltak olvashatók. | Minden méretváltozáskor a teljes elrendezés (a szélesség is) újraszámolódik; a szélekhez közeli nevek nem lógnak ki, a csúszka nem csúszik a lejátszás gombra. Sötét módban sötét feliratdobozok világos szöveggel. |
| `report.py` – trendgrafikon | A rögzített 270 pixeles jobb margó mobilméretben szinte elfogyasztotta a rajzterületet. | 640 pixel alatt a vonalvégi nevek helyett jelmagyarázat jelenik meg a grafikon alatt, a margó kicsi, a cím rövid; asztali méretben változatlan. |
| `embed.py` – vektor-gyorsítótár | Változatlan azonosító mellett módosult címhez vagy absztrakthoz a régi vektort használta ([errors.md](https://github.com/bandi137/w12-trendfigyelo/blob/0598356/eval/errors.md)). | Cikkenként ellenőrzőösszeg az azonosítóból, a címből és az absztraktból. Csak az új vagy tartalmában módosult cikkek vektorizálódnak újra, a többi a tárolt fájlból jön (egy új hónapnál így 400 cikk, nem 4800). A régi formátumú tárolás egyszer teljesen újraszámolódik. |
| `tmap.py` – térkép-gyorsítótár | Az ellenőrzőösszeg csak a vektorok első nyolc komponensét nézte. | A teljes vektor számít; a régi tárolás egyszer újraszámolódik. |
| `trends.py` – témanevek | Szabályos, de hibás típusú JSON-nál (lista a szótár helyett, szám a név helyett) kivétel keletkezett ([errors.md](https://github.com/bandi137/w12-trendfigyelo/blob/0598356/eval/errors.md)). | A szótár- és szövegtípusokat is ellenőrzi; hibás értéknél az első kulcsszó lesz a név, a leírás üres. |
| `rag.py`, `app.py` – válasznyelv | Angol kérdésben az „MI”, a „van der Waals” vagy a „résumé” magyar választ állíthatott be ([errors.md](https://github.com/bandi137/w12-trendfigyelo/blob/0598356/eval/errors.md)). | A felületen választható: automatikus, magyar vagy angol (a notebookban `lang="hu"` / `"en"`); az automatikus felismerés maradt az alapértelmezés. |
| `rag.py`, `app.py`, `report.py` – hivatkozás-ellenőrzés | Csak azt vizsgálta, hogy az idézett azonosító az átadott források között volt-e. | Jelzi azt is, ha a válasz egyetlen átadott forrásra sem hivatkozik (a felületen, a notebookban és a jelentésben). A tartalmi ellenőrzést lásd a következő sorban. |
| `verify.py`, `rag.py`, `app.py`, `report.py` – hivatkozások tartalmi ellenőrzése | Szilvia megállapítása: a program csak az azonosítókat ellenőrizte, azt nem, hogy a hivatkozott cikk alátámasztja-e az állítást. | A válasz hivatkozást tartalmazó mondatait (állításait) egy második modellhívás (`VERIFY_PROMPT`) a hivatkozott cikkek absztraktjával veti össze; állításonként ✅ alátámasztja / ⚠️ részben / ❌ nem támasztja alá, rövid indoklással. A felületen a válasz alatt összegzés és a gyanús állítások, a jelentésben lenyitható lista, a notebookban kiírás; a naplóba is bekerül. A Kérdezz fülön kikapcsolható (`CHECK_CLAIMS` a notebookban). Ha az ellenőrzés hibára fut, a válasz megmarad, csak jelzi. Korlát: az ellenőrző ugyanaz a modell, és csak az absztraktot látja; az ítélet jelzés, nem bizonyíték. |
| `report.py` – mintavétel | A jelentés nem jelezte, hogy havonta legfeljebb 400 cikk, a hónap végén beküldöttek szerepelnek. | A trendek szakasz bevezetője közli a havi mintát és azt, hogy a trendek erre vonatkoznak. |
| `tmap.py` – „Témák összehúzása” csúszka | A csúszka 0 és kb. 0,6 között hatástalan volt: a foltok széthúzása az összehúzás után futott, és mindig ugyanakkora távolságra tolta szét őket, így a kép csak átméreteződött. | A foltok helyét a rögzített alapértékkel (0,5) számolja, a csúszka csak azt állítja, mennyire tömörek a foltok; a térkép elforgatása sem függ tőle. Az alapértéknél a kép változatlan. |
| `trends.py` – a témák leírása | Az új adattal futtatva a trendtáblázatból eltűntek a témák leírásai; a nevek megmaradtak. A modell válasza valószínűleg más kulcsot vagy alakot használt, mint amit a feldolgozás várt, és a hiányos eredmény a Drive-ra is mentődött, így újrafuttatáskor sem javult. | A feldolgozás az egyértelmű eltéréseket is elfogadja (ékezetes vagy angol kulcs, pl. „leírás”, „description”; lista; becsomagolt szótár). A modell nyers válasza a `valasz_temanevek.txt`-be kerül. Ha egy témának nincs leírása, a notebook figyelmeztet, és a következő futás újra megkérdezi a modellt (a hiányos tárolt nevek nem számítanak). |
| `report.py`, `trends.py`, `app.py`, notebook – a növekedési mutató leírása | Szilvia megállapítása: a jelentés és a grafikon egyszerű hányadost ígért („utolsó 3 hó / első 3 hó”), pedig a képlet mindkét részarányhoz 0,5 százalékpontot ad (4.5). | A pontos leírás egy helyen (`trends.growth_note()`), és ez jelenik meg a jelentés Trendek részében, a felület Trendek fülén és a notebook 5. szakaszában, példával (1 %-ról 10 %-ra: 7×, nem 10×); a grafikonok alcíme és a tématérkép címe is jelzi a simítást. Teszt ellenőrzi, hogy a példa a képlet szerinti értéket adja. A „vizsgált havi minta” megszorítás a napi bontású letöltéssel nagyrészt okafogyott; a jelentés a mintavételt külön mondatban írja le. |
| `app.py`, `report.py` – a közzététel | Szilvia megállapítása: a jelentésbe a munkamenet összes kérdés–válasza bekerült (a próbakérdések is), és az aznapi újabb közzététel felülírta az azonos napi archív oldalt (november 24-én négy közzététel volt, csak az utolsó maradt meg). | A Közzététel fülön jelölőnégyzetekkel választható ki, mely kérdés–válaszok kerüljenek a jelentésbe és a tématérképére (mellettük: honnan jött a kérdés, és a hivatkozás-ellenőrzés eredménye; „Mind” / „Egyik sem”); az előnézet is ezt mutatja. Az archív oldal neve dátum és helyi időpont (`ÉÉÉÉ-HH-NN_ÓÓPP`), az archívumban „2026-11-25 17:12” alakban; a jelentés időpontja is helyi idő (a Colab órája UTC). |
| `publish.py`, `app.py` – archív jelentések törlése | Archív jelentést csak a GitHubon, kézzel lehetett törölni, és a rá mutató linkek halottak maradtak a kezdőoldalon és a későbbi archív oldalakon. | A Közzététel fül „Archív jelentések törlése” része: listázás, kijelölés, megerősítés; egy commitban törli a fájlokat, és a kezdőoldal, valamint a megmaradó archív oldalak archívumlistájából kiveszi a rájuk mutató linkeket (a jelentések tartalmát nem számolja újra). A törölt fájl a git-előzményekben megmarad. |
| `tmap.py` – a térkép-gyorsítótár és a `seed` | Szilvia november 25-i megállapítása: a tárolt térkép ellenőrzése a véletlen kezdőértéket nem figyelte, más `seed` mellett a régi térkép töltődhetett be (az alapbeállítással nem okozott hibát). | A `seed` is az ellenőrző adatok része; a korábbi, `seed` nélküli tárolás az alapértékkel készültnek számít. |
| `app.py` – a kérdés jelölőnégyzete | Indításkor bejelölt és aktív volt, bár a felületen még nem tettünk fel kérdést: a notebook 4. szakaszának kérdései is beszámítottak. | Csak a Kérdezz fülön feltett kérdések számítanak; a felület indulásakor a jelölőnégyzet üres és inaktív. A közzétett jelentés térképén továbbra is minden kérdés szerepel. |
| `app.py` – visszajelzés a felületen | A lassú műveleteknél (pl. „Összefoglaló írása”) kattintás után semmi nem jelezte, hogy a rendszer dolgozik. | A gomb „⏳ …” feliratot kap és letiltódik, alatta megjelenik, mi történik és nagyjából mennyi ideig tart; a végén (hiba esetén is) visszaáll. Minden lassú gombnál: Kérdezek, Térkép rajzolása, Témák számítása, Összefoglaló írása, Kiértékelés, Előnézet, Közzététel. |
| `app.py`, `tmap.py` – kérdés a térképen | A Kérdezz fülön a válasz alatti térkép nem követte a Tématérkép fül beállításait, és a források nem látszottak: mind egy kis foltban voltak, a csillag alatt. | A térkép lekerült a Kérdezz fülről; a Tématérkép fülön jelölőnégyzettel tehetők rá a kérdések (kérdés nélkül inaktív), a beállított összehúzással. A források számozott címkét kapnak, a kérdés köré legyezve; a kérdés rétegei SVG-rétegek, így mindig a pontok fölött vannak. |
| `data.py` – mintavétel (400 cikk-hiba) | Havonta a 400 legutoljára beküldött cikket töltötte le, ami csak a hónap utolsó 3–11 napját fedte le (4.4). | Napi bontású letöltés: a hónap minden napjára külön lekérdezés, naponta legfeljebb `PER_MONTH`/(a hónap napjai) cikk (ha kevesebb jelent meg, mind); a notebookban `PER_MONTH = 3000`, ami a cs.CL-ben szinte a teljes havi anyag. A letöltés módja a `letoltes.json`-ba kerül; a hónap végi mintával letöltött hónapok egyszer automatikusan újratöltődnek. A jelentés a mintavételnek megfelelő szöveget írja ki. |
| `tmap.py` – nagy adat a térképen | Több tízezer pont lassítaná a böngészőt (főleg mobilon), a jelentés pedig sok MB-os lenne. | 6000 pont fölött a képre hónaponként arányos, rögzített véletlen minta kerül; az elrendezés, a témák és nevük, valamint a kérdés forrásai az összes cikkből számolódnak. A cím jelzi a mintát. |
| `prompts.py` – a hivatkozás mintája | A 60 kérdéses mérésben öt válasz minden állítását a `RAG_PROMPT` mintaazonosítójára (`2501.01234`, egy csillagászati cikk) hivatkozta (4.6, 5.14). | A minta nem valódi azonosító alakú (`[ÉÉHH.SSSSS]`), és a prompt kéri, hogy csak a listában szereplő azonosítót használja; teszt ellenőrzi, hogy a promptban nincs valódinak látszó azonosító. |
| `prompts.py` – `SUMMARY_PROMPT` | Az összefoglalók okot és minőséget is állítottak („olcsóbbá és okosabbá válik”, „a kutatók felerősítették…”), holott a mérés csak témaarányokat mutat (5.8). | A prompt csak a mért részarányokról kér szöveget, kifejezetten tiltja az ok-okozati és minősítő állításokat, és kéri annak jelzését, hogy a számok a témaarányokról szólnak. |
| `app.py`, `report.py` – futásrekord | A jelentésből nem derült ki, pontosan milyen adatból és beállításokkal készült; a két letöltés eltérését kézzel kellett rekonstruálni (4.4). | Minden közzététel mellé `docs/futas.json` (és `archiv/<címke>.json`): kódverzió, modellek, beállítások, közzétett kérdések, a kiértékelés összesítése, a `papers.csv` és az `embeddings.npy` SHA-256 ellenőrzőösszege; ez utóbbi a jelentés láblécében is. Archív jelentés törlésekor a rekordja is törlődik. |
| `app.py`, `tunnel.py` – a gradio.live link kiesése | November 28-án órákig nem volt elérhető a Gradio megosztó szervere („Could not create share link”). A Colab saját linkje csak a futtatónak működik: Szilvia a sajátját sem tudta megnyitni (HTTP 404), másnak pedig nem adható tovább. | Ha a gradio.live link nem jön létre, a cella Cloudflare „quick tunnel”-t indít (`cloudflared`, fiók nélkül), és kiírja a nyilvános `https://….trycloudflare.com` címet; a felületet ugyanúgy a jelszó védi. A Colab saját linkje mellette csak tájékoztatásul szerepel. A cella újrafuttatásakor a korábbi felület és alagút leáll, így nem gyűlnek a portok (Szilviánál már a 7864-es port volt használatban). |
| `app.py` – a Közzététel fül listái | Szilvia megállapítása: a közzéteendő kérdések és az archív jelentések egymás mellé ömlesztve, tagolás nélkül jelentek meg. | Soronként egy elem, elválasztó vonallal (Gradio 5 és 6 alatt is). |
| `tmap.py` – a kérdésválasztó telefonon | Szilvia megállapítása: keskeny képernyőn a térkép alá került kérdésválasztó lefelé nyílt, és kilógott a térképből. | Keskeny képernyőn felfelé nyílik. |
| `app.py`, `answersheet.py` – újramérés | A javítás utáni újraméréshez nem lehetett egyes kérdéseket kiválasztani, és egy új válaszlap a pontozás összesítésében felülírta volna a korábbit. | A Kiértékelés fülön a kérdések egyenként kijelölhetők (a legutolsó ponttal; „Legfeljebb 2 pontosak” gomb); minden válaszlap új, időcímkés fájl. A `qa_pontozas.csv` kérdésenként a legutolsó értékelést tartalmazza (`answersheet.merge_sheets`; gomb a felületen, ill. `python -m trendfigyelo.answersheet eval`), a korábbiakat a válaszlapok őrzik. |
| `app.py`, `evalviz.py` – a pontozás betöltése | A kitöltött válaszlapot külön `qa_pontozas.md` néven kellett volna feltölteni, és egy hibásan idézett CSV-sor (vessző a megjegyzésben) leállította volna a felületet. | A pontozás a `qa_pontozas.md`-ből, ennek híján a legújabb kitöltött `valaszlap_*.md`-ből, végül a `qa_pontozas.csv`-ből töltődik; a hibás fájl csak figyelmeztet. 20 válasz fölött a pontok eloszlását mutatja (4.6). |
| `llm.py` – a Gemini hívása | A futás megállt, amikor a Gemini túlterhelt volt (`503 UNAVAILABLE … high demand`): újrapróbálás csak kvótahibánál (429) volt. | Átmeneti szerverhibánál (500, 502, 503, 504) is újrapróbál, rövid, duplázódó várakozással (5, 10, 20, 40 mp); ha minden próbálkozás elfogy, érthető magyar hibaüzenetet ad. Nem átmeneti hibánál (pl. hibás kérés) azonnal leáll. |

### Szükséges módosítások

A prompthiba miatt 2 pontot kapott öt válasz újramérése és újrapontozása november 28-án elkészült (4.6), így ez a tétel lekerült a listáról. Egy tétel maradt:

| Hol | Mit | Miért |
|---|---|---|
| `trends.py`, jelentés | A gyűjtőtémák jelölése (nagy méret és általános kulcsszavak), vagy a témák számának emelése (`N_TOPICS` 35–40) és összevetése. | A leggyorsabban növő téma minden futásban gyűjtőtémának látszott (4.4, 5.8). |

### Továbbfejlesztési lehetőségek

- **A közzététel védelme.** A felület jelszava (Colab Secrets `UI_PASSWORD`) a mostani leadásban elkészült; ezen túl a Közzététel gombhoz külön megerősítés vagy külön jelszó, a `GITHUB_TOKEN` minimális jogosultsággal, és a közzétett jelentés automatikus ellenőrzése (pl. a témák száma, a dátum) a feltöltés előtt.
- **Minőségi teszt erősebb modellel.** A technikai tesztekhez a gyors és olcsó `gemini-3.5-flash-lite` megfelelő; a RAG-válaszok minőségi teszteléséhez erősebb, érvelő modell (pl. `gemini-3.1-pro-preview`, fizetős API) adna tisztább képet. A modellnév egy helyen állítható.
- **A magyar kérdések keresése.** A magyar kérdések angolra fordítása a keresés előtt (query translation) mint kipróbálható javítás; azonos tartalmú magyar–angol kérdéspárok, hogy a magyar és az angol kérdések eltérése (hit@5: 10/30, illetve 22/30) a nyelv hatásaként értelmezhető legyen; megválaszolhatatlan kérdések a forráshiány jelzésének mérésére.
- **Hivatkozás-ellenőrzés javítással.** A tévesen írt azonosítót (egy számjegy eltérés, pl. `2600.00848` → `2607.00848`) a rendszer a legközelebbi átadott azonosítóra javíthatná, és jelölhetné a javítást. A tartalmi ellenőrzést erősebb modell végezhetné, mert a mostani engedékenyebb az embernél (5.15).
- **Témacímkék minősége.** Gyűjtőtémák felismerése (pl. nagy méret és általános kulcsszavak), a témák számának adatvezérelt megválasztása, BERTopic-szerű hierarchikus témák. Témánként néhány reprezentatív cikk és kézzel javítható név megjelenítése; tartós témaazonosítók a futások összevetéséhez. A „Keresőoptimalizálás és értékelés” név felülvizsgálandó: az általános kulcsszavak önmagukban nem igazolják.
- **Pontosabb visszakeresés.** Kulcsszavas és szemantikus keresés összekapcsolása, a találatok újrarangsorolása; kevés vagy gyenge forrásnál annak jelzése, hogy nincs elegendő bizonyíték.
- **Megismételhető futások és automatizált ellenőrzés.** Rögzített csomagverziók; a tesztek automatikus futtatása a GitHubon; a grafikonok böngészős ellenőrzése mobilméretben is; a két Drive helyett már közös, megosztott mappát használunk (4.4).
- **A látványosság további lépései.** Összefoglaló mutatók a jelentés elején (a tématérkép és a kiértékelés megjelenítése elkészült, 4.6–4.7).
- **Összehasonlítás kész eszközzel** (pl. NotebookLM) ugyanazokon a kérdéseken.
- **Állandó szolgáltatás.** Ütemezett havi futás, saját gépen vagy szerveren futó változat helyi nyelvi modellel (Ollama); ennek költség- és erőforrástervét külön szakaszban készítenénk el (5.1).

## 7. Fejlesztési napló (kivonat)

| Dátum | Esemény |
|---|---|
| 2026-09-26 | Projektjavaslat: 10 hetes terv Dockerrel, vektoradatbázissal, webes felülettel; András a trendág, Szilvia a RAG-ág gazdája. |
| 2026-11-04 | Egyszerűsítés egyetlen Colab-notebookra. A `gemini-2.5-flash` 404-et adott, csere `gemini-3.5-flash-lite`-ra. |
| 2026-11-05 | Első valódi futás: 4800 cikk, két mintaválasz, trendtábla, grafikon. Kód modulokba szervezve, c-TF-IDF kulcsszavak, LLM-es témanevek, offline tesztek. GitHub-repó. |
| 2026-11-06 | Colab-hiba (autoreload, `imp`) javítva kézi modul-újratöltéssel. |
| 2026-11-12 | Leadási határidő módosult november 16-ra. Adat letöltve (a közzétett futás alapja). |
| 2026-11-13 | Gradio webes felület; statikus HTML-jelentés és közzététel a GitHub Pages-re; első közzététel. |
| 2026-11-14 | Hónaponkénti adattárolás, `FRISSITES` kapcsoló, letöltési dátum a jelentésben; megjegyzés a modellválasztásról. |
| 2026-11-15 | Grafikon újratervezve; a megjelenített témák száma újraszámolás nélkül állítható; a válasz a kérdés nyelvén; Szilvia 20 tesztkérdése, kiértékelés, 8 pontozott válasz, képernyőképek, kódhibák listája; közzététel 18:38; jelszó a felületen. |
| 2026-11-16 | Leadás. Ezután az oktató meghosszabbította a határidőt. |
| 2026-11-18 | A megoldás átnézése a látványosság szempontjából: tématérkép, kérdés a térképen, a kiértékelés hőtérképe, a trendgrafikon mobilos elrendezése, összefoglaló mutatók; a tématérkép készül el elsőként. |
| 2026-11-22 | Tématérkép (UMAP) a jelentésben, a Gradio-felületen és a notebookban. Valódi adaton „mákos felhő” lett, és a hónapcsúszka eltüntette a pontokat (a Colab Plotly 2.x-e); javítás: témacímkékkel felügyelt UMAP, a csúszka animáció helyett átszínezéssel. |
| 2026-11-23 | A szigetek torlódtak, majd túl élesnek bizonyultak; végleges változat: felügyelet nélküli UMAP és állítható összehúzás. Közzététel a tématérképpel (András, majd Szilvia). Szilvia leadás utáni ellenőrzése: 32 teszt, új hibák (jelszó nélküli indítás, a térkép hivatkozása, mobilgrafikon); dokumentáció frissítve. Este az ellenőrzés első köre kijavítva: kötelező jelszó, hónapszűrés, a térkép hivatkozása, átméretezése és sötét módja, mobilos trendgrafikon (35 teszt). Az oktató közölte az új határidőt: 2026. december 5. 00:00. |
| 2026-11-24 | A Gemini túlterheltsége (503) megállította a 4. szakaszt; az újrapróbálás kiterjesztve az átmeneti szerverhibákra (36 teszt). Szilvia ellenőrzésének második köre: cikkenkénti vektor-gyorsítótár, a térkép teljes ellenőrzőösszege, a témanevek típusellenőrzése, választható válasznyelv, a hivatkozás nélküli válasz jelzése, a havi minta jelzése a jelentésben (43 teszt). A tématérkép tengelyeinek magyarázata; a kérdés és az átadott források megjelenítése a tématérképen a felületen, a jelentésben és a notebookban (47 teszt). Este: a „Témák összehúzása” csúszka hatástalan volt a széthúzás miatt, javítva; a lassú gomboknál várakozásjelzés (48 teszt). A kérdés térképe a Kérdezz fülről a Tématérkép fülre került (jelölőnégyzettel), a források számozott címkét kaptak. Új ellenőrzési fájl (`eval/ellenorzes.md`) Szilvia tesztelési feladatával; kiderült, hogy a közzétett jelentések két különböző letöltésből készültek (4.4). Késő este: a „400 cikk”-hiba javítása – napi bontású letöltés, legfeljebb 3000 cikk/hó a hónap minden napjáról; a tématérkép 6000 pont fölött mintát rajzol (52 teszt). |
| 2026-11-25 | A kérdés jelölőnégyzete a felület indulásakor bejelölt volt a notebook kérdései miatt; most csak a Kérdezz fülön feltett kérdések kapcsolják be. Az új adattal a témák leírásai eltűntek a trendtáblázatból: a témanevek feldolgozása az eltérő válaszalakokat is elfogadja, hiányos eredménynél újra kérdez (54 teszt). A kiértékelés megjelenítése: a jó cikk helyezése kérdésenként, négyzetrács nyelvenként, a kézi pontozás sávdiagramja, közérthető bevezető a Kiértékelés fülön és a jelentésben (55 teszt). Délután: a térkép-gyorsítótár a `seed`-et is figyeli; a növekedési mutató pontos leírása (simítás) a jelentésben, a felületen és a notebookban (Szilvia megállapításai, 56 teszt). Este: a hivatkozások tartalmi ellenőrzése egy második modellhívással (59 teszt); a közzéteendő kérdés–válaszok kiválasztása, egyedi archív oldal minden közzétételhez (61 teszt); archív jelentések törlése a felületről (63 teszt). Szilvia közzétette az első, a végleges (közös, 25 625 cikkes) adatból készült jelentést. |
| 2026-11-26 | Új tesztkérdés-sor: 60 kérdés (30 magyar, 30 angol). A kiértékelés kihagyja azokat a kérdéseket, amelyek várt cikke nincs a letöltött adatban (pl. az időablakon kívül esik), a négyzetrács nyelvenként 10-es sorokba törik (64 teszt). Válaszlap a kézi pontozáshoz: a felület gombnyomásra sorban felteszi a kiválasztott tesztkérdéseket, és egyetlen Markdown-fájlba írja a válaszokat, forrásokat és ítéleteket; a kitöltött fájlból (`eval/qa_pontozas.md`) készül a pontozás ábrája (67 teszt). Előre rögzítettük a kézi pontozás szempontjait és a „jó” eredmény küszöbét. |
| 2026-11-28 | Szilvia mind a 60 választ pontozta (átlag 3,58; elfogadható). Az elemzés két okot mutatott: a keresés a szűk keresztmetszet (hit@5: 32/60, magyarul 10/30), és öt 2 pontos válasz a prompt mintaazonosítóját másolta. Javítva: a prompt mintája, szigorúbb összefoglaló-prompt, futásrekord (`futas.json`, az adat ellenőrzőösszege), a gradio.live kiesésekor a Colab saját linkje, a Közzététel listái, a kérdésválasztó telefonon, a pontozás betöltése a válaszlapból, a pontozás eloszlásábrája (73 teszt). A dokumentáció a végleges eredményekkel lezárva. Délután: újramérés egyenként kiválasztott kérdésekkel, minden válaszlap új fájl, a `qa_pontozas.csv` kérdésenként a legutolsó értékelést tartalmazza (76 teszt). Este: tartalék nyilvános link Cloudflare-alagúttal, mert a gradio.live órákig nem volt elérhető (77 teszt). Szilvia a javított prompttal újramérte és újrapontozta az öt érintett kérdést (mind a kapott cikkekre hivatkozik, pontjuk átlaga 2-ről 4,4-re nőtt); a végleges pontozás átlaga 3,78 (forráshiány nélkül 4,09), 1–2 pontos 2/60. Végleges közzététel 18:24-kor (kódverzió `94e69d0`, futásrekorddal; az összefoglaló már nem állít okot vagy minőséget), a korábbi archív jelentések törölve; a végleges képernyőképek feltöltve. A dokumentáció a végleges számokkal frissítve. |
