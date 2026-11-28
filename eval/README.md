# Tesztkérdések (`kerdesek.csv`)

A notebook 6. szakasza ebből a fájlból méri, hogy a keresés megtalálja-e a jó cikkeket (hit@1, hit@5, hit@10).
A fájl a GitHub webes felületén szerkeszthető (ceruza ikon), a notebook első cellája minden futáskor lehúzza.

## Formátum

```csv
vart_cikkek,keszitette,kerdes
2512.19070; 2602.22144,SuleSz,Milyen tanítás nélküli módszerek csökkentik a képi nyelvi modellek hallucinációit?
2610.36980,bandi137,How are LLM agents evaluated on long-horizon tasks?
```

| Oszlop | Tartalom |
| --- | --- |
| `vart_cikkek` | Egy vagy több arXiv-azonosító, amelynek a találatok között kell lennie. Elválasztó: `;` vagy szóköz. Verziószám (`v2`) és `arXiv:` előtag nem gond. |
| `keszitette` | Ki írta a kérdést (GitHub-név), a munkamegosztás dokumentálásához. |
| `kerdes` | A kérdés, magyarul vagy angolul. Mindig az utolsó oszlop, így vessző is lehet benne idézőjel nélkül. |

## Hogyan válassz várt cikkeket

1. A notebook 6. szakaszának segédcellájában keress rá a témára kulcsszóval **és** a `rag.retrieve()`-vel is.
2. Olvasd el a címeket és az absztraktokat, és csak azt írd be, ami **tényleg válaszol a kérdésre**.
3. Ne csak a `rag.retrieve()` első találatait másold be, különben a mérés önmagát igazolja.

A végleges mérés 60 kérdéssel készült (30 magyar, 30 angol). A betöltő figyelmeztet, ha egy azonosító nincs az
adatok között (elírás, vagy kívül esik a letöltött hónapokon); ha egy kérdés egyik várt cikke sincs az adatban,
a kérdést kihagyja, mert a keresés nem is találhatná meg.

## A többi fájl

| Fájl | Tartalom |
| --- | --- |
| `eval.csv` | A keresés eredménye kérdésenként: kód (HU01…, EN01…), hit@1/5/10, a jó cikk helyezése, nyelv, várt cikk. A Kiértékelés fül ide is menti (a Drive-ra). |
| `valaszlap_ÉÉÉÉ-HH-NN_ÓÓPP.md` | Válaszlap a kézi pontozáshoz: a felület Kiértékelés fülén készül („Válaszlap a kézi pontozáshoz”), a kérdések egyenként is kijelölhetők. Kérdésenként a válasz, az átadott források, a hivatkozás-ellenőrzés ítéletei és a kitöltendő „Pont (1–5)” / „Megjegyzés” sor; a pontozás szempontjai a fájl elején. Minden készítés új fájl; a kitöltöttet saját nevén kell ide feltölteni. A korábbi értékeléseket a válaszlapok őrzik. |
| `qa_pontozas.csv` | Kérdésenként a **legutolsó** értékelés az összes kitöltött válaszlapból (kód, kérdés, pont, megjegyzés, melyik válaszlapból, válasz, források). A Kiértékelés fül „qa_pontozas.csv frissítése a GitHubon” gombja állítja elő, vagy: `python -m trendfigyelo.answersheet eval`. A felület ábrája ugyanezzel a szabállyal közvetlenül a válaszlapokból készül. |
| `ellenorzes.md` | Szilvia ellenőrzési fájlja: tesztelési feladatok, eredmények, nyitott tételek, új megállapítások. |
