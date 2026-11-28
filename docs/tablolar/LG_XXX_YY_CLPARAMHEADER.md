---
hide:
  - navigation
---

# CLPARAMHEADER

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_CLPARAMHEADER</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>22</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `CLLOGOID`<span class="ty">varchar(25)?</span> |  |
| 3 | `ISDEFAULT`<span class="ty">smallint?</span> | Varsayılan<span class="en">Default</span> |
| 4 | `INACTIVE`<span class="ty">smallint?</span> | Pasif<span class="en">Inactive</span> |
| 5 | `GROUPED`<span class="ty">smallint?</span> |  |
| 6 | `GROUPTYPE`<span class="ty">smallint?</span> |  |
| 7 | `BCINITIALIZED`<span class="ty">smallint?</span> |  |
| 8 | `BCBARCODETYPE`<span class="ty">smallint?</span> | Barkod türü<span class="en">Barcode type</span> |
| 9 | `BCCODE128SUBSET`<span class="ty">smallint?</span> | Code 128 alt kümesi<span class="en">Code 128 subset</span> |
| 10 | `BCROTATION`<span class="ty">smallint?</span> | Barkod döndürme açısı<span class="en">Barcode rotation</span> |
| 11 | `BCSHOWCODE`<span class="ty">smallint?</span> | Barkod metni gösterilir<span class="en">Show barcode text</span> |
| 12 | `BCBARWIDTH`<span class="ty">smallint?</span> | Barkod çubuk genişliği<span class="en">Barcode bar width</span> |
| 13 | `BCBACKCOLOR`<span class="ty">int?</span> | Barkod arka plan rengi<span class="en">Barcode background color</span> |
| 14 | `BCBARCOLOR`<span class="ty">int?</span> | Barkod çubuk rengi<span class="en">Barcode bar color</span> |
| 15 | `BCFONTCOLOR`<span class="ty">int?</span> | Barkod yazı rengi<span class="en">Barcode font color</span> |
| 16 | `CARDTYPE`<span class="ty">smallint?</span> |  |
| 17 | `BCINITIALIZEDEA`<span class="ty">smallint?</span> |  |
| 18 | `BCINITIALIZEDDE`<span class="ty">smallint?</span> |  |
| 19 | `BCINITIALIZEDQR`<span class="ty">smallint?</span> |  |
| 20 | `BCINITIALIZEDQRMM`<span class="ty">smallint?</span> |  |
| 21 | `BCINITIALIZEDQREI`<span class="ty">smallint?</span> |  |
| 22 | `BCINITIALIZEDQREA`<span class="ty">smallint?</span> |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_CLPARAMHEADER_I1 | evet | `LOGICALREF` |
| I021_06_CLPARAMHEADER_I2 | evet | `CLLOGOID`, `GROUPED` |
| I021_06_CLPARAMHEADER_I3 |  | `ISDEFAULT` |
