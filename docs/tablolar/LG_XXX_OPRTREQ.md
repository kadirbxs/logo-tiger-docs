---
hide:
  - navigation
---

# OPRTREQ

<p class="lede">Operasyon gereksinimleri<span class="en">Operation requirements</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_OPRTREQ</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>27</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `OPERATIONREF`<span class="ty">int?</span> | İşlem referansı<span class="en">Operation reference</span> |
| 3 | `LINENO_`<span class="ty">int?</span> | Satır numarası<span class="en">Line number</span> |
| 4 | `GROUP_`<span class="ty">smallint?</span> | İş istasyonu grup kodu<span class="en">Workstation group code</span> |
| 5 | `WSREF`<span class="ty">int?</span> | İş istasyonu referansı<span class="en">Workstation reference</span> |
| 6 | `BEGDATE`<span class="ty">datetime?</span> | Başlangıç tarihi<span class="en">Start date</span> |
| 7 | `FIXEDSETUPTIME`<span class="ty">int?</span> | Kurulum zamanı<span class="en">Fixed setup duration</span> |
| 8 | `BATCHQUANTITY`<span class="ty">float?</span> | İşlem partisi<span class="en">Operation batch</span> |
| 9 | `RUNTIME`<span class="ty">int?</span> | İşlem süresi<span class="en">Operation duration</span> |
| 10 | `TRANSBATCHQTY`<span class="ty">float?</span> | Taşıma partisi<span class="en">Transport batch</span> |
| 11 | `TRANSBATCHTIME`<span class="ty">int?</span> | Taşıma süresi<span class="en">Transport duration</span> |
| 12 | `INSPTIME`<span class="ty">int?</span> | Kontrol zamanı<span class="en">Control time</span> |
| 13 | `QUETIME`<span class="ty">int?</span> | Kuyruk süresi<span class="en">Duration in queue</span> |
| 14 | `HEADTIME`<span class="ty">int?</span> | Operasyon öncesi bekleme süresi<span class="en">Waiting duration before operation</span> |
| 15 | `TAILTIME`<span class="ty">int?</span> | Operasyon sonrası bekleme süresi<span class="en">Waiting duration after operation</span> |
| 16 | `USAGEPER`<span class="ty">float?</span> | Aktif çalışan<span class="en">Personnel in use</span> |
| 17 | `EFFICIENCY`<span class="ty">float?</span> | Verimlilik<span class="en">Efficiency</span> |
| 18 | `PRIORITY`<span class="ty">smallint?</span> | Öncelik<span class="en">Priority</span> |
| 19 | `MINAMOUNT`<span class="ty">float?</span> | Asgari miktar<span class="en">Minimum quantity</span> |
| 20 | `MAXAMOUNT`<span class="ty">float?</span> | Azami miktar<span class="en">Maximum quantity</span> |
| 21 | `CONDITION`<span class="ty">varchar(251)?</span> | Koşul<span class="en">Condition</span> |
| 22 | `LINEUPDELAY`<span class="ty">float?</span> |  |
| 23 | `DELAYUNIT`<span class="ty">smallint?</span> |  |
| 24 | `OCCSLICEUSAGE`<span class="ty">smallint?</span> |  |
| 25 | `OCCSLICETIME`<span class="ty">int?</span> |  |
| 26 | `WAITBATCHQTY`<span class="ty">float?</span> |  |
| 27 | `WAITBATCHTIME`<span class="ty">int?</span> |  |

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `OPERATIONREF` | [OPERTION](LG_XXX_OPERTION.md) | `LOGICALREF` |  |
| `WSREF` | [WORKSTAT](LG_XXX_WORKSTAT.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_OPRTREQ_I1 | evet | `LOGICALREF` |
| I021_OPRTREQ_I2 |  | `OPERATIONREF`, `PRIORITY`, `LINENO_` |
| I021_OPRTREQ_I3 | evet | `OPERATIONREF`, `GROUP_`, `WSREF`, `LOGICALREF` |
| I021_OPRTREQ_I4 |  | `FIXEDSETUPTIME` |
