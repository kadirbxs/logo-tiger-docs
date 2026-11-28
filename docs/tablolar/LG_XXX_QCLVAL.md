---
hide:
  - navigation
---

# QCLVAL

<p class="lede">Kalite kontrol değerleri<span class="en">Quality control values</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_QCLVAL</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>8</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `CODE`<span class="ty">varchar(25)?</span> | Kalite kontrol değeri kodu<span class="en">Inspection value code</span> |
| 3 | `NAME`<span class="ty">varchar(101)?</span> | Kalite kontrol değeri açıklaması<span class="en">Inspection value description</span> |
| 4 | `SETREF`<span class="ty">int?</span> | Kalite kontrol seti referansı<span class="en">Inspection set reference</span> |
| 5 | `LINEREF`<span class="ty">int?</span> | Kalite kontrol satırı referansı<span class="en">Inspection line reference</span> |
| 6 | `TARGETFLAG`<span class="ty">smallint?</span> | Hedef işareti<span class="en">Target flag</span> |
| 7 | `TEXTINC`<span class="ty">smallint?</span> | Ek açıklama (metin) var<span class="en">Has attached text</span> |
| 8 | `LINENO_`<span class="ty">smallint?</span> | Satır numarası<span class="en">Line number</span> |

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `SETREF` | [QCSET](LG_XXX_QCSET.md) | `LOGICALREF` |  |
| `LINEREF` | [QCSLINE](LG_XXX_QCSLINE.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_QCLVAL_I1 | evet | `LOGICALREF` |
| I021_QCLVAL_I2 |  | `CODE` |
| I021_QCLVAL_I3 |  | `NAME` |
| I021_QCLVAL_I4 |  | `LINEREF`, `TARGETFLAG`, `LINENO_` |
| I021_QCLVAL_I5 |  | `SETREF`, `TARGETFLAG`, `LINENO_` |
| I021_QCLVAL_I6 |  | `SETREF`, `LINEREF`, `TARGETFLAG`, `LINENO_` |
| I021_QCLVAL_I7 |  | `SETREF`, `LINEREF`, `CODE` |
