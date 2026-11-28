---
hide:
  - navigation
---

# OVRHDACCREF

<p class="lede">Genel gider muhasebe hesap bağlantıları<span class="en">Overhead GL account links</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_OVRHDACCREF</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>4</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `CARDREF`<span class="ty">int?</span> | Genel gider referansı<span class="en">OverHead card reference</span> |
| 3 | `ACCOUNTREF`<span class="ty">int?</span> | Muhasebe hesabı referansı<span class="en">GL account reference</span> |
| 4 | `TYP`<span class="ty">smallint?</span> |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_OVRHDACCREF_I1 | evet | `LOGICALREF` |
| I021_OVRHDACCREF_I2 |  | `CARDREF` |
| I021_OVRHDACCREF_I3 | evet | `ACCOUNTREF`, `TYP` |
