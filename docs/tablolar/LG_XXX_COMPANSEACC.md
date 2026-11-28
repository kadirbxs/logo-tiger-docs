---
hide:
  - navigation
---

# COMPANSEACC

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_COMPANSEACC</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>5</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `CARDREF`<span class="ty">int?</span> | Hesap kartı referansı<span class="en">Account card reference</span> |
| 3 | `ACCOUNTREF`<span class="ty">int?</span> | Karşı muhasebe hesabı referansı<span class="en">Contra GL account reference</span> |
| 4 | `TRNTYPE`<span class="ty">smallint?</span> | Hareket türü<span class="en">Transaction type</span> |
| 5 | `MIRRORACC`<span class="ty">smallint?</span> | Karşı hesap<span class="en">Offset account</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_COMPANSEACC_I1 | evet | `LOGICALREF` |
| I021_COMPANSEACC_I2 |  | `CARDREF` |
| I021_COMPANSEACC_I3 | evet | `ACCOUNTREF` |
