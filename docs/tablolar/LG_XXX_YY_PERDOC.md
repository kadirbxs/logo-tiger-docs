---
hide:
  - navigation
---

# PERDOC

<p class="lede">Dönem düzeyi ekli veriler (resim, metin)<span class="en">Period-level attached data (images, texts)</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_PERDOC</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>6</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `INFOTYP`<span class="ty">smallint?</span> | İlişkili kayıt türü<span class="en">Related record type</span> |
| 3 | `INFOREF`<span class="ty">int?</span> | İlişkili kayıt referansı<span class="en">Related record reference</span> |
| 4 | `DOCTYP`<span class="ty">int?</span> | Belge türü<span class="en">Document type</span> |
| 5 | `DOCNR`<span class="ty">int?</span> | Belge numarası<span class="en">Document number</span> |
| 6 | `LDATA`<span class="ty">image?</span> | İkili veri içeriği<span class="en">Binary data content</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_PERDOC_I1 |  | `INFOTYP`, `INFOREF`, `DOCTYP`, `DOCNR` |
| I021_06_PERDOC_I2 | evet | `LREF` |
