---
hide:
  - navigation
---

# L_TRADGRP

<p class="lede">Ticari işlem grupları<span class="en">Trading groups</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>L_TRADGRP</dd></div>
<div><dt>Kapsam</dt><dd>Sistem</dd></div>
<div><dt>Alan</dt><dd>6</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `GCODE`<span class="ty">varchar(17)?</span> | Ticari işlem grubu kodu<span class="en">Trading group code</span> |
| 3 | `GDEF`<span class="ty">varchar(51)?</span> | Ticari işlem grubu açıklaması<span class="en">Trading group description</span> |
| 4 | `GATTRIB`<span class="ty">int?</span> |  |
| 5 | `TRDGRPTYPE`<span class="ty">smallint?</span> |  |
| 6 | `ACTIVE`<span class="ty">smallint?</span> | Kullanım durumu<span class="en">Usage status</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| TRADGRP_I1 | evet | `LOGICALREF` |
| TRADGRP_I2 | evet | `GCODE` |
