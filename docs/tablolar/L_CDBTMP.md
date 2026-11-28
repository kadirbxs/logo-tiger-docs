---
hide:
  - navigation
---

# L_CDBTMP

<dl class="facts">
<div><dt>Tam ad</dt><dd>L_CDBTMP</dd></div>
<div><dt>Kapsam</dt><dd>Sistem</dd></div>
<div><dt>Alan</dt><dd>6</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `MODULE_`<span class="ty">int?</span> | Modül numarası<span class="en">Module number</span> |
| 3 | `INFOTYPE`<span class="ty">smallint?</span> |  |
| 4 | `OBJID`<span class="ty">int?</span> | Nesne numarası<span class="en">Object ID</span> |
| 5 | `INSTID`<span class="ty">int?</span> |  |
| 6 | `LDATA`<span class="ty">image?</span> | İkili veri içeriği<span class="en">Binary data content</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| CDBTMP_I1 | evet | `MODULE_`, `INFOTYPE`, `OBJID`, `INSTID` |
| CDBTMP_I2 | evet | `LREF` |
