---
hide:
  - navigation
---

# OCCUPATION

<p class="lede">Üretim kaynak kullanımları<span class="en">Production resource usages</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_OCCUPATION</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>27</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `PRODORDREF`<span class="ty">int?</span> | Üretim emri referansı<span class="en">Production order reference</span> |
| 3 | `DISPLINEREF`<span class="ty">int?</span> | İş emri referansı<span class="en">Work order reference</span> |
| 4 | `OCCSTATUS`<span class="ty">smallint?</span> | Kaynak durumu<span class="en">Resource status</span> |
| 5 | `OCCTYPE`<span class="ty">smallint?</span> | Kaynak tipi<span class="en">Resource type</span> |
| 6 | `LABORREQREF`<span class="ty">int?</span> | İşgücü ihtiyacı referansı<span class="en">Labor requirement reference</span> |
| 7 | `EMPREF`<span class="ty">int?</span> | Çalışan referansı<span class="en">Employee reference</span> |
| 8 | `TOOLREQREF`<span class="ty">int?</span> | Araç gereksinimi referansı<span class="en">Tool requirement reference</span> |
| 9 | `TOOLREF`<span class="ty">int?</span> | Araç referansı<span class="en">Tool reference</span> |
| 10 | `AMOUNT`<span class="ty">float?</span> | Miktar<span class="en">Quantity</span> |
| 11 | `BEGDATE`<span class="ty">datetime?</span> | Başlangıç tarihi<span class="en">Start date</span> |
| 12 | `BEGTIME`<span class="ty">int?</span> | Başlangıç saati<span class="en">Start time</span> |
| 13 | `ENDDATE`<span class="ty">datetime?</span> | Bitiş tarihi<span class="en">End date</span> |
| 14 | `ENDTIME`<span class="ty">int?</span> | Bitiş saati<span class="en">End time</span> |
| 15 | `DURATION`<span class="ty">float?</span> | Süre<span class="en">Duration</span> |
| 16 | `WIZENTRY`<span class="ty">smallint?</span> | Kullanıcı girişi<span class="en">User entry</span> |
| 17 | `COSTFACTOR`<span class="ty">float?</span> | Maliyet katsayısı<span class="en">Cost factor</span> |
| 18 | `OPDURATION`<span class="ty">float?</span> | İşlem süresi<span class="en">Operation duration</span> |
| 19 | `OPAMOUNT`<span class="ty">float?</span> | İşlem miktarı<span class="en">Operation quantity</span> |
| 20 | `SETUPTIME`<span class="ty">int?</span> | Kurulum zamanı<span class="en">Fixed setup duration</span> |
| 21 | `RUNBATCH`<span class="ty">float?</span> | İşlem partisi<span class="en">Operation batch</span> |
| 22 | `RUNTIME`<span class="ty">int?</span> | İşlem süresi<span class="en">Operation duration</span> |
| 23 | `MOVEBATCH`<span class="ty">float?</span> | Taşıma partisi<span class="en">Transport batch</span> |
| 24 | `MOVETIME`<span class="ty">int?</span> | Taşıma süresi<span class="en">Transport duration</span> |
| 25 | `CALCTYP`<span class="ty">smallint?</span> | İşlem süresi hesaplama türü<span class="en">Operation duration calculation type</span> |
| 26 | `WAITBATCH`<span class="ty">float?</span> |  |
| 27 | `WAITTIME`<span class="ty">int?</span> |  |

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `PRODORDREF` | [PRODORD](LG_XXX_PRODORD.md) | `LOGICALREF` |  |
| `DISPLINEREF` | [DISPLINE](LG_XXX_DISPLINE.md) | `LOGICALREF` |  |
| `LABORREQREF` | [LABORREQ](LG_XXX_LABORREQ.md) | `LOGICALREF` |  |
| `EMPREF` | [EMPLOYEE](LG_XXX_EMPLOYEE.md) | `LOGICALREF` |  |
| `TOOLREQREF` | [TOOLREQ](LG_XXX_TOOLREQ.md) | `LOGICALREF` |  |
| `TOOLREF` | [ITEMS](LG_XXX_ITEMS.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_OCCUPATION_I1 | evet | `LOGICALREF` |
| I021_OCCUPATION_I2 |  | `PRODORDREF` |
| I021_OCCUPATION_I3 |  | `DISPLINEREF` |
| I021_OCCUPATION_I4 |  | `EMPREF` |
| I021_OCCUPATION_I5 |  | `PRODORDREF`, `DISPLINEREF` |
| I021_OCCUPATION_I6 |  | `OCCTYPE`, `EMPREF`, `OCCSTATUS`, `WIZENTRY`, `PRODORDREF`, `DISPLINEREF` |
