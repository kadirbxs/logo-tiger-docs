---
hide:
  - navigation
---

# ORDLINEEXCH

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_ORDLINEEXCH</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>22</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `TRANSREF`<span class="ty">int?</span> |  |
| 3 | `PRICEX`<span class="ty">float?</span> |  |
| 4 | `TOTALX`<span class="ty">float?</span> |  |
| 5 | `DISTCOSTX`<span class="ty">float?</span> |  |
| 6 | `DISTDISCX`<span class="ty">float?</span> |  |
| 7 | `DISTEXPX`<span class="ty">float?</span> |  |
| 8 | `DISTPROMX`<span class="ty">float?</span> |  |
| 9 | `VATAMNTX`<span class="ty">float?</span> |  |
| 10 | `VATMATRAHX`<span class="ty">float?</span> |  |
| 11 | `LINENETX`<span class="ty">float?</span> |  |
| 12 | `DISTADDEXPX`<span class="ty">float?</span> |  |
| 13 | `NETDISCAMNTX`<span class="ty">float?</span> |  |
| 14 | `VATCALCDIFFX`<span class="ty">float?</span> |  |
| 15 | `EUVATAMOUNTX`<span class="ty">float?</span> |  |
| 16 | `ADDTAXAMOUNTX`<span class="ty">float?</span> |  |
| 17 | `ADDTAXCONVFACTX`<span class="ty">float?</span> |  |
| 18 | `ADDTAXDISCAMOUNTX`<span class="ty">float?</span> |  |
| 19 | `EXADDTAXAMNTX`<span class="ty">float?</span> |  |
| 20 | `EXADDTAXCONVFX`<span class="ty">float?</span> |  |
| 21 | `ADDTAXVATMATRAHX`<span class="ty">float?</span> |  |
| 22 | `DISTEXPVATX`<span class="ty">float?</span> |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_ORDLINEEXCH_I1 | evet | `LOGICALREF` |
| I021_06_ORDLINEEXCH_I2 | evet | `TRANSREF` |
