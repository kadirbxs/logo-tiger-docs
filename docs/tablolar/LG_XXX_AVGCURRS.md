---
hide:
  - navigation
---

# AVGCURRS

<p class="lede">Dönem ortalama döviz kurları<span class="en">Period average exchange rates</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_AVGCURRS</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>4</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `CURRTYPE`<span class="ty">smallint?</span> | Döviz türü<span class="en">Currency type</span> |
| 3 | `PERIODREF`<span class="ty">int?</span> | Periyot referansı<span class="en">Period reference</span> |
| 4 | `AVGCURRVAL`<span class="ty">float?</span> | Ortalama döviz değeri<span class="en">Average currency value</span> |

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `PERIODREF` | [STDCOSTPERIOD](LG_XXX_STDCOSTPERIOD.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_AVGCURRS_I1 | evet | `LOGICALREF` |
| I021_AVGCURRS_I2 | evet | `CURRTYPE`, `PERIODREF` |
