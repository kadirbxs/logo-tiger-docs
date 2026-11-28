---
hide:
  - navigation
---

# OVHCDISTRATE

<p class="lede">Service Distrubuting Cards</p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_OVHCDISTRATE</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>5</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `CARDREF`<span class="ty">int?</span> | Genel gider - malzeme Ref._Hizmet tipi<span class="en">Overhead item reference _ service type</span> |
| 3 | `COSTPRDREF`<span class="ty">int?</span> | Maliyet periyodu referansı<span class="en">Cost period reference</span> |
| 4 | `CENTERREF`<span class="ty">int?</span> | Genel gider - malzeme Ref._Üretim tipi<span class="en">Overhead item reference _ production type</span> |
| 5 | `DISTRATE`<span class="ty">float?</span> | Hizmet dağıtım oranı<span class="en">Service distribution rate</span> |

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `CARDREF` | [OVRHDCENTER](LG_XXX_OVRHDCENTER.md) | `LOGICALREF` |  |
| `COSTPRDREF` | [STDCOSTPERIOD](LG_XXX_STDCOSTPERIOD.md) | `LOGICALREF` |  |
| `CENTERREF` | [OVRHDCENTER](LG_XXX_OVRHDCENTER.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_OVHCDISTRATE_I1 | evet | `LOGICALREF` |
| I021_OVHCDISTRATE_I2 |  | `CARDREF`, `COSTPRDREF` |
