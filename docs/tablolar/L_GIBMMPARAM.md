---
hide:
  - navigation
---

# L_GIBMMPARAM

<dl class="facts">
<div><dt>Tam ad</dt><dd>L_GIBMMPARAM</dd></div>
<div><dt>Kapsam</dt><dd>Sistem</dd></div>
<div><dt>Alan</dt><dd>3</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `GIBMMAPIKEY`<span class="ty">varchar(51)?</span> | API anahtarı<span class="en">API key</span> |
| 3 | `GIBMMAPISECRET`<span class="ty">varchar(51)?</span> | API gizli anahtarı<span class="en">API secret</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| GIBMMPARAM_I1 | evet | `LOGICALREF` |
