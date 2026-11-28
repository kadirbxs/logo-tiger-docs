---
hide:
  - navigation
---

# FINTBLLINEACC

<p class="lede">Mali tablo satırı hesap bağlantıları<span class="en">Financial statement line account links</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_FINTBLLINEACC</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>5</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `TBLREF`<span class="ty">int?</span> |  |
| 3 | `LNREF`<span class="ty">int?</span> |  |
| 4 | `TBLTYP`<span class="ty">smallint?</span> |  |
| 5 | `ACCOUNTREF`<span class="ty">int?</span> | Muhasebe hesabı referansı<span class="en">GL account reference</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_FINTBLLINEACC_I1 | evet | `LOGICALREF` |
