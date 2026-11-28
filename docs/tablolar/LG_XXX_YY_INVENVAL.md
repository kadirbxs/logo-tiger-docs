---
hide:
  - navigation
---

# INVENVAL

<p class="lede">Envanter değerleme fişleri<span class="en">Inventory valuation slips</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_INVENVAL</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>21</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `FICHENO`<span class="ty">varchar(17)?</span> | Fiş numarası<span class="en">Voucher number</span> |
| 3 | `CALCDATE`<span class="ty">datetime?</span> | Hesaplama tarihi<span class="en">Calculation date</span> |
| 4 | `BRANCH`<span class="ty">smallint?</span> | İşyeri numarası<span class="en">Division (branch) number</span> |
| 5 | `DEPARTMENT`<span class="ty">smallint?</span> | Bölüm numarası<span class="en">Department number</span> |
| 6 | `COSTMETHOD`<span class="ty">smallint?</span> | Maliyetlendirme yöntemi<span class="en">Costing method</span> |
| 7 | `VALUEDEC`<span class="ty">float?</span> |  |
| 8 | `VALUEINC`<span class="ty">float?</span> |  |
| 9 | `DEBITACCREF`<span class="ty">int?</span> |  |
| 10 | `CREDITACCREF`<span class="ty">int?</span> |  |
| 11 | `CROSSACCREF`<span class="ty">int?</span> |  |
| 12 | `CAPIBLOCK_CREATEDBY`<span class="ty">smallint?</span> | Kaydı oluşturan kullanıcı<span class="en">User who created the record</span> |
| 13 | `CAPIBLOCK_CREADEDDATE`<span class="ty">datetime?</span> | Oluşturma tarihi<span class="en">Creation date</span> |
| 14 | `CAPIBLOCK_CREATEDHOUR`<span class="ty">smallint?</span> | Oluşturma saati<span class="en">Creation hour</span> |
| 15 | `CAPIBLOCK_CREATEDMIN`<span class="ty">smallint?</span> | Oluşturma dakikası<span class="en">Creation minute</span> |
| 16 | `CAPIBLOCK_CREATEDSEC`<span class="ty">smallint?</span> | Oluşturma saniyesi<span class="en">Creation second</span> |
| 17 | `CAPIBLOCK_MODIFIEDBY`<span class="ty">smallint?</span> | Kaydı son değiştiren kullanıcı<span class="en">User who last modified the record</span> |
| 18 | `CAPIBLOCK_MODIFIEDDATE`<span class="ty">datetime?</span> | Son değişiklik tarihi<span class="en">Last modification date</span> |
| 19 | `CAPIBLOCK_MODIFIEDHOUR`<span class="ty">smallint?</span> | Son değişiklik saati<span class="en">Last modification hour</span> |
| 20 | `CAPIBLOCK_MODIFIEDMIN`<span class="ty">smallint?</span> | Son değişiklik dakikası<span class="en">Last modification minute</span> |
| 21 | `CAPIBLOCK_MODIFIEDSEC`<span class="ty">smallint?</span> | Son değişiklik saniyesi<span class="en">Last modification second</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_INVENVAL_I1 | evet | `LOGICALREF` |
| I021_06_INVENVAL_I2 | evet | `FICHENO` |
| I021_06_INVENVAL_I3 |  | `CALCDATE` |
| I021_06_INVENVAL_I4 |  | `BRANCH` |
