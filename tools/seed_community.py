"""ugurozpinar/Logo (Apache-2.0) "Tablo Açıklamaları Yeni" klasörünü ayrıştırır.

Çıktılar:
  data/community/ugurozpinar.json   -> tablo/alan/ilişki/index (kaynak: community)
  reports/community_anomalies.md    -> otomatik tespit edilen şüpheli kayıtlar

Kullanım:
  python tools/seed_community.py <klonlanmış-repo-yolu>
"""
from __future__ import annotations

import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LEVELS = {"0": "system", "1": "firm", "2": "period"}
LINK_RE = re.compile(r"\[([^\]]+)\]\(([^)\s]+)")
ENUM_SPLIT_RE = re.compile(r"\s*;\s*")
ENUM_ITEM_RE = re.compile(r"^(-?\d+)\s*(?:[:=]|-(?!\d))?\s*([^\d\s].*)$")
MOJIBAKE_RE = re.compile(r"Ã|Ä±|Å|Ä°|â€")
FOOTNOTE_RE = re.compile(r"(?<=[A-Za-zÇĞİÖŞÜçğıöşü\)])\d{1,2}$")


def cell_text(s: str) -> str:
    m = LINK_RE.search(s)
    return (m.group(1) if m else s).strip()


def parse_md_tables(text: str) -> dict[str, list[dict]]:
    """'## Başlık' altındaki pipe tablolarını {başlık: [satır dict]} olarak döndürür."""
    sections: dict[str, list[dict]] = {}
    current, header = None, None
    for raw in text.splitlines():
        line = raw.strip()
        if line.startswith("## "):
            current, header = line[3:].strip(), None
            sections[current] = []
            continue
        if current is None or "|" not in line:
            continue
        cells = [c.strip() for c in line.split("|")]
        if header is None:
            header = [c.replace("**", "").strip() for c in cells]
            continue
        if all(set(c) <= {"-", ":", ""} for c in cells):
            continue
        cells += [""] * (len(header) - len(cells))
        sections[current].append(dict(zip(header, cells)))
    return sections


def split_enum(desc: str) -> tuple[str, list[dict]]:
    """'Grup Kodu ;1 Satınalma;2 Satış' -> ('Grup Kodu', [{code:1,label:'Satınalma'},..])"""
    parts = ENUM_SPLIT_RE.split(desc)
    base, values = parts[0].strip(), []
    items: list[str] = []
    for p in parts[1:]:
        p = p.strip()
        if p.startswith("(") and "," in p:          # "(0- Aktif, 1- Pasif)1"
            p = re.sub(r"\)\d{0,2}$", "", p[1:])
            items += [x.strip() for x in p.split(",")]
        else:
            items.append(p)
    for p in items:
        m = ENUM_ITEM_RE.match(p)
        if m:
            label = FOOTNOTE_RE.sub("", m.group(2).strip()).strip()
            values.append({"code": int(m.group(1)), "label": label})
    return base, values


def find_section(sections: dict, *keys: str) -> list[dict]:
    for name, rows in sections.items():
        if any(k.lower() in name.lower() for k in keys):
            return rows
    return []


def main(src: Path) -> None:
    base = src / "Tablo Açıklamaları Yeni"
    idx_rows = next(iter(parse_md_tables("## idx\n" + (base / "README.md").read_text("utf-8")).values()))
    index = {}
    for r in idx_rows:
        name = cell_text(r.get("Resource Name", ""))
        if not name:
            continue
        index[name] = {
            "level": LEVELS.get(r.get("Level", ""), r.get("Level")),
            "resource_id": r.get("Resource ID"),
            "table_id": r.get("Table ID"),
            "logical_name": r.get("Table Description"),
            "desc_en": r.get("Resource Description") or None,
            "declared": {k: r.get(f"{k.title()} Count") for k in ("field", "index", "relation")},
        }

    tables, anomalies = {}, defaultdict(list)

    def flag(table, field, kind, detail):
        anomalies[kind].append({"table": table, "field": field, "detail": detail})

    for d in sorted(p for p in base.iterdir() if p.is_dir()):
        md = d / "README.md"
        if not md.exists():
            continue
        text = md.read_text("utf-8")
        secs = parse_md_tables(text)
        t = d.name
        fields = []
        for r in find_section(secs, "Alanlar"):
            name = r.get("Field Name", "").strip()
            if not name:
                continue
            tr_base, tr_enum = split_enum(r.get("Türkçe Açıklama", ""))
            en_base, en_enum = split_enum(r.get("Expression", ""))
            fields.append({
                "name": name,
                "logo_type": r.get("Field Type"),
                "size": r.get("Field Size"),
                "desc_tr": tr_base,
                "desc_en": en_base,
                "enum_tr": tr_enum,
                "enum_en": en_enum,
                "raw_tr": r.get("Türkçe Açıklama"),
            })
        relations = [{
            "field": r.get("Source Field"),
            "to_table": cell_text(r.get("Destination Table", "")),
            "to_field": r.get("Destination Field") or None,
            "type": r.get("Relation Type"),
            "condition": r.get("Extra Condition") or None,
        } for r in find_section(secs, "İlişki", "Relation") if r.get("Source Field")]
        idx: dict[str, dict] = {}
        for r in find_section(secs, "Index"):
            n = r.get("Index Name")
            if not n:
                continue
            e = idx.setdefault(n, {"name": n, "attributes": r.get("Attributes"), "segments": []})
            e["segments"].append({"field": r.get("Segment Field"), "desc": r.get("Sense") == "Descending"})
        tables[t] = {**index.get(t, {}), "fields": fields, "relations": relations, "indexes": list(idx.values())}

        # ---------------- anomali kuralları
        decl = index.get(t, {}).get("declared", {})
        if decl.get("field") and decl["field"].isdigit() and int(decl["field"]) != len(fields):
            flag(t, None, "Alan sayısı uyuşmuyor (index sayfası vs tablo sayfası)", f"{decl['field']} ≠ {len(fields)}")
        benign = {"kullanımda değil", "not in use"}
        groups: dict[str, list[dict]] = defaultdict(list)
        for f in fields:
            k = f["desc_tr"].lower().strip()
            if len(k) > 3 and k not in benign:
                groups[k].append(f)
        for k, fs in groups.items():
            if len(fs) < 2:
                continue
            names = ", ".join(x["name"] for x in fs)
            types = {x["logo_type"] for x in fs}
            if len(types) > 1:
                flag(t, names, "Tekrar eden açıklama + farklı veri tipi (kesin hata)", f"{fs[0]['desc_tr']} — tipler: {', '.join(sorted(types))}")
            else:
                flag(t, names, "Tekrar eden açıklama, aynı tip (şüpheli)", fs[0]["desc_tr"])
        for f in fields:
            n, tr, en = f["name"], f["desc_tr"], f["desc_en"]
            if n == "LOGICALREF" and "ref" not in (tr + en).lower():
                flag(t, n, "LOGICALREF yanlış açıklanmış", f"{tr} / {en}")
            elif n.endswith("REF") and not re.search(r"ref|referans|log\.|bağlantı|link|id", (tr + " " + en), re.I):
                flag(t, n, "REF alanı referans olarak açıklanmamış", f"{tr} / {en}")
            name_digits = re.search(r"\d+$", n)
            for lang, s in (("TR", f["raw_tr"] or ""), ("EN", en)):
                m = FOOTNOTE_RE.search(s.strip())
                if m and not (name_digits and name_digits.group() == m.group()):
                    flag(t, n, "Dipnot artığı rakam", f"{lang}: …{s.strip()[-30:]}")
                if MOJIBAKE_RE.search(s):
                    flag(t, n, "Karakter kodlama bozukluğu", f"{lang}: {s}")
            if not tr.strip() or tr.strip().lower() in {"belirsiz", "unidentified"}:
                flag(t, n, "Boş / belirsiz açıklama", tr or "(boş)")
            elif tr == en and re.search(r"[a-z]{4}", tr) and not re.search(r"[çğıöşüÇĞİÖŞÜ]", tr):
                flag(t, n, "Türkçe sütunda çevrilmemiş İngilizce", tr)
            if f["enum_tr"] and f["enum_en"] and len(f["enum_tr"]) != len(f["enum_en"]):
                flag(t, n, "TR/EN kod listesi uzunlukları farklı", f"{len(f['enum_tr'])} ≠ {len(f['enum_en'])}")
            if ("tutar" in tr.lower()) != ("amount" in en.lower() or "total" in en.lower()) and ("quantity" in en.lower()):
                flag(t, n, "TR/EN anlam uyuşmazlığı", f"{tr} / {en}")
        for r in relations:
            if not r["to_field"]:
                flag(t, r["field"], "İlişkide hedef alan yok", r["to_table"])
            if r["field"] not in {f["name"] for f in fields}:
                flag(t, r["field"], "İlişki kaynağı tabloda yok", r["to_table"])

    out = ROOT / "data" / "community"
    out.mkdir(parents=True, exist_ok=True)
    (out / "ugurozpinar.json").write_text(json.dumps({
        "source": "https://github.com/ugurozpinar/Logo",
        "license": "Apache-2.0",
        "tables": tables,
    }, ensure_ascii=False, indent=1), "utf-8")

    rep = ROOT / "reports"
    rep.mkdir(exist_ok=True)
    total_f = sum(len(t["fields"]) for t in tables.values())
    lines = ["# Topluluk kaynağı otomatik anomali raporu", "",
             f"Kaynak: ugurozpinar/Logo — {len(tables)} tablo, {total_f} alan.", "",
             "| Kural | Adet |", "|---|---|"]
    lines += [f"| {k} | {len(v)} |" for k, v in sorted(anomalies.items(), key=lambda kv: -len(kv[1]))]
    for k, v in sorted(anomalies.items(), key=lambda kv: -len(kv[1])):
        lines += ["", f"## {k} ({len(v)})", "", "| Tablo | Alan | Ayrıntı |", "|---|---|---|"]
        lines += [f"| {a['table']} | {a['field'] or ''} | {str(a['detail']).replace('|', '/')} |" for a in v]
    (rep / "community_anomalies.md").write_text("\n".join(lines) + "\n", "utf-8")
    print(f"{len(tables)} tablo, {total_f} alan, {sum(map(len, anomalies.values()))} anomali")
    for k, v in sorted(anomalies.items(), key=lambda kv: -len(kv[1])):
        print(f"  {len(v):5d}  {k}")


if __name__ == "__main__":
    main(Path(sys.argv[1]))
