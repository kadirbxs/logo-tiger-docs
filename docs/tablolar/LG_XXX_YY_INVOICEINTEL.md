---
hide:
  - navigation
---

# INVOICEINTEL

<p class="lede">Fatura ek açıklamaları<span class="en">Invoice additional notes</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_INVOICEINTEL</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>15</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `INVOICEREF`<span class="ty">int?</span> | Fatura referansı<span class="en">Invoice reference</span> |
| 3 | `CLIENTREF`<span class="ty">int?</span> | Cari hesap referansı<span class="en">AR/AP reference</span> |
| 4 | `INVOICEINFO1`<span class="ty">varchar(51)?</span> | Fatura istihbarat bilgisi 1<span class="en">Invoice additional note 1</span> |
| 5 | `INVOICEINFO2`<span class="ty">varchar(51)?</span> | Fatura istihbarat bilgisi 2<span class="en">Invoice additional note 2</span> |
| 6 | `INVOICEINFO3`<span class="ty">varchar(51)?</span> | Fatura istihbarat bilgisi 3<span class="en">Invoice additional note 3</span> |
| 7 | `INVOICEINFO4`<span class="ty">varchar(51)?</span> | Fatura ek bilgisi 4<span class="en">Invoice additional info 4</span> |
| 8 | `INVOICEINFO5`<span class="ty">varchar(51)?</span> | Fatura istihbarat bilgisi 5<span class="en">Invoice additional note 5</span> |
| 9 | `INVOICEINFO6`<span class="ty">varchar(51)?</span> | Fatura istihbarat bilgisi 6<span class="en">Invoice additional note 6</span> |
| 10 | `INVOICEINFO7`<span class="ty">varchar(51)?</span> | Fatura istihbarat bilgisi 7<span class="en">Invoice additional note 7</span> |
| 11 | `INVOICEINFO8`<span class="ty">varchar(51)?</span> | Fatura istihbarat bilgisi 8<span class="en">Invoice additional note 8</span> |
| 12 | `INVOICEINFO9`<span class="ty">varchar(51)?</span> | Fatura istihbarat bilgisi 9<span class="en">Invoice additional note 9</span> |
| 13 | `INVOICEINFO10`<span class="ty">varchar(51)?</span> | Fatura istihbarat bilgisi 10<span class="en">Invoice additional note 10</span> |
| 14 | `INTELDESC`<span class="ty">varchar(51)?</span> | Ek açıklama<span class="en">Additional description</span> |
| 15 | `LINENUM`<span class="ty">smallint?</span> | Satır numarası<span class="en">Line number</span> |

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `INVOICEREF` | [INVOICE](LG_XXX_YY_INVOICE.md) | `LOGICALREF` |  |
| `CLIENTREF` | [CLCARD](LG_XXX_CLCARD.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_INVOICEINTEL_I1 | evet | `LOGICALREF` |
| I021_06_INVOICEINTEL_I2 |  | `INVOICEREF` |
| I021_06_INVOICEINTEL_I3 |  | `CLIENTREF` |
| I021_06_INVOICEINTEL_I4 |  | `INVOICEREF`, `LINENUM` |
