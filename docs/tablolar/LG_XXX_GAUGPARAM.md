---
hide:
  - navigation
---

# GAUGPARAM

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_GAUGPARAM</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>51</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `USERNR`<span class="ty">smallint?</span> | Kullanıcı numarası<span class="en">User number</span> |
| 3 | `GAUGTYPE`<span class="ty">smallint?</span> | Gösterge türü<span class="en">Indicator type</span> |
| 4 | `CARDREF`<span class="ty">int?</span> |  |
| 5 | `BRANCH`<span class="ty">smallint?</span> | İşyeri numarası<span class="en">Division (branch) number</span> |
| 6 | `CURRTYPE`<span class="ty">smallint?</span> | Döviz türü<span class="en">Currency type</span> |
| 7 | `CARDTYPE`<span class="ty">smallint?</span> | Kart türü<span class="en">Card type</span> |
| 8 | `ANTIALS`<span class="ty">smallint?</span> | Kenar yumuşatma<span class="en">Anti-aliasing</span> |
| 9 | `SHOWMARGIN`<span class="ty">smallint?</span> | Kenar boşluğunu göster<span class="en">Show margin</span> |
| 10 | `SHOWCIRCLES`<span class="ty">smallint?</span> | Daireleri göster<span class="en">Show circles</span> |
| 11 | `SHOWMAINTICKS`<span class="ty">smallint?</span> | Ana işaret çizgilerini göster<span class="en">Show main ticks</span> |
| 12 | `SHOWSUBTICKS`<span class="ty">smallint?</span> | Ara işaret çizgilerini göster<span class="en">Show sub ticks</span> |
| 13 | `SHOWINDICATORMIN`<span class="ty">smallint?</span> | Minimum göstergesini göster<span class="en">Show minimum indicator</span> |
| 14 | `SHOWINDICATORMID`<span class="ty">smallint?</span> | Orta göstergeyi göster<span class="en">Show middle indicator</span> |
| 15 | `SHOWINDICATORMAX`<span class="ty">smallint?</span> | Maksimum göstergesini göster<span class="en">Show maximum indicator</span> |
| 16 | `SHOWVALUES`<span class="ty">smallint?</span> | Değerleri göster<span class="en">Show values</span> |
| 17 | `SHOWCENTER`<span class="ty">smallint?</span> | Merkezi göster<span class="en">Show center</span> |
| 18 | `SHOWFRAME`<span class="ty">smallint?</span> | Çerçeveyi göster<span class="en">Show frame</span> |
| 19 | `SHOW3D`<span class="ty">smallint?</span> | Üç boyutlu gösterim<span class="en">3D display</span> |
| 20 | `SHOWCAPTION`<span class="ty">smallint?</span> | Başlığı göster<span class="en">Show caption</span> |
| 21 | `INDMIN`<span class="ty">int?</span> |  |
| 22 | `INDMAX`<span class="ty">int?</span> |  |
| 23 | `CENTRADIUS`<span class="ty">int?</span> |  |
| 24 | `CIRCRADIUS`<span class="ty">int?</span> | Daire yarıçapı<span class="en">Circle radius</span> |
| 25 | `SCALE`<span class="ty">int?</span> |  |
| 26 | `SCALEST`<span class="ty">int?</span> |  |
| 27 | `ANGLE`<span class="ty">int?</span> | Açı<span class="en">Angle</span> |
| 28 | `AWIDTH`<span class="ty">int?</span> |  |
| 29 | `NMAINT`<span class="ty">int?</span> |  |
| 30 | `LMAINT`<span class="ty">int?</span> |  |
| 31 | `LSUBT`<span class="ty">int?</span> |  |
| 32 | `CAPT`<span class="ty">varchar(256)?</span> |  |
| 33 | `MINC`<span class="ty">int?</span> |  |
| 34 | `MIDC`<span class="ty">int?</span> |  |
| 35 | `MAXC`<span class="ty">int?</span> |  |
| 36 | `FACEC`<span class="ty">int?</span> |  |
| 37 | `TICKSC`<span class="ty">int?</span> |  |
| 38 | `VALUEC`<span class="ty">int?</span> |  |
| 39 | `CAPTIONC`<span class="ty">int?</span> |  |
| 40 | `ARROWC`<span class="ty">int?</span> |  |
| 41 | `MARGINC`<span class="ty">int?</span> |  |
| 42 | `CENTERC`<span class="ty">int?</span> |  |
| 43 | `CIRCLEC`<span class="ty">int?</span> |  |
| 44 | `TIMEINTERVAL`<span class="ty">float?</span> |  |
| 45 | `BEGDATE`<span class="ty">datetime?</span> | Başlangıç tarihi<span class="en">Start date</span> |
| 46 | `ENDDATE`<span class="ty">datetime?</span> | Bitiş tarihi<span class="en">End date</span> |
| 47 | `HORZROTATE`<span class="ty">smallint?</span> |  |
| 48 | `VERTROTATE`<span class="ty">smallint?</span> |  |
| 49 | `RATE3B`<span class="ty">smallint?</span> |  |
| 50 | `ENLARGERATE`<span class="ty">smallint?</span> |  |
| 51 | `VARIANTREF`<span class="ty">int?</span> | Varyant referansı<span class="en">Variant reference</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_GAUGPARAM_I1 | evet | `LOGICALREF` |
| I021_GAUGPARAM_I2 | evet | `USERNR`, `GAUGTYPE` |
