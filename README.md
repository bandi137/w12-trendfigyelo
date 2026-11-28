# w12-trendfigyelo

<a href="https://colab.research.google.com/github/bandi137/w12-trendfigyelo/blob/main/W12_trendfigyelo_rag.ipynb"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open In Colab"/></a>

**W12 – Kutatási trendfigyelő RAG-gal.** Az arXiv egy kategóriájának (alapból `cs.CL`) elmúlt 12 havi
absztraktjaiból kérdésekre válaszol forrásmegjelöléssel, és kimutatja a felfutó kutatási témákat.

**Legfrissebb jelentés:** https://bandi137.github.io/w12-trendfigyelo/

**Dokumentáció a beadáshoz:** [W12_DOCUMENTATION.md](W12_DOCUMENTATION.md)

## Készítők

Sümegi András ([bandi137](https://github.com/bandi137)), Süle Szilvia ([SuleSz](https://github.com/SuleSz))

## Felépítés

| Fájl | Tartalom |
| --- | --- |
| `W12_trendfigyelo_rag.ipynb` | Colab notebook: beállítások, hívások, eredmények |
| `trendfigyelo/data.py` | arXiv-letöltés hónaponként, a hónap minden napjáról (havonta legfeljebb `PER_MONTH` cikk), a hónapok külön tárolva a Drive-on (`FRISSITES`: auto / mindig / soha) |
| `trendfigyelo/embed.py` | Vektorizálás (`intfloat/multilingual-e5-base`), cikkenkénti gyorsítótárral |
| `trendfigyelo/rag.py` | Visszakeresés, válaszgenerálás, hivatkozás-ellenőrzés |
| `trendfigyelo/verify.py` | A hivatkozások tartalmi ellenőrzése egy második modellhívással |
| `trendfigyelo/trends.py` | Témák (KMeans + c-TF-IDF kulcsszavak), havi trendek, LLM-es témanevek, táblázat, grafikon |
| `trendfigyelo/prompts.py` | Az összes prompt |
| `trendfigyelo/evaluate.py` | Kiértékelés (hit@1/5/10, a jó cikk helyezése), tesztkérdések beolvasása |
| `trendfigyelo/evalviz.py` | A kiértékelés ábrái: helyezések négyzetrácsa, a kézi pontozás ábrája |
| `trendfigyelo/answersheet.py` | Válaszlap a kézi pontozáshoz (Markdown), és a kitöltött válaszlap beolvasása |
| `trendfigyelo/app.py` | Gradio webes felület: Kérdezz, Tématérkép, Trendek, Kiértékelés, Közzététel |
| `trendfigyelo/tmap.py` | Tématérkép: a cikkek 2D-s térképe (UMAP; a témák állítható erővel összehúzva), a témák növekedése szerint színezve, hónapcsúszkával |
| `trendfigyelo/report.py` | Önálló HTML-jelentés (interaktív Plotly-grafikonok) |
| `trendfigyelo/publish.py` | Közzététel a GitHub Pages-re egyetlen commitban (GitHub API, token) |
| `docs/` | A GitHub Pages weboldal; közzétételi útmutató: `docs/KOZZETETEL.md` |
| `eval/` | Tesztkérdések (`kerdesek.csv`), eredmények (`eval.csv`), a pontozott válaszlap, az ellenőrzés menete (`ellenorzes.md`); útmutató: `eval/README.md` |
| `screenshots/` | Képernyőképek és a végleges kiértékelés ábrái |
| `tests/` | Offline tesztek kitalált adaton és szimulált LLM-mel |

## Használat Colabban

1. Nyisd meg a notebookot a fenti gombbal, és állítsd be: *Runtime → Change runtime type → T4 GPU*.
2. A 🔑 *Secrets* fülön vedd fel a `GEMINI_API_KEY` titkot.
3. *Runtime → Run all*. Az adatok és a vektorok a Google Drive `W12_trendfigyelo/` mappájába mentődnek.
   Minden lezárt hónap egyszer töltődik le (`honapok/ÉÉÉÉ-HH.csv`); új hónapnál csak az. A vektorok cikkenként
   tárolódnak: csak az új vagy módosult cikkek vektorizálódnak (más modellnél mind). Ha többen dolgoztok, elég
   egyszer letölteni, és a Drive-mappát megosztani.

**Webes felület:** a notebook 7. szakasza elindítja (nyilvános `….gradio.live` link a Colab-munkamenet végéig;
ha a Gradio megosztó szervere éppen nem érhető el, a cella tartalék nyilvános linket nyit egy Cloudflare-alagúttal).
A felület jelszava a *Secrets* fül `UI_PASSWORD` titka (felhasználónév: `w12`).
A *Közzététel* gombhoz kell egy `GITHUB_TOKEN` a *Secrets* fülön – útmutató: [`docs/KOZZETETEL.md`](docs/KOZZETETEL.md).

**Kódfrissítés után** futtasd újra a notebook első celláját, majd az alatta lévőket (*Runtime → Run after*):
az első cella lehúzza és újratölti a legfrissebb kódot. A notebook szerkezetének változásakor nyisd meg újra a GitHubról.

## Tesztek

```bash
pip install -r requirements.txt pytest
python -m pytest -q
```
