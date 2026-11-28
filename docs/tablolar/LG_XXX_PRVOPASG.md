---
hide:
  - navigation
---

# PRVOPASG

<p class="lede">Rota satırı operasyon öncül ilişkileri<span class="en">Routing line operation predecessor relations</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_PRVOPASG</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>9</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `ROUTINGREF`<span class="ty">int?</span> | Üretim rotası referansı<span class="en">Production route reference</span> |
| 3 | `ROUTLINEREF`<span class="ty">int?</span> | Rota satır referansı<span class="en">Route line reference</span> |
| 4 | `LINEOPREF`<span class="ty">int?</span> | Satır işlem referansı<span class="en">Line operation reference</span> |
| 5 | `PREVOPREF`<span class="ty">int?</span> | Önceki operasyon referansı<span class="en">Previous operation reference</span> |
| 6 | `OVERLAPPER`<span class="ty">float?</span> | Örtüşme oranı<span class="en">Overlapping rate</span> |
| 7 | `OVERLAPTYPE`<span class="ty">smallint?</span> | Örtüşme tipi<span class="en">Overlapping type</span> |
| 8 | `OVERLAPAMNT`<span class="ty">float?</span> | Örtüşme miktarı<span class="en">Overlapping quantity</span> |
| 9 | `OVERLAPMETHOD`<span class="ty">smallint?</span> |  |

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `ROUTINGREF` | [ROUTING](LG_XXX_ROUTING.md) | `LOGICALREF` |  |
| `ROUTLINEREF` | [RTNGLINE](LG_XXX_RTNGLINE.md) | `LOGICALREF` |  |
| `LINEOPREF` | [OPERTION](LG_XXX_OPERTION.md) | `LOGICALREF` |  |
| `PREVOPREF` | [OPERTION](LG_XXX_OPERTION.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_PRVOPASG_I1 | evet | `LOGICALREF` |
| I021_PRVOPASG_I2 |  | `ROUTINGREF`, `PREVOPREF` |
| I021_PRVOPASG_I3 |  | `ROUTLINEREF`, `PREVOPREF` |
| I021_PRVOPASG_I4 | evet | `PREVOPREF`, `ROUTLINEREF` |
