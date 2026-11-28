---
hide:
  - navigation
---

# TOOLREQ

<p class="lede">Operasyon araç gereç gereksinimleri<span class="en">Operation tool requirements</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_TOOLREQ</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>9</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `OPREQREF`<span class="ty">int?</span> | Operasyon ihtiyacı referansı<span class="en">Operation requirement reference</span> |
| 3 | `LINENO_`<span class="ty">int?</span> | Satır numarası<span class="en">Line number</span> |
| 4 | `TOOLREF`<span class="ty">int?</span> | Araç referansı<span class="en">Tool reference</span> |
| 5 | `AMOUNT`<span class="ty">float?</span> | Miktar<span class="en">Quantity</span> |
| 6 | `UOMREF`<span class="ty">int?</span> | Birim referansı<span class="en">Unit reference</span> |
| 7 | `OPERATIONREF`<span class="ty">int?</span> | İşlem referansı<span class="en">Operation reference</span> |
| 8 | `TOOLTYPE`<span class="ty">smallint?</span> |  |
| 9 | `REVREF`<span class="ty">int?</span> | Ürün reçetesi revizyonu referansı<span class="en">Bill of materials revision reference</span> |

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `OPREQREF` | [OPRTREQ](LG_XXX_OPRTREQ.md) | `LOGICALREF` |  |
| `TOOLREF` | [ITEMS](LG_XXX_ITEMS.md) | `LOGICALREF` |  |
| `UOMREF` | [UNITSETL](LG_XXX_UNITSETL.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_TOOLREQ_I1 | evet | `LOGICALREF` |
| I021_TOOLREQ_I2 | evet | `OPREQREF`, `LINENO_`, `TOOLTYPE`, `REVREF`, `TOOLREF` |
