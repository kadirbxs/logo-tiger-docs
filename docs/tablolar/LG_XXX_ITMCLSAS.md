---
hide:
  - navigation
---

# ITMCLSAS

<p class="lede">Malzeme sınıfı - malzeme atamaları<span class="en">Item class assignments</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_ITMCLSAS</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>7</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `PARENTREF`<span class="ty">int?</span> | Üst malzeme sınıfı referansı<span class="en">Parent item class card reference</span> |
| 3 | `CHILDREF`<span class="ty">int?</span> | Alt malzeme / malzeme sınıfı kart referansı<span class="en">Child item / item class card reference</span> |
| 4 | `UPLEVEL`<span class="ty">smallint?</span> | Atama (bağlantı) seviyesi<span class="en">Assignment level</span> |
| 5 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 6 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 7 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `CHILDREF` | [ITEMS](LG_XXX_ITEMS.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_ITMCLSAS_I1 | evet | `LOGICALREF` |
| I021_ITMCLSAS_I2 | evet | `UPLEVEL`, `PARENTREF`, `CHILDREF` |
| I021_ITMCLSAS_I3 | evet | `CHILDREF`, `UPLEVEL`, `PARENTREF` |
| I021_ITMCLSAS_I4 | evet | `PARENTREF`, `CHILDREF`, `UPLEVEL` |
| I021_ITMCLSAS_I5 | evet | `PARENTREF`, `UPLEVEL`, `CHILDREF` |
