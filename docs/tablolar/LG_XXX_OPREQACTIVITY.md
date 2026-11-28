---
hide:
  - navigation
---

# OPREQACTIVITY

<p class="lede">Operasyon gereksinimi faaliyetleri<span class="en">Operation requirement activities</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_OPREQACTIVITY</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>6</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `OPREQREF`<span class="ty">int?</span> | Operasyon ihtiyacı referansı<span class="en">Operation requirement reference</span> |
| 3 | `OVHDREF`<span class="ty">int?</span> | Genel gider (çıkış) referansı<span class="en">Overhead (outgoing) reference</span> |
| 4 | `FORMULA`<span class="ty">varchar(121)?</span> | Formül<span class="en">Formula</span> |
| 5 | `AMOUNT`<span class="ty">float?</span> |  |
| 6 | `WHENHAPPEN`<span class="ty">smallint?</span> | Aktivite zamanı<span class="en">Activity time</span> |

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `OPREQREF` | [OPRTREQ](LG_XXX_OPRTREQ.md) | `LOGICALREF` |  |
| `OVHDREF` | [OVERHEADS](LG_XXX_OVERHEADS.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_OPREQACTIVITY_I1 | evet | `LOGICALREF` |
