"""Ham çıkarım (extract/raw/*.json) + açıklama katmanları -> data/tables/*.yaml

- Firma/dönem numaraları genelleştirilir: LG_<firma>_<dönem>_STLINE -> LG_XXX_YY_STLINE
- Firmaya özel tablolar (tarihli yedekler, tetikleyici log tabloları vb.) alınmaz.
- data/tables/*.yaml yalnızca şema + açıklama + kod anlamı içerir (herkese açık).
- Örnek veritabanına ait her şey (satır kovası, doluluk, gözlenen değerler)
  yalnızca data/private/observed.json dosyasına yazılır (gitignore).
- Açıklama önceliği: data/descriptions/*.yaml (TABLO.ALAN > ALAN force) > topluluk > ALAN.

Kullanım: python tools/ingest.py
"""
from __future__ import annotations

import json
import re
from collections import defaultdict
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "extract" / "raw"
DATA = ROOT / "data"


def load(name: str):
    p = RAW / name
    return json.loads(p.read_text("utf-8-sig")) if p.exists() else None


def make_generalizer(firm: str, period: str):
    rx_p = re.compile(rf"^(L[GV])_{firm}_{period}_")
    rx_f = re.compile(rf"^(L[GV])_{firm}_")

    def gen(name: str) -> str:
        name = rx_p.sub(r"\1_XXX_YY_", name)
        return rx_f.sub(r"\1_XXX_", name)
    return gen


def short(generic: str) -> str:
    """LG_XXX_YY_STLINE -> STLINE ; L_CAPIFIRM -> L_CAPIFIRM"""
    return re.sub(r"^LG_XXX_(YY_)?", "", generic)


def sql_type(c: dict) -> str:
    t = c["data_type"]
    if t in ("varchar", "char", "varbinary", "binary"):
        return f"{t}({'max' if c['max_length'] == -1 else c['max_length']})"
    if t in ("nvarchar", "nchar"):
        return f"{t}({'max' if c['max_length'] == -1 else c['max_length'] // 2})"
    if t in ("decimal", "numeric"):
        return f"{t}({c['precision']},{c['scale']})"
    return t


def community_key(generic: str, comm: dict | None = None) -> str:
    """Topluluk kaynağı tutarsız: LG_STLINE, L_DEMANDFICHE (dönem tablosu), LG_SLSMAN (sistem tablosu)."""
    s = short(generic)
    base = s[2:] if s.startswith("L_") else s
    cands = [generic, "LG_" + base, "L_" + base] if generic.startswith("L_") else ["LG_" + s, "L_" + s]
    if comm is not None:
        for c in cands:
            if c in comm:
                return c
    return cands[0]


# Firmaya özel (Logo'ya ait olmayan) tablo adları: tarihli yedekler, kopya ve log tabloları
CUSTOM_RX = re.compile(r"\d{4,}|_\d+$|YEDEK|_YDK$|(?<!^L)_LOG$|\$|_GTIP$|GRUP$|_TMP\d|PERFTEST")
PER_FIRM_RX = re.compile(r"^(L_RPFILTS|L_RPLAYS_|L_TABLELAYS_)(\d{3})$")


def table_name_filter(firm: str, gen):
    """Ham ad -> genelleştirilmiş ad ya da None (yayınlanmayacak)."""
    def f(raw: str) -> str | None:
        if not (raw.startswith("L_") or raw.startswith("LG_")):   # büyük/küçük harf duyarlı: lg_... elle açılmış
            return None
        m = PER_FIRM_RX.match(raw)
        if m:
            return m.group(1) + "XXX" if m.group(2) == firm else None
        g = gen(raw)
        if re.match(r"^L[GV]_\d", g):            # genelleşmemiş (başka firma/dönem) ad
            return None
        return None if CUSTOM_RX.search(short(g)) else g
    return f


def load_descriptions() -> tuple[dict, dict, dict]:
    """descriptions/*.yaml -> (ad bazlı, TABLO.ALAN bazlı, tablo açıklamaları)."""
    by_name, by_table, tables = {}, {}, {}
    d = DATA / "descriptions"
    for p in (sorted(d.glob("*.yaml")) if d.exists() else []):
        doc = yaml.safe_load(p.read_text("utf-8")) or {}
        for k, v in (doc.get("tables") or {}).items():
            tables[k] = v
        for k, v in (doc.get("fields") or {}).items():
            (by_table if "." in k else by_name)[k] = v
    return by_name, by_table, tables


# ---------------------------------------------------------------- metin cilası
_TR_LOWER = str.maketrans({"I": "ı", "İ": "i"})
EN_TERMS = [(r"\bSafe Deposits?\b", "Cash Register"), (r"\bOverhead Pools?\b", "Cost Center"),
            (r"\bLogical Reference\b", "Reference"), (r"\bLogicalref\b", "Reference"),
            (r"\bRef\.?$", "Reference"), (r"\bRef\.(?=\s)", "Reference"), (r"\bNr\.(?=\s|$)", "Number"), (r"\bStandart\b", "Standard")]
TR_TERMS = [(r"\b[Ll]og\.\s*[Rr]ef\.?", "referansı"), (r"\b[Rr]ef\.?$", "referansı"), (r"\b[Rr]ef\.(?=\s)", "referansı"),
            (r"\bNo\.$", "numarası"), (r"Ünvan", "Unvan"), (r"ünvan", "unvan")]


def _sentence_case(text: str, tr: bool) -> str:
    words = text.split(" ")
    out = []
    for i, w in enumerate(words):
        core = re.sub(r"[^\wçğıöşüÇĞİÖŞÜ]", "", w)
        if i > 0 and core and core[0].isupper() and core[1:].islower() and not any(ch.isdigit() for ch in core):
            w = w.translate(_TR_LOWER).lower() if tr else w.lower()
        out.append(w)
    s = " ".join(out)
    return s[:1].upper() + s[1:]


def polish(text: str | None, tr: bool) -> str | None:
    if not text:
        return text
    t = re.sub(r"\s+", " ", str(text)).strip()
    for a, b in (TR_TERMS if tr else EN_TERMS):
        t = re.sub(a, b, t)
    t = re.sub(r"\b([A-Za-zçğıöşüÇĞİÖŞÜ][a-zçğıöşü]{2,})(\d+)\b", r"\1 \2", t)   # "Field46" -> "Field 46"
    t = re.sub(r"\b[Uu]ser defined\b", "User-defined", t)
    t = t.rstrip(".").strip()
    return _sentence_case(t, tr)


class Dumper(yaml.SafeDumper):
    pass


Dumper.add_representer(str, lambda d, s: d.represent_scalar("tag:yaml.org,2002:str", s,
                                                            style="|" if "\n" in s else None))


def main() -> None:
    schema = load("01_schema.json")
    if not schema:
        raise SystemExit("extract/raw/01_schema.json yok")
    gen = make_generalizer(schema["firm"], schema["period"])
    combos = load("02a_enum_combos.json") or []
    auto = load("02b_enum_auto.json") or []
    usage = load("04_column_usage.json") or []
    comm = json.loads((DATA / "community" / "ugurozpinar.json").read_text("utf-8"))["tables"]
    keep = table_name_filter(schema["firm"], gen)
    d_name, d_table, d_tables = load_descriptions()
    rp = DATA / "relations.yaml"
    rel_fix = yaml.safe_load(rp.read_text("utf-8")) if rp.exists() else {}
    rel_drop = set(rel_fix.get("drop", []))

    cols = defaultdict(list)
    for c in schema["columns"]:
        g = keep(c["table_name"])
        if g:
            cols[g].append(c)
    idx = defaultdict(lambda: defaultdict(list))
    for i in schema["indexes"]:
        g = keep(i["table_name"])
        if g:
            idx[g][i["index_name"]].append(i)
    enum_obs = {(keep(a["table"]), a["column"]): a for a in auto if keep(a["table"])}
    use = {(keep(u["table"]), u["column"]): u["pct"] for u in usage if keep(u["table"])}
    private: dict = {"tables": {}}
    dropped = sorted(t["table_name"] for t in schema["tables"] if not keep(t["table_name"]))

    out_dir = DATA / "tables"
    out_dir.mkdir(parents=True, exist_ok=True)
    for old in out_dir.glob("*.yaml"):
        old.unlink()

    stats = defaultdict(int)
    missing_in_db: dict[str, list[str]] = {}
    for t in schema["tables"]:
        g = keep(t["table_name"])
        if not g:
            continue
        priv = private["tables"].setdefault(g, {"rows": t["row_bucket"], "fields": {}})
        level = "system" if g.startswith("L_") else ("period" if g.startswith("LG_XXX_YY_") else "firm")
        ck = community_key(g, comm)
        ct = comm.get(ck, {})
        cf = {f["name"]: f for f in ct.get("fields", [])}
        crel = defaultdict(list)
        for r in ct.get("relations", []):
            crel[r["field"]].append(r)

        fields = []
        for c in sorted(cols[g], key=lambda x: x["column_id"]):
            n = c["column_name"]
            f = {"name": n, "type": sql_type(c), "nullable": bool(c["is_nullable"])}
            if c.get("default_definition"):
                f["default"] = c["default_definition"]
            if c.get("is_identity"):
                f["identity"] = True
            pf = {}
            if (g, n) in use:
                pf["usage_pct"] = use[(g, n)]
            eo = enum_obs.get((g, n))
            if eo:
                pf["distinct"] = eo["distinct"]
                if "values" in eo:
                    pf["values"] = {str(v["v"]) if v["v"] is not None else "NULL": v["b"] for v in eo["values"]}
            if pf:
                priv["fields"][n] = pf
            if n in cf:
                x = cf[n]
                f["desc_tr"] = x["desc_tr"] or None
                f["desc_en"] = x["desc_en"] or None
                f["desc_source"] = "community"
                if x["enum_tr"]:
                    en = {e["code"]: e["label"] for e in x["enum_en"]}
                    f["enum"] = [{"code": e["code"], "tr": e["label"], "en": en.get(e["code"]),
                                  "source": "community"} for e in x["enum_tr"]]
                stats["fields_with_community_desc"] += 1
            sk = short(g)
            ov = d_table.get(f"{sk}.{n}", "missing")
            gn = d_name.get(n)
            if ov != "missing":                      # tabloya özel açıklama (None = yanlış açıklamayı sil)
                f["desc_tr"] = (ov or {}).get("tr")
                f["desc_en"] = (ov or {}).get("en")
                f["desc_source"] = (ov or {}).get("basis", "curated")
            elif gn and (gn.get("force") or not f.get("desc_tr")):
                f["desc_tr"], f["desc_en"] = gn.get("tr"), gn.get("en")
                f["desc_source"] = gn.get("basis", "curated")
            if f.get("desc_tr"):
                f["desc_tr"], f["desc_en"] = polish(f["desc_tr"], True), polish(f.get("desc_en"), False)
            if not f.get("desc_tr"):
                for k in ("desc_tr", "desc_en", "desc_source"):
                    f.pop(k, None)
            if n in crel:
                f["references"] = [{"table": r["to_table"], "field": r["to_field"], "source": "community",
                                    **({"condition": r["condition"]} if r["condition"] else {})} for r in crel[n]]
            key = f"{sk}.{n}"
            if key in rel_fix.get("replace", {}):
                f["references"] = [{"table": r["table"], "field": "LOGICALREF", "source": "db-verified",
                                    **({"condition": str(r["condition"])} if r.get("condition") else {})}
                                   for r in rel_fix["replace"][key]]
            if f.get("references"):
                f["references"] = [r for r in f["references"]
                                   if f"{key} -> {re.sub(r'^(LG|L)_(XXX_)?(YY_)?', '', r['table'])}" not in rel_drop]
                if not f["references"]:
                    del f["references"]
            fields.append(f)
            stats["fields"] += 1

        db_names = {c["column_name"] for c in cols[g]}
        gone = [n for n in cf if n not in db_names]
        if gone:
            missing_in_db[g] = gone

        indexes = []
        for name, segs in idx[g].items():
            s0 = segs[0]
            indexes.append({
                "name": gen(name) if name.startswith(("LG_", "LV_")) else name,
                "unique": bool(s0["is_unique"]), "primary": bool(s0["is_primary_key"]),
                "keys": [s["column_name"] + (" DESC" if s["is_descending_key"] else "")
                         for s in sorted(segs, key=lambda s: s["key_ordinal"]) if not s["is_included_column"]],
                **({"include": [s["column_name"] for s in segs if s["is_included_column"]]}
                   if any(s["is_included_column"] for s in segs) else {}),
            })

        td = d_tables.get(short(g)) or {}
        doc = {
            "table": g, "short": short(g), "level": level,
            "desc_tr": td.get("tr"),
            "desc_en": td.get("en") or ct.get("desc_en"),
            "in_community": bool(ct),
            "fields": fields, "indexes": indexes,
        }
        (out_dir / f"{g}.yaml").write_text(yaml.dump(doc, Dumper=Dumper, allow_unicode=True, sort_keys=False, width=200), "utf-8")
        stats["tables"] += 1
        stats["tables_in_community"] += bool(ct)

    # Örnek DB'ye ait her şey yalnızca yerelde kalır
    private["combos"] = [{"table": gen(c["table"]), "columns": c["columns"], "rows": c["rows"]} for c in combos]
    private["dropped_tables"] = dropped
    (DATA / "private").mkdir(exist_ok=True)
    (DATA / "private" / "observed.json").write_text(json.dumps(private, ensure_ascii=False, indent=1), "utf-8")
    (DATA / "evidence").mkdir(exist_ok=True)
    meta = {"schema_version": ".".join(str(schema["logo_version"]["L_CAPIVERS"][0][k]) for k in ("MAJDBVERS", "MINDBVERS", "RELDBVERS")),
            "sql_compat_level": schema["server"][0]["compat_level"], "collation": schema["server"][0]["db_collation"],
            **stats}
    (DATA / "evidence" / "meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1), "utf-8")

    rep = ROOT / "reports" / "community_vs_db.md"
    comm_tables_missing = sorted(k for k in comm if k not in {community_key(keep(t["table_name"]), comm) for t in schema["tables"] if keep(t["table_name"])})
    lines = ["# Topluluk kaynağı ↔ veritabanı karşılaştırması", "",
             f"- DB tablo sayısı: {stats['tables']} (toplulukta olan: {stats['tables_in_community']})",
             f"- DB alan sayısı: {stats['fields']} (topluluk açıklaması olan: {stats['fields_with_community_desc']})",
             f"- Toplulukta olup DB'de bulunmayan tablolar: {len(comm_tables_missing)}", "",
             "## Toplulukta olup DB'de bulunmayan tablolar", "", ", ".join(comm_tables_missing) or "—", "",
             "## Toplulukta olup DB'de bulunmayan alanlar", "", "| Tablo | Alanlar |", "|---|---|"]
    lines += [f"| {k} | {', '.join(v)} |" for k, v in sorted(missing_in_db.items())]
    rep.write_text("\n".join(lines) + "\n", "utf-8")
    print(json.dumps(meta, ensure_ascii=False))


if __name__ == "__main__":
    main()
