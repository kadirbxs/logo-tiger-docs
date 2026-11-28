---
hide:
  - navigation
---

# EINVOICELOG

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_EINVOICELOG</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>23</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `INVFCNO`<span class="ty">varchar(33)?</span> | Fatura numarası<span class="en">Invoice number</span> |
| 3 | `INVFCDATE`<span class="ty">datetime?</span> | Fatura tarihi<span class="en">Invoice date</span> |
| 4 | `STFCNO`<span class="ty">varchar(33)?</span> |  |
| 5 | `STFCDATE`<span class="ty">datetime?</span> |  |
| 6 | `STFCNOIN`<span class="ty">varchar(17)?</span> |  |
| 7 | `STFCREF`<span class="ty">int?</span> | Malzeme fişi referansı<span class="en">Item slip reference</span> |
| 8 | `ITEMCODE`<span class="ty">varchar(25)?</span> |  |
| 9 | `UOMCODE`<span class="ty">varchar(11)?</span> | Birim kodu<span class="en">Unit code</span> |
| 10 | `AMOUNT`<span class="ty">float?</span> |  |
| 11 | `ITEMREF`<span class="ty">int?</span> | Malzeme referansı<span class="en">Item reference</span> |
| 12 | `UOMREF`<span class="ty">int?</span> | Birim referansı<span class="en">Unit reference</span> |
| 13 | `ERRORTYP`<span class="ty">smallint?</span> | Hata türü<span class="en">Error type</span> |
| 14 | `CAPIBLOCK_CREATEDBY`<span class="ty">smallint?</span> | Kaydı oluşturan kullanıcı<span class="en">User who created the record</span> |
| 15 | `CAPIBLOCK_CREADEDDATE`<span class="ty">datetime?</span> | Oluşturma tarihi<span class="en">Creation date</span> |
| 16 | `CAPIBLOCK_CREATEDHOUR`<span class="ty">smallint?</span> | Oluşturma saati<span class="en">Creation hour</span> |
| 17 | `CAPIBLOCK_CREATEDMIN`<span class="ty">smallint?</span> | Oluşturma dakikası<span class="en">Creation minute</span> |
| 18 | `CAPIBLOCK_CREATEDSEC`<span class="ty">smallint?</span> | Oluşturma saniyesi<span class="en">Creation second</span> |
| 19 | `CAPIBLOCK_MODIFIEDBY`<span class="ty">smallint?</span> | Kaydı son değiştiren kullanıcı<span class="en">User who last modified the record</span> |
| 20 | `CAPIBLOCK_MODIFIEDDATE`<span class="ty">datetime?</span> | Son değişiklik tarihi<span class="en">Last modification date</span> |
| 21 | `CAPIBLOCK_MODIFIEDHOUR`<span class="ty">smallint?</span> | Son değişiklik saati<span class="en">Last modification hour</span> |
| 22 | `CAPIBLOCK_MODIFIEDMIN`<span class="ty">smallint?</span> | Son değişiklik dakikası<span class="en">Last modification minute</span> |
| 23 | `CAPIBLOCK_MODIFIEDSEC`<span class="ty">smallint?</span> | Son değişiklik saniyesi<span class="en">Last modification second</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_EINVOICELOG_I1 | evet | `LOGICALREF` |
| I021_06_EINVOICELOG_I2 |  | `INVFCNO` |
| I021_06_EINVOICELOG_I3 |  | `ITEMCODE` |
