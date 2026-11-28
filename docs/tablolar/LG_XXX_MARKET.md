---
hide:
  - navigation
---

# MARKET

<p class="lede">Malzeme market bilgileri (terazi, reyon)<span class="en">Item retail information (scales, departments)</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_MARKET</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>10</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `ITEMREF`<span class="ty">int?</span> | Malzeme referansı<span class="en">Item reference</span> |
| 3 | `SCALES`<span class="ty">smallint?</span> |  |
| 4 | `SCALENR`<span class="ty">smallint?</span> |  |
| 5 | `KDVDEPNR`<span class="ty">smallint?</span> |  |
| 6 | `REYONCODE`<span class="ty">varchar(17)?</span> | Reyon kodu<span class="en">Shelf section code</span> |
| 7 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 8 | `ORGLOGICALREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 9 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 10 | `SUBSGOODCODE`<span class="ty">varchar(17)?</span> |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_MARKET_I1 | evet | `LOGICALREF` |
| I021_MARKET_I2 | evet | `ITEMREF` |
