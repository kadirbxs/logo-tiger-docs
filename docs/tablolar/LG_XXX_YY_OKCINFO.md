---
hide:
  - navigation
---

# OKCINFO

<p class="lede">ÖKC (yazar kasa) fiş bilgileri<span class="en">Cash register (fiscal device) receipt information</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_OKCINFO</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>11</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `INVOICEREF`<span class="ty">int?</span> | Fatura referansı<span class="en">Invoice reference</span> |
| 3 | `FICHETYPE`<span class="ty">smallint?</span> | Fiş türü<span class="en">Voucher type</span> |
| 4 | `FICHENUMBER`<span class="ty">varchar(25)?</span> | Fiş numarası<span class="en">Voucher number</span> |
| 5 | `DATE_`<span class="ty">datetime?</span> | Tarih<span class="en">Date</span> |
| 6 | `TIME_`<span class="ty">int?</span> | Zaman<span class="en">Time</span> |
| 7 | `SERIALNUMBER`<span class="ty">varchar(25)?</span> | Seri numarası<span class="en">Serial number</span> |
| 8 | `ZNUMBER`<span class="ty">varchar(25)?</span> | Z raporu numarası<span class="en">Z report number</span> |
| 9 | `FIXEDVALUE`<span class="ty">varchar(25)?</span> |  |
| 10 | `LINENR`<span class="ty">smallint?</span> | Satır numarası<span class="en">Line number</span> |
| 11 | `STFREF`<span class="ty">int?</span> | Malzeme fişi referansı<span class="en">Item slip reference</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_OKCINFO_I1 | evet | `LOGICALREF` |
| I021_06_OKCINFO_I2 |  | `INVOICEREF` |
