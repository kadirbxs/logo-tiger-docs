---
hide:
  - navigation
---

# ITMWSDEF

<p class="lede">Malzeme iş istasyonu seviye bilgileri<span class="en">Item workstation level information</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_ITMWSDEF</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>9</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `ITEMREF`<span class="ty">int?</span> | Malzeme kartı referansı<span class="en">Item card reference</span> |
| 3 | `WSREF`<span class="ty">int?</span> | İş istasyonu referansı<span class="en">Workstation reference</span> |
| 4 | `MINLEVEL`<span class="ty">float?</span> | Asgari stok seviyesi<span class="en">Minimum inventory level</span> |
| 5 | `MAXLEVEL`<span class="ty">float?</span> | Azami stok seviyesi<span class="en">Maximum inventory level</span> |
| 6 | `SAFELEVEL`<span class="ty">float?</span> | Güvenlik stok seviyesi<span class="en">Safety inventory level</span> |
| 7 | `MINLEVELCTRL`<span class="ty">smallint?</span> | Asgari stok seviye kontrolü<span class="en">Minimum inventory level control</span> |
| 8 | `MAXLEVELCTRL`<span class="ty">smallint?</span> | Azami stok seviyesi kontrolü<span class="en">Maximum inventory level control</span> |
| 9 | `SAFELEVELCTRL`<span class="ty">smallint?</span> | Güvenlik stok seviyesi kontrolü<span class="en">Safety inventory level control</span> |

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `ITEMREF` | [ITEMS](LG_XXX_ITEMS.md) | `LOGICALREF` |  |
| `WSREF` | [WORKSTAT](LG_XXX_WORKSTAT.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_ITMWSDEF_I1 | evet | `LOGICALREF` |
| I021_ITMWSDEF_I2 |  | `ITEMREF`, `WSREF` |
