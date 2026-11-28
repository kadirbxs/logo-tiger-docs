---
hide:
  - navigation
---

# INVDEF

<p class="lede">Malzeme ambar bilgileri<span class="en">Item warehouse information</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_INVDEF</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>16</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `INVENNO`<span class="ty">smallint?</span> | Ambar numarası<span class="en">Warehouse number</span> |
| 3 | `ITEMREF`<span class="ty">int?</span> | Malzeme kartı referansı<span class="en">Item card reference</span> |
| 4 | `MINLEVEL`<span class="ty">float?</span> | Asgari stok seviyesi<span class="en">Minimum inventory level</span> |
| 5 | `MAXLEVEL`<span class="ty">float?</span> | Azami stok seviyesi<span class="en">Maximum inventory level</span> |
| 6 | `SAFELEVEL`<span class="ty">float?</span> | Güvenlik stok seviyesi<span class="en">Safety inventory level</span> |
| 7 | `LOCATIONREF`<span class="ty">int?</span> | Öndeğer stok yeri referansı<span class="en">Default location reference</span> |
| 8 | `PERCLOSEDATE`<span class="ty">datetime?</span> | Periyot kapanış tarihi<span class="en">Period closing date</span> |
| 9 | `ABCCODE`<span class="ty">smallint?</span> | ABC kodu<span class="en">ABC code</span> |
| 10 | `MINLEVELCTRL`<span class="ty">smallint?</span> | Asgari stok seviye kontrolü<span class="en">Minimum inventory level control</span> |
| 11 | `MAXLEVELCTRL`<span class="ty">smallint?</span> | Azami stok seviyesi kontrolü<span class="en">Maximum inventory level control</span> |
| 12 | `SAFELEVELCTRL`<span class="ty">smallint?</span> | Güvenlik stok seviyesi kontrolü<span class="en">Safety inventory level control</span> |
| 13 | `NEGLEVELCTRL`<span class="ty">smallint?</span> | Negatif seviye kontrolü<span class="en">Negative inventory level control</span> |
| 14 | `IOCTRL`<span class="ty">smallint?</span> | Giriş / çıkış kontrolü<span class="en">Input / output control</span> |
| 15 | `VARIANTREF`<span class="ty">int?</span> | Varyant referansı<span class="en">Variant reference</span> |
| 16 | `OUTCTRL`<span class="ty">smallint?</span> |  |

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `ITEMREF` | [ITEMS](LG_XXX_ITEMS.md) | `LOGICALREF` |  |
| `LOCATIONREF` | [LOCATION](LG_XXX_LOCATION.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_INVDEF_I1 | evet | `LOGICALREF` |
| I021_INVDEF_I2 | evet | `ITEMREF`, `VARIANTREF`, `INVENNO` |
| I021_INVDEF_I3 |  | `ITEMREF`, `PERCLOSEDATE` |
