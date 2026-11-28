---
hide:
  - navigation
---

# STOPTRANS

<p class="lede">Duruş hareketleri<span class="en">Stop transactions</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_STOPTRANS</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>17</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `PRODORDREF`<span class="ty">int?</span> | Üretim emri referansı<span class="en">Production order reference</span> |
| 3 | `DISPLINEREF`<span class="ty">int?</span> | İş emri referansı<span class="en">Work order reference</span> |
| 4 | `OPREF`<span class="ty">int?</span> | İşlem referansı<span class="en">Operation reference</span> |
| 5 | `WSREF`<span class="ty">int?</span> | İş istasyonu referansı<span class="en">Workstation reference</span> |
| 6 | `CAUSEREF`<span class="ty">int?</span> | Durma nedeni referansı<span class="en">Stop reason reference</span> |
| 7 | `STOPDATE`<span class="ty">datetime?</span> | Durma tarihi<span class="en">Stop date</span> |
| 8 | `STOPTIME`<span class="ty">int?</span> | Durma zamanı<span class="en">Stop time</span> |
| 9 | `STARTDATE`<span class="ty">datetime?</span> | Başlangıç tarihi<span class="en">Start date</span> |
| 10 | `STARTTIME`<span class="ty">int?</span> | Başlangıç zamanı<span class="en">Start time</span> |
| 11 | `STOPDURATION`<span class="ty">float?</span> | Durma süresi<span class="en">Stop duration</span> |
| 12 | `AFFECTSCOST`<span class="ty">smallint?</span> | Maliyeti etkiler<span class="en">Affects cost</span> |
| 13 | `AFFECTSPLAN`<span class="ty">smallint?</span> | Planı etkiler<span class="en">Affects plan</span> |
| 14 | `TRANSEXP`<span class="ty">varchar(51)?</span> | Hareket açıklaması<span class="en">Stop transaction description</span> |
| 15 | `LINENR`<span class="ty">smallint?</span> | Satır numarası<span class="en">Line number</span> |
| 16 | `WSPARTREF`<span class="ty">int?</span> | İş istasyonu parçalı referansı<span class="en">Workstation partial reference</span> |
| 17 | `ACTIVEPARTNUM`<span class="ty">smallint?</span> | Aktif parça sayısı<span class="en">Number of active item</span> |

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `PRODORDREF` | [PRODORD](LG_XXX_PRODORD.md) | `LOGICALREF` |  |
| `DISPLINEREF` | [DISPLINE](LG_XXX_DISPLINE.md) | `LOGICALREF` |  |
| `OPREF` | [OPERTION](LG_XXX_OPERTION.md) | `LOGICALREF` |  |
| `WSREF` | [WORKSTAT](LG_XXX_WORKSTAT.md) | `LOGICALREF` |  |
| `CAUSEREF` | [STOPCAUSE](LG_XXX_STOPCAUSE.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_STOPTRANS_I1 | evet | `LOGICALREF` |
| I021_STOPTRANS_I2 |  | `DISPLINEREF`, `CAUSEREF` |
