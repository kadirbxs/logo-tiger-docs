"""Kalite ve gizlilik kapısı. CI'da ve commit öncesi çalışır.

Kontroller:
  1. Gizlilik: git'e girecek dosyalarda e-posta, IP, gerçek firma/dönem numaralı tablo adı
     (LG_001_01_...) ve .privacy-denylist içindeki kelimeler (firma adı, sunucu adı...) olmamalı.
  2. Ham çıktı klasörleri (extract/out, extract/raw, data/private) izlenmiyor olmalı.
  3. Örnek veritabanına ait değerler (satır kovası, doluluk, gözlenen kod) yayın dosyalarına girmemeli.
  4. Firmaya özel tablo adları (tarihli yedekler, firma numaralı rapor tabloları) yayınlanmamalı.
Çıkış kodu != 0 ise hata vardır.
"""
from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TEXT_EXT = {".md", ".yml", ".yaml", ".json", ".py", ".ps1", ".sql", ".txt", ".html", ".css", ".js", ".toml"}
PATTERNS = {
    "e-posta": re.compile(r"[\w.+-]+@[\w-]+\.[\w.]{2,}"),
    "IP adresi": re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b"),
    # Hiçbir numaralı firma/dönem adı yayınlanmaz; örneklerde LG_XXX_YY_ kullanılır.
    "firma numaralı tablo adı": re.compile(r"\bL[GV]_\d{3}_(?:\d{2}_)?[A-Z]", re.I),
    "firma numaralı rapor tablosu": re.compile(r"\bL_(?:RPFILTS|RPLAYS_|TABLELAYS_)\d{3}\b"),
    "tarihli yedek tablo": re.compile(r"\bL[GV]?_(?:XXX_)?(?:YY_)?[A-Z]+_?\d{4,}"),
}
# Yayınlanan dosyalarda örnek DB izleri (yalnız docs/ ve data/tables/)
LEAK = {
    "örnek DB istatistiği": re.compile(r'class="(?:seen|fill|cov)\b|--p:\s*\d|Satır \(örnek DB\)|Örnek DB'),
    "örnek DB alanı (YAML)": re.compile(r"^\s*(?:rows|usage_pct|observed|distinct|values):", re.M),
}
ALLOW = {  # bilinen zararsız eşleşmeler
    "e-posta": {"noreply@github.com", "github-actions[bot]@users.noreply.github.com"},
}
SKIP_FILES = {"tools/check.py"}


def tracked_files() -> list[Path]:
    try:
        out = subprocess.run(["git", "ls-files", "-co", "--exclude-standard"], cwd=ROOT,
                             capture_output=True, text=True, check=True).stdout
        return [ROOT / p for p in out.splitlines()]
    except Exception:
        skip = {".git", ".venv", "site", "__pycache__", ".cache"}
        return [p for p in ROOT.rglob("*") if p.is_file() and not skip & set(p.relative_to(ROOT).parts)
                and not p.relative_to(ROOT).as_posix().startswith(("extract/out/", "extract/raw/", "data/private/"))]


def main() -> int:
    errors: list[str] = []
    deny_file = ROOT / ".privacy-denylist"
    deny = [w.strip().lower() for w in deny_file.read_text("utf-8").splitlines()
            if w.strip() and not w.startswith("#")] if deny_file.exists() else []

    for p in tracked_files():
        rel = p.relative_to(ROOT).as_posix()
        if rel.startswith(("extract/out/", "extract/raw/", "data/private/")):
            errors.append(f"{rel}: ham çıktı dosyası git'e girmemeli")
            continue
        if p.suffix.lower() not in TEXT_EXT or rel in SKIP_FILES or not p.exists():
            continue
        text = p.read_text("utf-8", errors="replace")
        low = text.lower()
        for kind, rx in PATTERNS.items():
            for m in rx.finditer(text):
                if m.group() in ALLOW.get(kind, set()):
                    continue
                line = text.count("\n", 0, m.start()) + 1
                errors.append(f"{rel}:{line}: {kind}: {m.group()}")
        if rel.startswith(("docs/", "data/tables/")):
            for kind, rx in LEAK.items():
                m = rx.search(text)
                if m:
                    errors.append(f"{rel}:{text.count(chr(10), 0, m.start()) + 1}: {kind}: {m.group().strip()}")
        for w in deny:
            i = low.find(w)
            if i >= 0:
                errors.append(f"{rel}:{low.count(chr(10), 0, i) + 1}: denylist kelimesi bulundu")

    if errors:
        print("GİZLİLİK/KALİTE HATALARI:")
        print("\n".join("  " + e for e in errors[:200]))
        return 1
    print(f"check.py: temiz ({'denylist ' + str(len(deny)) + ' kelime' if deny else 'UYARI: .privacy-denylist yok'})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
