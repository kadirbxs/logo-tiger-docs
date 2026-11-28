---
hide:
  - navigation
---

# ITMLVLTMPLN

<p class="lede">Malzeme stok seviye şablonu satırları<span class="en">Item stock level template lines</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_ITMLVLTMPLN</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>19</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `ITMLVLTMPREF`<span class="ty">int?</span> | Malzeme seviye şablonu referansı<span class="en">Item level template reference</span> |
| 3 | `LINENO_`<span class="ty">smallint?</span> | Satır numarası<span class="en">Line number</span> |
| 4 | `WAREHOUSE`<span class="ty">smallint?</span> | Ambar numarası<span class="en">Warehouse number</span> |
| 5 | `LINETYPE`<span class="ty">smallint?</span> | Satır türü<span class="en">Line type</span> |
| 6 | `CODE`<span class="ty">varchar(25)?</span> | Kod<span class="en">Code</span> |
| 7 | `NAME`<span class="ty">varchar(201)?</span> | Adı<span class="en">Name</span> |
| 8 | `VCODE`<span class="ty">varchar(25)?</span> |  |
| 9 | `VNAME`<span class="ty">varchar(51)?</span> |  |
| 10 | `EXCEPTION_`<span class="ty">smallint?</span> |  |
| 11 | `MINDAYS`<span class="ty">smallint?</span> | Asgari gün sayısı<span class="en">Minimum number of days</span> |
| 12 | `MAXDAYS`<span class="ty">smallint?</span> | Azami gün sayısı<span class="en">Maximum number of days</span> |
| 13 | `PROCUREDAYS`<span class="ty">smallint?</span> | Temin süresi (gün)<span class="en">Procurement lead time (days)</span> |
| 14 | `PERIOD`<span class="ty">smallint?</span> |  |
| 15 | `ORDERCOEF`<span class="ty">float?</span> |  |
| 16 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 17 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 18 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 19 | `WFSTATUS`<span class="ty">int?</span> | İş akışı durumu<span class="en">Workflow status</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_ITMLVLTMPLN_I1 | evet | `LOGICALREF` |
| I021_ITMLVLTMPLN_I2 | evet | `ITMLVLTMPREF`, `LINENO_`, `LOGICALREF` |
