---
hide:
  - navigation
---

# EXPCREDITLN

<p class="lede">İhracat kredisi satırları<span class="en">Export loan lines</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_EXPCREDITLN</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>14</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `EXCREDITREF`<span class="ty">int?</span> | İhracat kredisi referansı<span class="en">Export credit reference</span> |
| 3 | `GTIPCODE`<span class="ty">varchar(25)?</span> | GTIP kodu<span class="en">GTIP code</span> |
| 4 | `UNITSETREF`<span class="ty">int?</span> | Birim seti referansı<span class="en">Unit sets reference</span> |
| 5 | `UOMREF`<span class="ty">int?</span> | Birim referansı<span class="en">Unit reference</span> |
| 6 | `AMOUNT`<span class="ty">float?</span> | Tutar<span class="en">Amount</span> |
| 7 | `TRCURR`<span class="ty">smallint?</span> | İşlem dövizi türü<span class="en">Transaction currency</span> |
| 8 | `TRTOTAL`<span class="ty">float?</span> | Alacak (İD)<span class="en">Credit amount (transaction currency)</span> |
| 9 | `TRRATE`<span class="ty">float?</span> | İşlem dövizi kuru<span class="en">Transaction currency rate</span> |
| 10 | `REPORTRATE`<span class="ty">float?</span> | Raporlama dövizi kuru<span class="en">Reporting currency rate</span> |
| 11 | `LINENO_`<span class="ty">smallint?</span> | Satır numarası<span class="en">Line number</span> |
| 12 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 13 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 14 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_EXPCREDITLN_I1 | evet | `LOGICALREF` |
| I021_EXPCREDITLN_I2 |  | `EXCREDITREF`, `LINENO_` |
