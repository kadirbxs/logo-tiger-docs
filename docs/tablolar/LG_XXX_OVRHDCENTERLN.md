---
hide:
  - navigation
---

# OVRHDCENTERLN

<p class="lede">Genel gider merkezi satırları<span class="en">Overhead center lines</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_OVRHDCENTERLN</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>15</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `OVRHDCENTERREF`<span class="ty">int?</span> | Genel gider - malzeme referansı<span class="en">Overhead item reference</span> |
| 3 | `COSTPRDREF`<span class="ty">int?</span> | Maliyet periyodu referansı<span class="en">Cost period reference</span> |
| 4 | `OVERHEADREF`<span class="ty">int?</span> | Genel gider (çıkış) kart referansı<span class="en">Overhead (outgoing) card reference</span> |
| 5 | `CAPACITY`<span class="ty">float?</span> | Kapasite<span class="en">Capacity</span> |
| 6 | `TOTAL`<span class="ty">float?</span> | Toplam<span class="en">Total</span> |
| 7 | `REPORTRATE`<span class="ty">float?</span> | Raporlama dövizi kuru<span class="en">Reporting currency rate</span> |
| 8 | `ACTIVITYAMOUNT`<span class="ty">float?</span> | Aktivite kapasitesi<span class="en">Activity capacity</span> |
| 9 | `OVHDSTDUNITCOST`<span class="ty">float?</span> | Genel gider standart birim maliyeti<span class="en">Overhead standard unit cost</span> |
| 10 | `PRDLINENR`<span class="ty">smallint?</span> | Periyot satır numarası<span class="en">Period line number</span> |
| 11 | `LINENR`<span class="ty">smallint?</span> | Satır numarası<span class="en">Line number</span> |
| 12 | `LINETYPE`<span class="ty">smallint?</span> | Satır türü<span class="en">Line type</span> |
| 13 | `INDIRECTREF`<span class="ty">int?</span> | Üst satır referansı<span class="en">Parent line reference</span> |
| 14 | `DISTRATEREF`<span class="ty">int?</span> | Hizmet dağıtım referansı<span class="en">Service distributing card reference</span> |
| 15 | `RDTOTAL`<span class="ty">float?</span> | Raporlama dövizi - toplam<span class="en">Reporting currency - total</span> |

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `OVRHDCENTERREF` | [OVRHDCENTER](LG_XXX_OVRHDCENTER.md) | `LOGICALREF` |  |
| `COSTPRDREF` | [STDCOSTPERIOD](LG_XXX_STDCOSTPERIOD.md) | `LOGICALREF` |  |
| `OVERHEADREF` | [OVERHEADS](LG_XXX_OVERHEADS.md) | `LOGICALREF` |  |
| `INDIRECTREF` | [OVRHDCENTERLN](LG_XXX_OVRHDCENTERLN.md) | `LOGICALREF` |  |
| `DISTRATEREF` | [OVHCDISTRATE](LG_XXX_OVHCDISTRATE.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_OVRHDCENTERLN_I1 | evet | `LOGICALREF` |
| I021_OVRHDCENTERLN_I2 |  | `OVRHDCENTERREF`, `COSTPRDREF`, `OVERHEADREF` |
| I021_OVRHDCENTERLN_I3 |  | `INDIRECTREF`, `DISTRATEREF` |
