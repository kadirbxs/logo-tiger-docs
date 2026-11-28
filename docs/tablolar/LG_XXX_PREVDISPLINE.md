---
hide:
  - navigation
---

# PREVDISPLINE

<p class="lede">İş emri öncül ilişkileri<span class="en">Work order predecessor relations</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_PREVDISPLINE</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>9</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `PRODORDREF`<span class="ty">int?</span> | Üretim emri referansı<span class="en">Production order reference</span> |
| 3 | `DISPLINEREF`<span class="ty">int?</span> | İş emri referansı<span class="en">Work order reference</span> |
| 4 | `PREVLINEREF`<span class="ty">int?</span> | Önceki iş emri referansı<span class="en">Previous work order reference</span> |
| 5 | `OVERLAPPER`<span class="ty">float?</span> | Örtüşme oranı (%)<span class="en">Overlapping rate(%)</span> |
| 6 | `LINENR`<span class="ty">smallint?</span> | Satır numarası<span class="en">Line number</span> |
| 7 | `OVERLAPTYPE`<span class="ty">smallint?</span> | Örtüşme tipi<span class="en">Overlapping type</span> |
| 8 | `OVERLAPAMNT`<span class="ty">float?</span> | Örtüşme miktarı<span class="en">Overlapping quantity</span> |
| 9 | `OVERLAPMETHOD`<span class="ty">smallint?</span> |  |

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `PRODORDREF` | [PRODORD](LG_XXX_PRODORD.md) | `LOGICALREF` |  |
| `DISPLINEREF` | [DISPLINE](LG_XXX_DISPLINE.md) | `LOGICALREF` |  |
| `PREVLINEREF` | [DISPLINE](LG_XXX_DISPLINE.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_PREVDISPLINE_I1 | evet | `LOGICALREF` |
| I021_PREVDISPLINE_I2 |  | `DISPLINEREF`, `PREVLINEREF` |
| I021_PREVDISPLINE_I3 |  | `DISPLINEREF`, `LINENR` |
