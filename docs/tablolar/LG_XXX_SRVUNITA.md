---
hide:
  - navigation
---

# SRVUNITA

<p class="lede">Hizmet birim atamaları<span class="en">Service unit assignments</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_SRVUNITA</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>5</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `SRVREF`<span class="ty">int?</span> | Hizmet kartı referansı<span class="en">Service card reference</span> |
| 3 | `LINENR`<span class="ty">smallint?</span> | Satır numarası<span class="en">Line number</span> |
| 4 | `UNITLINEREF`<span class="ty">int?</span> | Birim referansı<span class="en">Unit reference</span> |
| 5 | `PRIORITY`<span class="ty">smallint?</span> | Öncelik<span class="en">Priority</span> |

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `SRVREF` | [SRVCARD](LG_XXX_SRVCARD.md) | `LOGICALREF` |  |
| `UNITLINEREF` | [UNITSETL](LG_XXX_UNITSETL.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_SRVUNITA_I1 | evet | `LOGICALREF` |
| I021_SRVUNITA_I2 |  | `SRVREF`, `LINENR` |
| I021_SRVUNITA_I3 | evet | `SRVREF`, `UNITLINEREF` |
| I021_SRVUNITA_I4 |  | `UNITLINEREF` |
