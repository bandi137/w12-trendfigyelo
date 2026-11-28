"""A webes felület, a HTML-jelentés és a közzététel tesztjei (hálózat és Colab nélkül)."""
import json
import re
import types

import numpy as np
import pytest

import trendfigyelo as tf
from test_core import FakeLLM, corpus  # noqa: F401  (pytest-fixture)


def test_md_lite_is_safe_and_links_arxiv():
    out = tf.md_lite("<script>alert(1)</script> **fontos** és *dőlt* [2512.19070]\n\n* első\n* második")
    assert "<script>" not in out and "&lt;script&gt;" in out
    assert "<strong>fontos</strong>" in out and "<em>dőlt</em>" in out
    assert 'href="https://arxiv.org/abs/2512.19070"' in out
    assert out.count("<li>") == 2 and "<ul>" in out


@pytest.fixture()
def app(corpus, tmp_path):  # noqa: F811
    df, emb, q = corpus
    df = df.copy()
    df.loc[0, "title"] = '<img src=x onerror="alert(1)">'
    llm = FakeLLM()
    rag = tf.RAG(df, emb, q, llm, "fake", top_k=3)
    (tmp_path / "eval").mkdir()
    (tmp_path / "eval" / "kerdesek.csv").write_text(
        "vart_cikkek,keszitette,kerdes\n" + df.id.iloc[5] + ",SuleSz,speech recognition, audio\n", encoding="utf-8")
    return tf.TrendApp(df, emb, types.SimpleNamespace(query=q), llm, rag, data_dir=str(tmp_path),
                       settings=dict(category="cs.CL", months=12, emb_model="e5", llm_model="fake",
                                     n_topics=4, n_show=4, top_k=3),
                       repo_dir=str(tmp_path), token_fn=lambda: None)


def test_app_ask_links_sources(app):
    md = app.ask("speech recognition audio", k=3)
    assert md.count("https://arxiv.org/abs/") >= 4          # a válaszban és a forráslistában
    assert "⚠" in md and "2601.99999" in md                 # kitalált hivatkozás jelzése
    assert "Hivatkozások tartalmi ellenőrzése" in md and "1 alátámasztott" in md
    assert "tartalmi ellenőrzése" not in app.ask("speech recognition audio", k=3, verify=False)
    assert app.ask("   ") == "Írj be egy kérdést."


def test_app_report_contains_everything_and_escapes(app):
    app.ask("speech recognition audio")
    app.run_eval()
    html = app.build_html(archive=["2026-11-12", "2026-11-13"])
    for part in ('id="trendek"', 'id="terkep"', 'href="#terkep"', "plotly_click", "lejátszás", 'id="osszefoglalo"', 'id="kerdesek"', 'id="kiertekeles"', 'id="archiv"',
                 'href="archiv/2026-11-13.html"', "Süle Szilvia", "cdn.plot.ly"):
        assert part in html, part
    assert "<img src=x" not in html                        # a cikkcím nem futtatható HTML-ként (a térképen sem)
    assert html.count("cdn.plot.ly") == 1                   # a Plotly egyszer töltődik be a két grafikonhoz
    assert '<details class="claims">' in html and "1 alátámasztott" in html
    assert "Hányadik helyen hozza a keresés" in html and 'class="rank"' in html and "az első 5 között" in html
    assert "kézi pontozása" not in html                     # pontozás nélkül nincs ilyen ábra
    (app.repo_dir and open(f"{app.repo_dir}/eval/qa_pontozas.csv", "w", encoding="utf-8").write(
        "question,answer,sources,cited,invalid,pont,megjegyzes\nMi az?,a,,[],[],4,HU01: Jó.\n"))
    with_scores = app.build_html()
    assert "A válaszok kézi pontozása" in with_scores and with_scores.count("cdn.plot.ly") == 1
    assert 'href="2026-11-12.html"' in app.build_html(archive=["2026-11-12"], archive_prefix="")
    assert app.preview().endswith("jelentes_elonezet.html")


def test_app_publish_requires_token(app):
    with pytest.raises(tf.PublishError, match="GITHUB_TOKEN"):
        app.publish()


def test_app_publish_sends_index_archive_and_nojekyll(app, monkeypatch):
    sent = {}
    monkeypatch.setattr("trendfigyelo.app.list_archive", lambda token, repo: ["2026-11-01"])
    monkeypatch.setattr("trendfigyelo.app.publish_files",
                        lambda files, token, repo, message: sent.update(files=files, token=token, message=message)
                        or {"sha": "abc1234def", "commit_url": "u", "pages_url": tf.pages_url(repo)})
    app.token_fn = lambda: "tok"
    res = app.publish()
    paths = sorted(sent["files"])
    assert paths[0] == "docs/.nojekyll" and paths[-2:] == ["docs/futas.json", "docs/index.html"]
    assert [p.rsplit(".", 1)[1] for p in paths[1:3]] == ["html", "json"] and paths[1].startswith("docs/archiv/20")
    assert 'href="archiv/2026-11-01.html"' in sent["files"]["docs/index.html"]
    assert res["pages_url"] == "https://bandi137.github.io/w12-trendfigyelo/"
    assert re.fullmatch(r"\d{4}-\d{2}-\d{2}_\d{4}", res["label"]) and f"docs/archiv/{res['label']}.html" in sent["files"]
    rec = json.loads(sent["files"]["docs/futas.json"])
    assert sent["files"][f"docs/archiv/{res['label']}.json"] == sent["files"]["docs/futas.json"]
    assert rec["kozzetetel"] == res["label"] and rec["n_papers"] == len(app.df) and "llm_model" in rec
    assert set(rec["beallitasok"]) == {"n_topics", "n_show", "top_k"} and isinstance(rec["kerdesek"], list)
    assert f"{res['label'][:10]} {res['label'][11:13]}:{res['label'][13:]}" in sent["files"]["docs/index.html"]


def test_archive_label_is_unique_and_readable():
    from datetime import datetime
    from trendfigyelo.app import archive_label
    when = datetime(2026, 11, 25, 17, 12)
    assert archive_label(when) == "2026-11-25_1712"
    assert archive_label(when, {"2026-11-25_1712"}) == "2026-11-25_1712-2"
    assert archive_label(when, {"2026-11-25_1712", "2026-11-25_1712-2"}) == "2026-11-25_1712-3"
    t = tf.report.archive_title
    assert (t("2026-11-25_1712"), t("2026-11-25_1712-2"), t("2026-11-24")) == \
        ("2026-11-25 17:12", "2026-11-25 17:12 (2.)", "2026-11-24")
    assert sorted(["2026-11-25_1712", "2026-11-24", "2026-11-25"]) == ["2026-11-24", "2026-11-25", "2026-11-25_1712"]


def test_publish_only_selected_answers(app):
    app.rag.log.clear()
    app.rag.ask("A notebook példakérdése az ágensekről", show=False)
    app.ask("speech recognition audio")
    app.ask("Mi Franciaország fővárosa?")
    choices, chosen = app.qa_choices()
    assert chosen == ["0", "1", "2"]                                          # alapból mind
    assert "(notebook" in choices[0][0] and "(felület" in choices[1][0] and "✅1" in choices[1][0]
    assert "❗ nem kapott forrásra hivatkozik" in choices[1][0]
    app.select_qa(["0", "1"])                                                 # a próbakérdés kimarad
    html = app.build_html()
    assert "Franciaország" not in html and "speech recognition audio" in html
    assert len(app.asked_questions()) == 2                                    # a térképen is csak a kijelöltek
    app.ask("Új kérdés a kijelölés után")
    assert app.qa_choices()[1] == ["0", "1", "3"]                              # az új alapból kijelölt, a régi nem
    app.select_qa([])
    assert 'id="kerdesek"' not in app.build_html()


class FakeGitHub:
    """A GitHub Git Data API-ját utánozza; az első ref-frissítésnél opcionálisan ütközést (422) jelez."""
    def __init__(self, conflict_once=False):
        self.headers, self.calls, self.conflict = {}, [], conflict_once

    def _r(self, code, data=None):
        return types.SimpleNamespace(status_code=code, json=lambda: data or {}, content=b"x", text=str(data))

    def get(self, url, params=None, timeout=None, headers=None):
        self.calls.append(("GET", url))
        if url.endswith("/git/ref/heads/main"):
            return self._r(200, {"object": {"sha": f"head{len(self.calls)}"}})
        if "/git/commits/" in url:
            return self._r(200, {"tree": {"sha": "tree0"}})
        if url.endswith("/contents/docs/archiv"):
            return self._r(200, [{"name": "2026-11-12.html"}, {"name": "README.md"}])
        return self._r(404)

    def post(self, url, json=None, timeout=None):
        self.calls.append(("POST", url, json))
        return self._r(201, {"sha": "tree1" if url.endswith("/trees") else "commit1"})

    def patch(self, url, json=None, timeout=None):
        self.calls.append(("PATCH", url, json))
        if self.conflict:
            self.conflict = False
            return self._r(422, {"message": "Update is not a fast forward"})
        return self._r(200, {})


def _page(prefix, labels):
    lis = "".join(f'<li><a href="{prefix}{a}.html">{tf.report.archive_title(a)}</a></li>' for a in labels)
    return (f'<nav><a href="#trendek">Trendek</a><a href="#archiv">Archívum</a></nav>ű'
            f'<section id="archiv"><h2>Korábbi jelentések</h2><ul class="archive">{lis}</ul></section>')


def test_remove_archive_links():
    page = _page("archiv/", ["2026-11-25_1712", "2026-11-24"])
    out = tf.remove_archive_links(page, ["2026-11-24"])
    assert "2026-11-24.html" not in out and 'archiv/2026-11-25_1712.html' in out and 'href="#archiv"' in out
    empty = tf.remove_archive_links(out, ["2026-11-25_1712"])
    assert 'id="archiv"' not in empty and 'href="#archiv"' not in empty and 'href="#trendek"' in empty


def test_delete_archives_one_commit_files_and_links():
    class GH(FakeGitHub):
        pages = {"docs/index.html": _page("archiv/", ["2026-11-25_1712", "2026-11-24", "2026-11-12"]),
                 "docs/archiv/2026-11-25_1712.html": _page("", ["2026-11-25_1712", "2026-11-24", "2026-11-12"]),
                 "docs/archiv/2026-11-12.html": _page("", ["2026-11-12"])}

        def get(self, url, params=None, timeout=None, headers=None):
            if url.endswith("/contents/docs/archiv"):
                self.calls.append(("GET", url))
                return self._r(200, [{"name": "2026-11-12.html"}, {"name": "2026-11-24.html"},
                                     {"name": "2026-11-24.json"}, {"name": "2026-11-25_1712.html"}])
            path = url.split("/contents/")[-1] if "/contents/" in url else None
            if path in self.pages:
                self.calls.append(("GET", url))
                assert headers and "raw" in headers["Accept"]
                return types.SimpleNamespace(status_code=200, content=self.pages[path].encode("utf-8"), text="")
            return super().get(url, params, timeout)
    gh = GH()
    res = tf.delete_archives(["2026-11-24", "2026-01-01"], "tok", "a/b", session=gh)   # a nem létezőt kihagyja
    assert res["deleted"] == ["2026-11-24"]
    assert res["updated"] == ["docs/archiv/2026-11-25_1712.html", "docs/index.html"]  # a 11-12-esben nem volt link
    tree = next(c[2]["tree"] for c in gh.calls if c[0] == "POST" and c[1].endswith("/trees"))
    deleted = [t["path"] for t in tree if "sha" in t and t["sha"] is None]
    assert deleted == ["docs/archiv/2026-11-24.html", "docs/archiv/2026-11-24.json"]   # a futásrekord is
    index = next(t["content"] for t in tree if t["path"] == "docs/index.html")
    assert "2026-11-24" not in index and "archiv/2026-11-12.html" in index and "ű" in index   # ékezet épen marad
    assert sum(1 for c in gh.calls if c[0] == "PATCH") == 1                                   # egy commit
    with pytest.raises(tf.PublishError, match="Nincs törölhető"):
        tf.delete_archives(["2099-01-01"], "tok", "a/b", session=GH())


def test_publish_files_single_commit_and_retry_on_conflict():
    gh = FakeGitHub(conflict_once=True)
    res = tf.publish_files({"docs/index.html": "<html>", "docs/.nojekyll": ""}, "tok", "bandi137/w12-trendfigyelo",
                           session=gh)
    assert gh.headers["Authorization"] == "Bearer tok"
    trees = [c for c in gh.calls if c[0] == "POST" and c[1].endswith("/trees")]
    assert len(trees) == 2                                       # ütközés után újrakezdte
    assert {e["path"] for e in trees[0][2]["tree"]} == {"docs/index.html", "docs/.nojekyll"}
    patches = [c for c in gh.calls if c[0] == "PATCH"]
    assert patches[-1][2] == {"sha": "commit1", "force": False}
    assert res["commit_url"].endswith("/commit/commit1")


def test_list_archive_and_errors():
    assert tf.list_archive("tok", "a/b", session=FakeGitHub()) == ["2026-11-12"]

    class Denied(FakeGitHub):
        def get(self, url, params=None, timeout=None):
            return self._r(403, {"message": "Resource not accessible"})
    with pytest.raises(tf.PublishError, match="írási joga"):
        tf.publish_files({"docs/index.html": "x"}, "tok", "a/b", session=Denied())


def test_ui_builds(app):
    pytest.importorskip("gradio")
    ui = app.build_ui()
    assert ui is not None


def test_figure_follows_n_show(app):
    app.compute_trends(4)
    lines = lambda fig: [t for t in fig.data if t.mode == "lines"]     # a nyers havi pontok külön nyomvonalak
    assert len(lines(app.figure())) == 4                 # n_show = 4
    assert len(lines(app.figure(3))) == 3
    app.s["n_show"] = 2
    assert len(lines(app.figure())) == 2
    assert app.build_html().count("Téma ") >= 2          # a jelentés is ugyanennyi témát használ


def test_spread_labels_no_overlap_and_names_short():
    from trendfigyelo.report import short_name, spread_labels
    out = spread_labels([10.0, 10.1, 10.2, 3.0], gap=1.0, top=11.0)
    assert out[3] == 3.0 and sorted(out)[-1] <= 11.0
    s = sorted(out)
    assert all(b - a >= 1.0 - 1e-9 for a, b in zip(s, s[1:]))
    assert short_name("Tudásdesztilláció (Knowledge distillation)", 34) == "Tudásdesztilláció"
    assert len(short_name("x" * 80)) <= 34


def test_figure_highlights_top_three_and_labels(app):
    app.compute_trends(4)
    fig = app.figure(4)
    assert len(fig.layout.annotations) >= 4 + 2          # 4 felirat + 2 sáv
    assert fig.layout.showlegend is False


def test_launch_requires_password_when_secret_set(app, monkeypatch):
    seen = {}
    class FakeUI:
        def launch(self, **kw): seen.update(kw); return "ok"
    monkeypatch.setattr(app, "build_ui", lambda: FakeUI())
    app.launch(share=False, password="titok")
    assert seen["auth"] == ("w12", "titok") and seen["share"] is False
    seen.clear()
    monkeypatch.setattr("trendfigyelo.app.colab_secret", lambda name: None)
    app.launch(share=False)                                     # helyi indítás jelszó nélkül is mehet
    assert "auth" not in seen
    seen.clear()
    with pytest.raises(RuntimeError, match="UI_PASSWORD"):      # nyilvános link jelszó nélkül: nem indul
        app.launch(share=True)
    assert not seen


def test_map_coords_cached_and_recomputed(corpus, tmp_path, capsys):  # noqa: F811
    df, emb, _ = corpus
    xy = tf.map_coords(emb, df.id, str(tmp_path), method="tsne")
    assert xy.shape == (len(df), 2) and abs(xy.mean()) < 1e-6
    assert (tmp_path / "terkep.npy").exists()
    again = tf.map_coords(emb, df.id, str(tmp_path), method="tsne")          # a Drive-ról töltődik
    assert np.array_equal(xy, again)
    np.save(tmp_path / "terkep.npy", np.zeros_like(xy))                      # ha a cikklista változik: újraszámol
    other = tf.map_coords(emb[:-1], df.id[:-1], str(tmp_path), method="tsne")
    assert other.shape == (len(df) - 1, 2) and other.any()
    labels = df.true.astype("category").cat.codes.to_numpy()                 # a témák nem számítanak: betöltés
    assert np.array_equal(tf.map_coords(emb[:-1], df.id[:-1], str(tmp_path), labels=labels[:-1], method="tsne"), other)
    capsys.readouterr()
    reseeded = tf.map_coords(emb[:-1], df.id[:-1], str(tmp_path), method="tsne", seed=7)
    assert "számítása" in capsys.readouterr().out                             # más seed: újraszámolja
    meta = tmp_path / "terkep.json"
    old = json.loads(meta.read_text(encoding="utf-8"))
    assert old["seed"] == 7
    old.pop("seed")                                                            # régi tárolás, seed nélkül:
    meta.write_text(json.dumps(old), encoding="utf-8")                         # az alapértékkel készültnek számít
    assert np.array_equal(tf.map_coords(emb[:-1], df.id[:-1], str(tmp_path), method="tsne"), reseeded)
    assert "betöltve" in capsys.readouterr().out                               # nem számolta újra


def test_display_sample_keeps_monthly_shares():
    from trendfigyelo.tmap import display_sample
    months = np.repeat(["2025-01", "2025-02", "2025-03"], [3000, 6000, 1000])
    idx = display_sample(months, 2000, seed=1)
    assert abs(len(idx) - 2000) <= 3 and np.all(np.diff(idx) > 0)              # rendezett, ismétlés nélkül
    counts = {m: int((months[idx] == m).sum()) for m in ["2025-01", "2025-02", "2025-03"]}
    assert counts == {"2025-01": 600, "2025-02": 1200, "2025-03": 200}        # a havi arány megmarad
    assert np.array_equal(idx, display_sample(months, 2000, seed=1))          # determinisztikus
    assert len(display_sample(months, None)) == len(months) == len(display_sample(months, 20000))


def test_topic_map_samples_points_but_keeps_sources(corpus):  # noqa: F811
    df, emb, q = corpus
    df = df.copy()
    df["topic"], _ = tf.find_topics(emb, (df.title + ". " + df.abstract).values, n_topics=4)
    _, growth = tf.topic_trends(df.month, df.topic)
    names = {int(t): {"nev": f"Téma {t}", "leiras": ""} for t in growth.index}
    xy = np.random.default_rng(0).normal(size=(len(df), 2))
    full = tf.topic_map(xy, df, names, growth, "cs.CL")
    small = tf.topic_map(xy, df, names, growth, "cs.CL", max_points=len(df) // 3)
    shown = sum(len(tr.x) for tr in small.data)
    assert shown < len(df) and f"{len(df)} cikk (a képen {shown} pont" in small.layout.title.text
    assert "a képen" not in full.layout.title.text
    assert [a.text for a in small.layout.annotations] == [a.text for a in full.layout.annotations]  # nevek: mind
    rag = tf.RAG(df, emb, q, llm=None, model="fake")
    qmap = tf.map_question(rag, {"question": "agents", "sources": ", ".join(df.id[-3:])})
    with_q = tf.topic_map(xy, df, names, growth, "cs.CL", max_points=5, questions=[qmap])
    forras = next(tr for tr in with_q.data if tr.name == "q-forras")
    assert len(forras.x) == 3                                                 # a források a mintától függetlenül


def test_pull_blurs_topics_gradually():
    from trendfigyelo.tmap import _pull
    rng = np.random.default_rng(0)
    xy, topics = rng.normal(size=(400, 2)), rng.integers(0, 4, 400)           # teljesen kevert felhő
    spread = lambda c: np.mean([c[topics == t].std(axis=0).mean() for t in range(4)])  # noqa: E731
    s0, s3, s6 = spread(_pull(xy, topics, 0)), spread(_pull(xy, topics, 0.3)), spread(_pull(xy, topics, 0.6))
    assert np.allclose(_pull(xy, topics, 0), xy) and s0 > s3 > s6            # fokozatos: 0 = változatlan
    assert np.isclose(s6 / s0, 0.4, atol=0.02)                                # a távolság 60 %-ával húz befelé


def test_topic_map_layers_colors_labels(corpus):  # noqa: F811
    df, emb, _ = corpus
    df = df.copy()
    df["topic"], _ = tf.find_topics(emb, (df.title + ". " + df.abstract).values, n_topics=4)
    share, growth = tf.topic_trends(df.month, df.topic)
    names = {int(t): {"nev": f"<b>Téma {t}</b> (Topic {t})", "leiras": ""} for t in growth.index}
    xy = np.random.default_rng(0).normal(size=(len(df), 2))
    fig = tf.topic_map(xy, df, names, growth, "cs.CL")
    months = sorted(df.month.unique())
    assert [tr.name for tr in fig.data] == months                              # hónaponként egy réteg
    assert sum(len(tr.x) for tr in fig.data) == len(df)
    steps = fig.layout.sliders[0].steps                                        # "mind" + minden hónap
    assert [st.label for st in steps] == ["mind"] + months and not fig.frames   # restyle, nem animáció (Plotly 2.x)
    assert all(st.method == "restyle" and len(st.args[0]["marker.opacity"]) == len(months) for st in steps)
    assert not fig.layout.updatemenus                                         # a lejátszás gomb csak a jelentésben
    assert tf.topic_map(xy, df, names, growth, "cs.CL", play_button=True).layout.updatemenus[0].buttons[0].method == "skip"
    assert len(fig.layout.annotations) == len(growth)                         # minden témának van neve
    assert sum(a.name == "kiemelt" for a in fig.layout.annotations) == 3
    assert all("<b>Téma" not in a.text for a in fig.layout.annotations)       # a név escape-elve
    top = int(growth.index[0])                                                # a leggyorsabban növő téma piros
    i = int(np.flatnonzero(df.topic.to_numpy() == top)[0])
    tr = next(t for t in fig.data if t.name == df.month.iloc[i])
    assert max(tr.marker.color) > 0 and tr.marker.cmin == -tr.marker.cmax


def test_spread_islands_separates_and_keeps_layout():
    from trendfigyelo.tmap import _landscape, _spread_islands
    rng = np.random.default_rng(1)
    centers = np.array([[0, 0], [0.3, 0.1], [3, 0], [3.2, 2.5], [-2, 2]], dtype=float)   # az első kettő egymásra lóg
    topics = np.repeat(np.arange(5), 60)
    xy = centers[topics] + rng.normal(scale=0.3, size=(300, 2))
    out = _spread_islands(xy, topics)
    c = np.array([np.median(out[topics == t], axis=0) for t in range(5)])
    r = np.array([np.percentile(np.linalg.norm(out[topics == t] - c[t], axis=1), 75) for t in range(5)])
    d = np.linalg.norm(c[:, None] - c[None], axis=2) + np.eye(5) * 99
    assert (d >= 0.8 * (r[:, None] + r[None]) * 0.999).all()                # legfeljebb kis átfedés (sep=0,8)
    for t in range(5):                                                       # a sziget alakja nem változik
        assert np.allclose(out[topics == t] - out[topics == t].mean(0), xy[topics == t] - xy[topics == t].mean(0))
    assert np.argmax(c[:, 0]) in (2, 3) and np.argmin(c[:, 0]) == 4         # a szigetek sorrendje megmarad
    rot = _landscape(np.c_[rng.normal(size=200) * 0.2, rng.normal(size=200) * 3])
    assert np.ptp(rot[:, 0]) > np.ptp(rot[:, 1])                            # fekvő tájolás


def test_map_click_regex_accepts_real_arxiv_ids(app):
    """A térkép kattintásos hivatkozása: a jelentésbe kerülő JavaScript-minta valódi azonosítót elfogad.
    (A korábbi hiba: a mintában duplán escape-elt \\d miatt minden azonosítót elutasított.)"""
    import re
    import shutil
    import subprocess
    html = app.build_html()
    m = re.search(r"&& (/\^.*?\$/)\.test\(p\.customdata\[4\]\)", html)
    assert m, "a kattintás-kezelő mintája nincs a jelentésben"
    js_regex = m.group(1)
    pattern = js_regex[1:-1]
    for good in ("2601.09725", "2512.1907"):
        assert re.search(pattern, good), (pattern, good)
    for bad in ("2601.097", "x2601.09725", "\\d{4}.12345"):
        assert not re.search(pattern, bad), (pattern, bad)
    if shutil.which("node"):                                 # ha van Node.js: a böngésző motorjával is
        out = subprocess.run(["node", "-e", f"console.log({js_regex}.test('2601.09725'), {js_regex}.test('260.09725'))"],
                             capture_output=True, text=True, timeout=30)
        assert out.stdout.split() == ["true", "false"], out.stdout + out.stderr


def test_trend_chart_switches_to_legend_on_narrow_screens(app):
    app.compute_trends()
    fig = app.figure()
    ends = [a for a in fig.layout.annotations if a.name == "veg"]
    assert len(ends) == app.s["n_show"] or len(ends) == len([t for t in fig.data if t.mode == "lines"])
    assert fig.layout.showlegend is False                                   # asztalon: nevek a vonalak végén
    assert all(t.showlegend for t in fig.data if t.mode == "lines")         # keskenyen: jelmagyarázat (a szkript kapcsolja)
    html = app.build_html()
    assert "width < 640" in html and "'veg'" in html and "showlegend: n" in html


def test_map_coords_notice_change_beyond_first_components(corpus, tmp_path):  # noqa: F811
    df, emb, _ = corpus
    xy = tf.map_coords(emb, df.id, str(tmp_path), method="tsne")
    changed = np.array(emb, dtype=np.float32).copy()
    changed[0, -1] += 0.5                                      # az utolsó komponens változik (régen nem számított)
    np.save(tmp_path / "terkep.npy", np.zeros_like(xy))
    assert tf.map_coords(changed, df.id, str(tmp_path), method="tsne").any()   # újraszámolta, nem a nullákat töltötte be


def test_app_ask_language_and_uncited_warning(app):
    class Echo:
        models = None
        def __init__(self): self.models = self; self.prompts = []
        def generate_content(self, model, contents, config=None):
            self.prompts.append(contents)
            return types.SimpleNamespace(text="Általános válasz hivatkozás nélkül.")
    llm = Echo()
    app.rag.llm = llm
    out = app.ask("Milyen ágensek vannak?", lang="en")
    assert "Answer language: English" in llm.prompts[-1]
    assert "egyetlen átadott forrásra sem hivatkozik" in out and app.rag.log[-1]["lang"] == "en"


def test_question_position_follows_most_similar_papers():
    xy = np.array([[0.0, 0.0], [10.0, 0.0], [10.0, 1.0], [-5.0, 3.0]])
    scores = np.array([0.1, 0.9, 0.89, 0.2])
    pos = tf.question_position(xy, scores, k=2)
    assert 9.9 < pos[0] <= 10 and 0 < pos[1] < 1                       # a két leghasonlóbb cikk közé esik
    assert np.allclose(tf.question_position(xy, scores, k=1), xy[1])


def test_topic_map_questions_layers_menu_and_slider(corpus):  # noqa: F811
    df, emb, q = corpus
    df = df.copy()
    df["topic"], _ = tf.find_topics(emb, (df.title + ". " + df.abstract).values, n_topics=4)
    share, growth = tf.topic_trends(df.month, df.topic)
    names = {int(t): {"nev": f"Téma {t}", "leiras": ""} for t in growth.index}
    xy = np.random.default_rng(0).normal(size=(len(df), 2))
    rag = tf.RAG(df, emb, q, llm=None, model="fake")
    qs = [tf.map_question(rag, {"question": "agents <b>tool</b> use", "sources": ", ".join(df.id[:3])}),
          tf.map_question(rag, "speech recognition")]
    assert len(qs[1]["sources"]) == rag.top_k and qs[0]["scores"].shape == (len(df),)
    fig = tf.topic_map(xy, df, names, growth, "cs.CL", questions=qs, play_button=True)
    months = sorted(df.month.unique())
    names_ = [t.name for t in fig.data]
    assert names_[:len(months)] == months and names_[len(months):] == ["q-vonal", "q-forras", "q-csillag"] * 2
    assert all(t.type == "scatter" for t in fig.data[len(months):])               # SVG-réteg: mindig a pontok fölött
    assert [t.visible for t in fig.data[len(months):]] == [True] * 3 + [False] * 3   # az első kérdés látszik
    star = fig.data[len(months) + 2]
    assert "<b>" not in star.customdata[0][0] and "★" in fig.layout.title.text      # escape-elt kérdés; jelmagyarázat
    assert len(fig.data[len(months) + 1].x) == 3                                    # három bekarikázott forrás
    cimkek = [a for a in fig.layout.annotations if a.name == "q-cimke"]
    assert [a.text for a in cimkek] == ["<b>1</b>", "<b>2</b>", "<b>3</b>"] + [f"<b>{n}</b>" for n in range(1, rag.top_k + 1)]
    assert [a.visible for a in cimkek] == [True] * 3 + [False] * rag.top_k         # csak a látható kérdés címkéi
    menus = {m.type: m for m in fig.layout.updatemenus}
    assert fig.layout.updatemenus[0].type == "buttons"                              # a lejátszás az első (a JS erre épít)
    assert len(menus["dropdown"].buttons) == 3                                      # 2 kérdés + „egyik sem”
    second = menus["dropdown"].buttons[1].args
    assert second[0]["visible"][-3:] == [True] * 3 and menus["dropdown"].buttons[1].method == "update"
    idx = [i for i, a in enumerate(fig.layout.annotations) if a.name == "q-cimke"]
    assert [second[1][f"annotations[{i}].visible"] for i in idx] == [False] * 3 + [True] * rag.top_k
    last = tf.topic_map(xy, df, names, growth, "cs.CL", questions=qs, active_question="last")
    assert [t.visible for t in last.data[len(months):]] == [False] * 3 + [True] * 3
    for st in fig.layout.sliders[0].steps:                                          # a csúszka csak a hónap-rétegeket állítja
        assert list(st.args[1]) == list(range(len(months)))
    one = tf.topic_map(xy, df, names, growth, "cs.CL", questions=qs[:1])
    assert not one.layout.updatemenus                                               # egy kérdésnél nincs menü


def test_app_question_map_and_report(app):
    class Cite:
        models = None
        def __init__(self): self.models = self
        def generate_content(self, model, contents, config=None):
            ids = re.findall(r"^\[(\d{4}\.\d{4,5})\]", contents, re.M)
            return types.SimpleNamespace(text=f"Válasz [{ids[0]}]." if ids else "{}")
    app.rag.llm = Cite()
    app.rag.log.clear()
    assert not app.has_questions() and app.asked_questions() == []
    app.rag.ask("A notebookban feltett kérdés", show=False)                  # a notebookból: a jelentésbe igen,
    assert not app.has_questions() and len(app.asked_questions()) == 1      # a felület jelölőnégyzetét nem kapcsolja
    app.rag.log.clear()
    app.ask("Milyen ágensek vannak?")
    assert app.has_questions() and len(app.asked_questions(ui_only=True)) == len(app.asked_questions()) == 1
    fig = app.map_figure(questions=app.asked_questions(), active_question="last")
    assert [t.name for t in fig.data].count("q-csillag") == 1
    html = app.build_html()
    assert "a csillag a kérdés helye" in html and "menüből választható" not in html


def test_pull_stays_effective_with_spreading():
    """A „Témák összehúzása” csúszka a széthúzás mellett is hat (korábban 0 és ~0,6 között hatástalan volt)."""
    from trendfigyelo.tmap import PULL, _landscape, _layout, _pull, _spread_islands
    rng = np.random.default_rng(3)
    topics = np.repeat(np.arange(6), 80)
    xy = rng.normal(size=(6, 2))[topics] * 0.6 + rng.normal(size=(480, 2))      # erősen átfedő témák

    def compactness(p):
        out = _layout(xy, topics, p, True)
        c = np.array([np.median(out[topics == t], axis=0) for t in range(6)])
        return np.mean([out[topics == t].std(axis=0).mean() for t in range(6)]) / c.std(axis=0).mean()
    vals = [compactness(p) for p in (0, 0.25, 0.5, 0.75)]
    assert vals[0] > vals[1] > vals[2] > vals[3]                               # fokozatosan tömörebb foltok
    old = _landscape(_spread_islands(_pull(xy, topics, PULL), topics))          # az alapérték a korábbi kép
    assert np.allclose(_layout(xy, topics, PULL, True), old, atol=1e-6)


def test_select_questions_codes_and_spread():
    from trendfigyelo.answersheet import select_questions
    qs = [{"q": f"Hogyan működik a(z) {i}. módszer?", "expected": ["2601.00001"]} for i in range(30)] + \
         [{"q": f"How does method {i} work?", "expected": ["2601.00002"]} for i in range(30)]
    picked = select_questions(qs, 6, 6)
    assert [q["code"] for q in picked] == ["HU03", "HU08", "HU13", "HU18", "HU23", "HU28",
                                           "EN03", "EN08", "EN13", "EN18", "EN23", "EN28"]   # egyenletesen
    assert len(select_questions(qs, 99, 0)) == 30 and select_questions(qs, 0, 0) == []
    assert [q["code"] for q in select_questions(qs, 6, 6, codes="en05, HU08;HU25")] == ["HU08", "HU25", "EN05"]
    with pytest.raises(ValueError, match="Ismeretlen kérdéskód: HU99"):
        select_questions(qs, codes="HU99")


def test_answer_sheet_roundtrip(app):
    import pathlib
    from trendfigyelo.answersheet import parse_sheet
    eval_dir = pathlib.Path(app.repo_dir) / "eval"
    ids = app.df.id.tolist()
    (eval_dir / "kerdesek.csv").write_text(
        "vart_cikkek,keszitette,kerdes\n"
        f"{ids[0]},SuleSz,Mi újság a beszédfelismerésben?\n"
        f"{ids[1]},SuleSz,How are agents evaluated?\n"
        f"2611.99999,SuleSz,Időablakon kívüli kérdés?\n", encoding="utf-8")
    n_log = len(app.rag.log)
    seen = []
    path, n, bad = app.answer_sheet(6, 6, verify=True, progress=lambda i, t, c: seen.append((i, t, c)))
    assert (n, bad) == (2, 0) and seen == [(1, 2, "HU01"), (2, 2, "EN01")]
    assert len(app.rag.log) == n_log                                     # a közzétételi listába nem kerül
    text = open(path, encoding="utf-8").read()
    assert "## HU01 · Mi újság a beszédfelismerésben?" in text and "## EN01 · How are agents evaluated?" in text
    assert f"[{ids[0]}](https://arxiv.org/abs/{ids[0]})" in text and "### Válasz" in text
    assert "Hivatkozások tartalmi ellenőrzése" in text and "**Pont (1–5):** " in text
    assert "Időablakon kívüli" not in text                               # az adatban nem lévő kimarad
    assert parse_sheet(text).empty                                       # kitöltetlen: nincs pont
    filled = text.replace("**Pont (1–5):** ", "**Pont (1–5):** 4", 1) \
                 .replace("**Megjegyzés:** ", "**Megjegyzés:** Jó, de\nhiányos.", 1)
    sc = parse_sheet(filled)
    assert sc.to_dict("records") == [{"question": "Mi újság a beszédfelismerésben?", "pont": 4,
                                      "megjegyzes": "HU01: Jó, de hiányos."}]
    (eval_dir / "qa_pontozas.md").write_text(filled, encoding="utf-8")
    scores = app.scores()
    assert scores["kód"].tolist() == ["HU01"] and scores["indoklás"].tolist() == ["Jó, de hiányos."]


def test_answer_sheet_continues_after_error(app, monkeypatch):
    import pathlib
    from trendfigyelo.answersheet import run_sheet, select_questions
    ids = app.df.id.tolist()
    qs = [{"q": "Első kérdés?", "expected": [ids[0]]}, {"q": "Második kérdés?", "expected": [ids[1]]}]
    calls = {"n": 0}
    orig = app.rag.ask

    def flaky(*a, **kw):
        calls["n"] += 1
        if calls["n"] == 1:
            raise RuntimeError("429 kvóta")
        return orig(*a, **kw)
    monkeypatch.setattr(app.rag, "ask", flaky)
    rows = run_sheet(app.rag, select_questions(qs, 5, 5))
    assert "429 kvóta" in rows[0]["error"] and rows[1]["answer"] and not rows[1]["error"]


def _sheet(rows):
    out = "# Válaszlap\n\n**Pont** szabályok… | Pont | Mikor |\n|---|---|\n"
    for code, q, p, note in rows:
        out += (f"\n---\n\n## {code} · {q}\n\n### Válasz\n\nVálasz [[2601.00001](https://arxiv.org/abs/2601.00001)].\n\n"
                "### A modellnek átadott források\n\n1. [2601.00001](https://arxiv.org/abs/2601.00001) – Cím (2026-01)\n\n"
                f"### Értékelés\n\n**Pont (1–5):** {p}\n\n**Megjegyzés:** {note}\n")
    return out


def test_scores_from_repo_merges_latest_and_survives_bad_csv(tmp_path):
    from trendfigyelo.app import scores_from_repo
    ev = tmp_path / "eval"
    ev.mkdir()
    (ev / "qa_pontozas.csv").write_text('question,pont,megjegyzes\n"Mi az?",4,HU01: egy, kettő, három\n'
                                       '"Rossz sor",3,"x",y,z,w\n', encoding="utf-8")
    assert scores_from_repo(str(tmp_path)) is None                  # a hibás CSV nem dob kivételt
    (ev / "valaszlap_2026-11-28_1246.md").write_text(_sheet([("HU01", "Mi az?", 4, "Jó."),
                                                              ("EN01", "What is it?", 2, "Rossz hivatkozás.")]), "utf-8")
    (ev / "valaszlap_2026-11-20_0900.md").write_text("# régi, kitöltetlen\n", encoding="utf-8")
    sc = scores_from_repo(str(tmp_path))
    assert sc["kód"].tolist() == ["HU01", "EN01"] and sc.pont.tolist() == [4, 2]
    (ev / "valaszlap_2026-11-29_1000.md").write_text(_sheet([("EN01", "What is it?", 5, "Javítva."),
                                                              ("HU01", "Mi az?", "", "")]), "utf-8")   # HU01 nincs pontozva
    sc = scores_from_repo(str(tmp_path))
    assert sc.pont.tolist() == [4, 5] and sc["indoklás"].tolist() == ["Jó.", "Javítva."]   # a legutolsó értékelés


def test_merge_sheets_latest_per_question_and_csv_roundtrip(tmp_path):
    from trendfigyelo.answersheet import merge_sheets
    old = _sheet([("HU08", "Miért?", 2, "Minta-azonosító."), ("HU09", "Hogyan?", 3, "Forráshiány."),
                  ("EN05", "Why?", 2, "Minta.")])
    new = _sheet([("HU08", "Miért?", 4, "Jó hivatkozás."), ("EN05", "Why?", 5, "Pontos.")])
    m = merge_sheets({"valaszlap_2026-11-30_0910.md": new, "valaszlap_2026-11-28_1246.md": old})
    assert m.kod.tolist() == ["HU08", "HU09", "EN05"] and m.pont.tolist() == [4, 3, 5]
    assert m.valaszlap.tolist() == ["valaszlap_2026-11-30_0910.md", "valaszlap_2026-11-28_1246.md",
                                    "valaszlap_2026-11-30_0910.md"]
    assert m.megjegyzes[0] == "HU08: Jó hivatkozás." and m.answer[0] == "Válasz [2601.00001]." and m.sources[0] == "2601.00001"
    path = tmp_path / "qa_pontozas.csv"
    m.to_csv(path, index=False)
    sc = tf.load_scores(str(path))
    assert sc["kód"].tolist() == ["HU08", "HU09", "EN05"] and sc.pont.tolist() == [4, 3, 5]


def test_answer_sheet_never_overwrites(app):
    import pathlib
    from trendfigyelo.app import archive_label
    ids = app.df.id.tolist()
    (pathlib.Path(app.repo_dir) / "eval" / "kerdesek.csv").write_text(
        f"vart_cikkek,keszitette,kerdes\n{ids[0]},SuleSz,Mi újság a beszédfelismerésben?\n", encoding="utf-8")
    first, _, _ = app.answer_sheet(1, 0, verify=False)
    second, _, _ = app.answer_sheet(1, 0, verify=False)
    assert first != second and pathlib.Path(first).exists() and pathlib.Path(second).exists()
    assert tf.answersheet.sheet_label(second).startswith(tf.answersheet.sheet_label(first)[:15])
    choices, low = app.sheet_choices()
    assert choices[0][1] == "HU01" and "HU01 · Mi újság" in choices[0][0] and low == []


def test_update_scores_on_github_merges_uploaded_sheets(app, monkeypatch):
    sheets = {"valaszlap_2026-11-28_1246.md": _sheet([("HU01", "Mi az?", 2, "Minta.")]),
              "valaszlap_2026-11-30_0910.md": _sheet([("HU01", "Mi az?", 5, "Javítva.")])}
    monkeypatch.setattr("trendfigyelo.app.list_dir", lambda token, repo, path: list(sheets) + ["kerdesek.csv"])
    monkeypatch.setattr("trendfigyelo.app.fetch_file", lambda token, repo, path: sheets[path.split("/")[-1]])
    sent = {}
    monkeypatch.setattr("trendfigyelo.app.publish_files", lambda files, token, repo, message: sent.update(
        files=files, message=message) or {"sha": "abc1234", "commit_url": "u", "pages_url": "p"})
    app.token_fn = lambda: "tok"
    r = app.update_scores_on_github()
    assert r["rows"] == 1 and r["sheets"] == 2 and list(sent["files"]) == ["eval/qa_pontozas.csv"]
    assert "HU01: Javítva." in sent["files"]["eval/qa_pontozas.csv"] and "2 válaszlapból" in sent["message"]

def test_rag_prompt_has_no_real_looking_example_id():
    import re as _re
    first = tf.prompts.RAG_PROMPT.split("CIKKEK:")[0]
    assert not _re.search(r"\d{4}\.\d{4,5}", first)                 # a modell ne másolhasson valódinak látszó mintát


def test_map_menu_opens_upwards_when_narrow():
    assert "'up' : 'down'" in tf.tmap.MAP_SCRIPT


def test_share_fallback_message(capsys):
    from trendfigyelo.app import share_fallback
    url = share_fallback(7860, proxy=lambda port: f"https://proxy.example/{port}/",
                         tunnel=lambda port: "https://abc-def.trycloudflare.com")
    out = capsys.readouterr().out
    assert url == "https://abc-def.trycloudflare.com" and "gradio.live link most nem jött létre" in out
    assert "Nyilvános link (Cloudflare-alagút" in out and "https://proxy.example/7860/" in out
    assert share_fallback(7860, proxy=lambda port: None, tunnel=lambda port: None) is None
    assert "futtasd újra a cellát" in capsys.readouterr().out


def test_tunnel_reads_url_from_cloudflared_output():
    import io
    from trendfigyelo import tunnel
    assert tunnel.find_url(["INF Starting tunnel", "INF |  https://cat-dog-1.trycloudflare.com  |"]) == \
        "https://cat-dog-1.trycloudflare.com"
    assert tunnel.find_url(["semmi"]) is None
    assert tunnel.find_url(['failed to request quick Tunnel: Post "https://api.trycloudflare.com/tunnel"']) is None

    class Failed:
        def __init__(self, *a, **kw):
            self.stdout = io.StringIO('INF Requesting new quick Tunnel\nfailed to request quick Tunnel: Post '
                                      '"https://api.trycloudflare.com/tunnel": no such host\n')

        def terminate(self):
            pass
    assert tunnel.start_tunnel(7861, timeout=5, popen=Failed, binary=lambda: "x") is None

    class Proc:
        def __init__(self, *a, **kw):
            self.args = a[0]
            self.stdout = io.StringIO("INF Requesting new quick Tunnel\n"
                                      "INF |  https://alma-korte-3.trycloudflare.com  |\nINF Registered\n")
            self.terminated = False

        def terminate(self):
            self.terminated = True
    url = tunnel.start_tunnel(7861, timeout=5, popen=Proc, binary=lambda: "/x/cloudflared")
    assert url == "https://alma-korte-3.trycloudflare.com"
    proc = tunnel._PROCS[-1]
    assert proc.args[:4] == ["/x/cloudflared", "tunnel", "--url", "http://127.0.0.1:7861"]
    tunnel.stop_tunnels()
    assert proc.terminated and tunnel._PROCS == []

    def broken(*a, **kw):
        raise OSError("nincs hálózat")
    assert tunnel.start_tunnel(7861, popen=broken, binary=lambda: "x") is None

def test_data_checksum(tmp_path):
    from trendfigyelo.app import data_checksum
    assert data_checksum(str(tmp_path)) == ""
    (tmp_path / "papers.csv").write_text("id\n1\n", encoding="utf-8")
    one = data_checksum(str(tmp_path))
    assert one.startswith("papers.csv: ") and len(one.split(": ")[1]) == 12
    (tmp_path / "papers.csv").write_text("id\n2\n", encoding="utf-8")
    assert data_checksum(str(tmp_path)) != one


def test_summary_prompt_forbids_causal_claims():
    p = tf.prompts.SUMMARY_PROMPT
    assert "Ne állíts okot" in p and "{topics}" in p and "{cat}" in p
    p.format(cat="cs.CL", topics="- x")                                      # formázható (nincs hibás kapcsos zárójel)
