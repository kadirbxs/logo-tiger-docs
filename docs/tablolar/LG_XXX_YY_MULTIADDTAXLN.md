---
hide:
  - navigation
---

# MULTIADDTAXLN

<p class="lede">Fiş satırı çoklu ek vergi satırları<span class="en">Multiple additional tax lines per document line</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_MULTIADDTAXLN</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>27</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `FICHETYPE`<span class="ty">smallint?</span> | Fiş türü<span class="en">Voucher type</span> |
| 3 | `FICHEREF`<span class="ty">int?</span> | Fiş referansı<span class="en">Voucher reference</span> |
| 4 | `LINEREF`<span class="ty">int?</span> |  |
| 5 | `ADDTAXREF`<span class="ty">int?</span> | Ek vergi referansı<span class="en">Additional tax reference</span> |
| 6 | `ADDTAXAMOUNT`<span class="ty">float?</span> | Ek vergi tutarı<span class="en">Additional tax amount</span> |
| 7 | `ADDTAXVATMATRAH`<span class="ty">float?</span> | Ek vergi KDV matrahı<span class="en">Additional tax VAT base</span> |
| 8 | `ADDTAXAMNTISUPD`<span class="ty">smallint?</span> | Ek vergi tutarı elle değiştirildi<span class="en">Additional tax amount manually edited</span> |
| 9 | `VATMATRAH`<span class="ty">float?</span> | KDV matrahı<span class="en">VAT base amount</span> |
| 10 | `ADDTAXRATE`<span class="ty">float?</span> | Ek vergi oranı<span class="en">Additional tax rate</span> |
| 11 | `ADDTAXCONVFACT`<span class="ty">float?</span> | Ek vergi çevrim katsayısı<span class="en">Additional tax conversion factor</span> |
| 12 | `ADDTAXDISCAMOUNT`<span class="ty">float?</span> | Ek vergi indirim tutarı<span class="en">Additional tax discount amount</span> |
| 13 | `EXADDTAXAMNT`<span class="ty">float?</span> |  |
| 14 | `EXADDTAXRATE`<span class="ty">float?</span> |  |
| 15 | `EXADDTAXCONVF`<span class="ty">float?</span> |  |
| 16 | `ADDTAXACCREF`<span class="ty">int?</span> | Ek vergi muhasebe hesabı referansı<span class="en">Additional tax GL account reference</span> |
| 17 | `ADDTAXCENTERREF`<span class="ty">int?</span> | Ek vergi masraf merkezi referansı<span class="en">Additional tax cost center reference</span> |
| 18 | `EXADDTAXAREF`<span class="ty">int?</span> |  |
| 19 | `EXADDTAXCREF`<span class="ty">int?</span> |  |
| 20 | `OTHRADDTAXAREF`<span class="ty">int?</span> |  |
| 21 | `OTHRADDTAXCREF`<span class="ty">int?</span> |  |
| 22 | `ADDTAXAMOUNTX`<span class="ty">float?</span> |  |
| 23 | `ADDTAXVATMATRAHX`<span class="ty">float?</span> |  |
| 24 | `ADDTAXCONVFACTX`<span class="ty">float?</span> |  |
| 25 | `ADDTAXDISCAMOUNTX`<span class="ty">float?</span> |  |
| 26 | `EXADDTAXAMNTX`<span class="ty">float?</span> |  |
| 27 | `EXADDTAXCONVFX`<span class="ty">float?</span> |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_MULTIADDTAXLN_I1 | evet | `LOGICALREF` |
