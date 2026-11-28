---
hide:
  - navigation
---

# ROUTETRS

<p class="lede">Satış rotası satırları<span class="en">Sales route lines</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_ROUTETRS</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>4</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `ROUTEREF`<span class="ty">int?</span> | Rota referansı<span class="en">Route reference</span> |
| 3 | `LINENO_`<span class="ty">smallint?</span> | Rota satır numarası<span class="en">Route line number</span> |
| 4 | `CLIENTREF`<span class="ty">int?</span> | Cari hesap referansı<span class="en">Account receivable / payable reference</span> |

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `ROUTEREF` | [ROUTE](LG_XXX_ROUTE.md) | `LOGICALREF` |  |
| `CLIENTREF` | [CLCARD](LG_XXX_CLCARD.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_ROUTETRS_I1 | evet | `LOGICALREF` |
| I021_ROUTETRS_I2 | evet | `ROUTEREF`, `LINENO_` |
| I021_ROUTETRS_I3 | evet | `CLIENTREF`, `ROUTEREF` |
