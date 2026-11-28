"""data/tables/*.yaml + data/enums/core.yaml -> docs/tablolar/*.md + docs/fis-turleri(.en).md

Sitede yalnızca şema, açıklama ve kod anlamı yayınlanır; örnek veritabanına ait
hiçbir değer (satır sayısı, doluluk, gözlenen kod) sayfalara girmez.

Kullanım: python tools/gen_pages.py
"""
from __future__ import annotations

import html
import re
import shutil
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
DOCS = ROOT / "docs"
OUT = DOCS / "tablolar"
LEVEL_TR = {"system": "Sistem", "firm": "Firma", "period": "Dönem"}
LEVEL_LONG = {"system": "Sistem tabloları (L_)", "firm": "Firma tabloları (LG_XXX_)", "period": "Dönem tabloları (LG_XXX_YY_)"}


def esc(s) -> str:
    return "" if s is None else html.escape(str(s), quote=False).replace("|", "&#124;").replace("\n", " ").strip()


# ---------------------------------------------------------------- kodlar
def load_codes() -> tuple[list, dict, list]:
    """core.yaml -> (modüller, {TABLO.ALAN: liste}, belge zinciri)."""
    raw = yaml.safe_load((DATA / "enums" / "core.yaml").read_text("utf-8"))
    by_key: dict[str, dict] = {}
    for m in raw["modules"]:
        for lst in m["lists"]:
            lst["codes"] = {int(c): {"tr": v[0], "en": v[1], "basis": v[2]} for c, v in lst["codes"].items()}
            lst["module"] = m
            for k in [lst["key"], *lst.get("same", [])]:
                by_key[k] = lst
    return raw["modules"], by_key, raw.get("chain", [])


def anchor(key: str) -> str:
    return key.lower().replace(".", "-")


# ---------------------------------------------------------------- tablo sayfası
def field_row(i: int, f: dict, has_codes: bool) -> str:
    name = f"`{f['name']}`"
    if has_codes:
        name = f"[{name}](#{f['name'].lower()})"
    if f.get("identity"):
        name += '<span class="pk">PK</span>'
    ty = f["type"] + ("?" if f["nullable"] else "")
    alan = f'{name}<span class="ty">{esc(ty)}</span>'
    desc = esc(f.get("desc_tr"))
    if f.get("desc_en") and f.get("desc_en") != f.get("desc_tr"):
        desc += f'<span class="en">{esc(f["desc_en"])}</span>'
    return f"| {i} | {alan} | {desc} |"


def code_section(field: str, lst: dict) -> list[str]:
    rows = [f"### {field}", ""]
    note = f' {esc(lst["note_tr"])}' if lst.get("note_tr") else ""
    rows += [f'*{esc(lst["tr"])}.{note} Tüm modüllerin kodları: [Fiş türleri](../fis-turleri.md#{anchor(lst["key"])}).*', ""]
    rows += ['<div class="codes" markdown>', "", "| Kod | Anlamı |", "|---:|---|"]
    rows += [f'| {c} | {esc(e["tr"])}<span class="en">{esc(e["en"])}</span> |' for c, e in lst["codes"].items()]
    return rows + ["", "</div>", ""]


def target_link(name: str, by_short: dict) -> str:
    """Topluluk biçimindeki hedef ad (L_KSCARD, LG_CLCARD) -> sitedeki tablo sayfası."""
    s = re.sub(r"^(LG|L)_(XXX_)?(YY_)?", "", name)
    for cand in (name, s, "L_" + s):
        if cand in by_short:
            t = by_short[cand]
            return f'[{t["short"]}]({t["table"]}.md)'
    return esc(name)


def table_page(t: dict, codes: dict, by_short: dict) -> str:
    L = ["---", "hide:", "  - navigation", "---", "", f"# {t['short']}", ""]
    if t.get("desc_tr") or t.get("desc_en"):
        lede = esc(t.get("desc_tr") or t.get("desc_en"))
        if t.get("desc_tr") and t.get("desc_en"):
            lede += f'<span class="en">{esc(t["desc_en"])}</span>'
        L += [f'<p class="lede">{lede}</p>', ""]
    L += ['<dl class="facts">',
          f'<div><dt>Tam ad</dt><dd>{t["table"]}</dd></div>',
          f'<div><dt>Kapsam</dt><dd>{LEVEL_TR[t["level"]]}</dd></div>',
          f'<div><dt>Alan</dt><dd>{len(t["fields"])}</dd></div>',
          "</dl>", ""]

    field_codes = {f["name"]: codes.get(f"{t['short']}.{f['name']}") for f in t["fields"]}
    L += ["## Alanlar", "", "*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*", "",
          "| # | Alan | Açıklama |", "|---:|---|---|"]
    L += [field_row(i, f, bool(field_codes[f["name"]])) for i, f in enumerate(t["fields"], 1)]
    L.append("")

    sections = [line for f in t["fields"] if field_codes[f["name"]] for line in code_section(f["name"], field_codes[f["name"]])]
    if sections:
        L += ["## Kod değerleri", ""] + sections

    refs = [(f["name"], r) for f in t["fields"] for r in f.get("references", [])]
    if refs:
        L += ["## İlişkiler", "", "| Alan | Hedef tablo | Hedef alan | Koşul |", "|---|---|---|---|"]
        L += [f"| `{n}` | {target_link(r['table'], by_short)} | `{esc(r.get('field') or 'LOGICALREF')}` | {esc(r.get('condition'))} |"
              for n, r in refs]
        L.append("")
    if t["indexes"]:
        L += ["## Indexler", "", "| Ad | Benzersiz | Anahtar sütunlar |", "|---|---|---|"]
        for i in t["indexes"]:
            keys = ", ".join(f"`{k}`" for k in i["keys"])
            if i.get("include"):
                keys += " · INCLUDE " + ", ".join(f"`{k}`" for k in i["include"])
            L.append(f"| {esc(i['name'])} | {'evet' if i['unique'] else ''} | {keys} |")
        L.append("")
    return "\n".join(L)


# ---------------------------------------------------------------- fiş türleri
T = {
    "tr": {"title": "Fiş türleri",
           "lede": "Logo Tiger 3'teki fiş, hareket ve kart türü kodlarının tamamı tek sayfada. Kod numarasını ya da adını yazın.",
           "search": "Kod ya da ad ara (ör. 38, satış, havale)", "none": "Eşleşen kod yok.",
           "chain": "Belge zinciri", "chain_lede": "Bir faturanın diğer modüllerdeki karşılığı (sütunlar sırasıyla INVOICE.TRCODE, STFICHE.TRCODE, CLFLINE.TRCODE ve EMFICHE.MODULENR). Cari hesap hareketi kodu her zaman 30 + fatura kodudur.",
           "chain_head": "| Fatura | Fatura türü | İrsaliye | Cari | Muhasebe modülü |",
           "code": "Kod", "meaning": "Anlamı", "fields": "Alanlar", "none_dash": "irsaliye yok"},
    "en": {"title": "Voucher types",
           "lede": "Every voucher, transaction and card type code in Logo Tiger 3 on one page. Type a code number or name.",
           "search": "Search code or name (e.g. 38, sales, transfer)", "none": "No matching code.",
           "chain": "Document chain", "chain_lede": "What an invoice becomes in the other modules (columns: INVOICE.TRCODE, STFICHE.TRCODE, CLFLINE.TRCODE and EMFICHE.MODULENR). The account transaction code is always 30 + the invoice code.",
           "chain_head": "| Invoice | Invoice type | Dispatch | Account | Ledger module |",
           "code": "Code", "meaning": "Meaning", "fields": "Fields", "none_dash": "no dispatch"},
}


def codes_page(lang: str, modules: list, chain: list, codes: dict, by_short: dict) -> str:
    t = T[lang]
    other = "en" if lang == "tr" else "tr"
    L = ["---", "hide:", "  - navigation", "---", "", f"# {t['title']}", "", f'<p class="lede">{t["lede"]}</p>', "",
         f'<div class="codefilter"><input type="search" placeholder="{t["search"]}" aria-label="{t["search"]}">'
         f'<span class="codefilter-none" hidden>{t["none"]}</span></div>', ""]

    inv = codes["INVOICE.TRCODE"]["codes"]
    emm = codes["EMFICHE.MODULENR"]["codes"]
    L += [f"## {t['chain']}", "", t["chain_lede"], "", '<div class="chain" markdown>', "", t["chain_head"], "|---:|---|---:|---:|---|"]
    for i, s, c, m in chain:
        L.append(f"| {i} | {esc(inv[i][lang])} | {s if s is not None else '—'} | {c} | {m} · {esc(emm[m][lang])} |")
    L += ["", "</div>", ""]

    for mod in modules:
        L += [f"## {esc(mod[lang])}", ""]
        for lst in mod["lists"]:
            keys = [lst["key"], *lst.get("same", [])]
            links = []
            for k in keys:
                tbl, fld = k.split(".")
                tt = by_short.get(tbl)
                links.append(f"[{tbl}.{fld}](tablolar/{tt['table']}.md#{fld.lower()})" if tt else f"{tbl}.{fld}")
            L += [f'### {esc(lst[lang])} {{ #{anchor(lst["key"])} }}', ""]
            line = f"{t['fields']}: " + ", ".join(links)
            if lst.get(f"note_{lang}"):
                line += f". {esc(lst[f'note_{lang}'])}"
            L += [line, "", '<div class="codes" markdown>', "", f"| {t['code']} | {t['meaning']} |", "|---:|---|"]
            for c, e in lst["codes"].items():
                L.append(f'| {c} | {esc(e[lang])}<span class="en">{esc(e[other])}</span> |')
            L += ["", "</div>", ""]
    return "\n".join(L)


# ---------------------------------------------------------------- main
def main() -> None:
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir(parents=True)
    modules, codes, chain = load_codes()
    tables = [yaml.safe_load(p.read_text("utf-8")) for p in sorted((DATA / "tables").glob("*.yaml"))]
    by_short = {t["short"]: t for t in tables}
    meta = yaml.safe_load((DATA / "evidence" / "meta.json").read_text("utf-8"))

    for k in codes:
        tbl = k.split(".")[0]
        assert tbl in by_short, f"core.yaml: {k} tablosu şemada yok"
        assert any(f["name"] == k.split(".")[1] for f in by_short[tbl]["fields"]), f"core.yaml: {k} alanı yok"

    for t in tables:
        (OUT / f"{t['table']}.md").write_text(table_page(t, codes, by_short), "utf-8")

    (DOCS / "fis-turleri.md").write_text(codes_page("tr", modules, chain, codes, by_short), "utf-8")
    (DOCS / "fis-turleri.en.md").write_text(codes_page("en", modules, chain, codes, by_short), "utf-8")

    n_fields = sum(len(t["fields"]) for t in tables)
    L = ["---", "hide:", "  - navigation", "---", "", "# Tablolar", "",
         f'<p class="lede">Logo Tiger 3 veritabanındaki {len(tables)} tablo ve {n_fields:,} alan; '
         f'şema sürümü {meta["schema_version"]}.</p>'.replace(",", "."), ""]
    for lvl in ("period", "firm", "system"):
        rows = sorted((t for t in tables if t["level"] == lvl), key=lambda t: t["short"])
        L += [f"## {LEVEL_LONG[lvl]}", "", "| Tablo | Açıklama | Alan |", "|---|---|---:|"]
        for t in rows:
            d = esc(t.get("desc_tr") or t.get("desc_en"))
            L.append(f'| [`{t["short"]}`]({t["table"]}.md) | {d} | {len(t["fields"])} |')
        L.append("")
    (OUT / "index.md").write_text("\n".join(L), "utf-8")
    n_lists = len({id(v) for v in codes.values()})
    print(f"{len(tables)} tablo sayfası, {n_lists} kod listesi")


if __name__ == "__main__":
    main()
