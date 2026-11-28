---
hide:
  - navigation
---

# TRADGRPAYPLANCON

<p class="lede">Ticari işlem grubu - ödeme planı bağlantıları<span class="en">Trading group to payment plan links</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_TRADGRPAYPLANCON</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>4</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `LINENR`<span class="ty">smallint?</span> | Satır numarası<span class="en">Line number</span> |
| 3 | `TRDGRPREF`<span class="ty">int?</span> |  |
| 4 | `PAYPLANREF`<span class="ty">int?</span> | Ödeme planı referansı<span class="en">Payment plan reference</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_TRADGRPAYPLANCON_I1 | evet | `LOGICALREF` |
