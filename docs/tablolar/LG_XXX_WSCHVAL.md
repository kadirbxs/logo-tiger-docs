---
hide:
  - navigation
---

# WSCHVAL

<p class="lede">İş istasyonu özellik değerleri<span class="en">Workstation characteristic values</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_WSCHVAL</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>7</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `CHARCODEREF`<span class="ty">int?</span> | Özellik kodu referansı<span class="en">Characteristic code reference</span> |
| 3 | `VALNO`<span class="ty">int?</span> | Değer numarası<span class="en">Value number</span> |
| 4 | `CODE`<span class="ty">varchar(25)?</span> | Değer kodu<span class="en">Value code</span> |
| 5 | `NAME`<span class="ty">varchar(51)?</span> | Değer açıklaması<span class="en">Value description</span> |
| 6 | `NAME2`<span class="ty">varchar(201)?</span> |  |
| 7 | `PAYERID`<span class="ty">varchar(37)?</span> |  |

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `CHARCODEREF` | [WSCHCODE](LG_XXX_WSCHCODE.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_WSCHVAL_I1 | evet | `LOGICALREF` |
| I021_WSCHVAL_I2 |  | `CHARCODEREF`, `VALNO` |
| I021_WSCHVAL_I3 | evet | `CHARCODEREF`, `CODE` |
| I021_WSCHVAL_I4 |  | `CHARCODEREF`, `NAME` |
