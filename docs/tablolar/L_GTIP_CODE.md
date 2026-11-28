---
hide:
  - navigation
---

# L_GTIP_CODE

<p class="lede">GTİP kodları<span class="en">Customs tariff (GTIP) codes</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>L_GTIP_CODE</dd></div>
<div><dt>Kapsam</dt><dd>Sistem</dd></div>
<div><dt>Alan</dt><dd>10</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `CODE`<span class="ty">varchar(25)?</span> | Kod<span class="en">Code</span> |
| 3 | `LEVEL_`<span class="ty">smallint?</span> | Seviye<span class="en">Level</span> |
| 4 | `CODEEMPTY`<span class="ty">smallint?</span> |  |
| 5 | `SELECTABLE`<span class="ty">smallint?</span> | Seçilebilir<span class="en">Selectable</span> |
| 6 | `TAXRATE1`<span class="ty">float?</span> | Vergi oranı 1<span class="en">Tax rate 1</span> |
| 7 | `TAXRATE2`<span class="ty">float?</span> | Vergi oranı 2<span class="en">Tax rate 2</span> |
| 8 | `TAXRATE3`<span class="ty">float?</span> | Vergi oranı 3<span class="en">Tax rate 3</span> |
| 9 | `TAXRATE4`<span class="ty">float?</span> | Vergi oranı 4<span class="en">Tax rate 4</span> |
| 10 | `TAXRATE5`<span class="ty">float?</span> | Vergi oranı 5<span class="en">Tax rate 5</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| GTIP_CODE_I1 | evet | `LOGICALREF` |
| GTIP_CODE_I2 | evet | `CODE` |
| GTIP_CODE_I3 |  | `LEVEL_` |
