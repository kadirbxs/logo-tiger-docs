---
hide:
  - navigation
---

# DIIBLINE

<p class="lede">Dahilde işleme izin belgesi satırları<span class="en">Inward processing permit lines</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_DIIBLINE</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>18</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `DIIBFICHEREF`<span class="ty">int?</span> | Dahilde işleme izin belgesi referansı<span class="en">Inward processing license reference</span> |
| 3 | `LINETYPE`<span class="ty">smallint?</span> | Satır türü<span class="en">Line type</span> |
| 4 | `LINENO_`<span class="ty">smallint?</span> | Satır numarası<span class="en">Line number</span> |
| 5 | `GTIPCODE`<span class="ty">varchar(25)?</span> | GTIP kodu<span class="en">GTIP code</span> |
| 6 | `UOMREF`<span class="ty">int?</span> | Birim referansı<span class="en">Unit reference</span> |
| 7 | `USREF`<span class="ty">int?</span> | Birim seti referansı<span class="en">Unit set reference</span> |
| 8 | `AMOUNT`<span class="ty">float?</span> | Miktar<span class="en">Quantity</span> |
| 9 | `TRNET`<span class="ty">float?</span> | İşlem dövizi cinsinden net tutar<span class="en">Net amount in transaction currency</span> |
| 10 | `TRCURR`<span class="ty">smallint?</span> | İşlem dövizi türü<span class="en">Transaction currency</span> |
| 11 | `USAGEAMOUNT`<span class="ty">float?</span> | Miktar<span class="en">Quantity</span> |
| 12 | `LINEEXP`<span class="ty">varchar(31)?</span> | Satır açıklaması<span class="en">Line description</span> |
| 13 | `SPECODE`<span class="ty">varchar(11)?</span> | Özel kod<span class="en">Special code</span> |
| 14 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 15 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 16 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 17 | `DIIBLINECODE`<span class="ty">varchar(12)?</span> | DİİB satır kodu<span class="en">Inward processing license line code</span> |
| 18 | `SELLDIIBLINECODE`<span class="ty">varchar(12)?</span> |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_DIIBLINE_I1 | evet | `LOGICALREF` |
| I021_06_DIIBLINE_I2 | evet | `DIIBFICHEREF`, `LINETYPE`, `LINENO_` |
| I021_06_DIIBLINE_I3 |  | `LINETYPE`, `GTIPCODE` |
