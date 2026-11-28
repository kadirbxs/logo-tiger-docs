---
hide:
  - navigation
---

# PTSNOTICE

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_PTSNOTICE</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>20</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `DOCNUMBER`<span class="ty">varchar(17)?</span> | Belge numarası<span class="en">Document number</span> |
| 3 | `DOCDATE`<span class="ty">datetime?</span> | Belge tarihi<span class="en">Document date</span> |
| 4 | `GTIN`<span class="ty">varchar(101)?</span> | GTIN (küresel ticari ürün numarası)<span class="en">GTIN (global trade item number)</span> |
| 5 | `LOTNUMBER`<span class="ty">varchar(101)?</span> | Lot numarası<span class="en">Lot number</span> |
| 6 | `EXPIRATIONDATE`<span class="ty">datetime?</span> | Son kullanma tarihi<span class="en">Expiry date</span> |
| 7 | `SERIALNUMBER`<span class="ty">varchar(101)?</span> | Seri numarası<span class="en">Serial number</span> |
| 8 | `PRODUCTIONDATE`<span class="ty">datetime?</span> | Üretim tarihi<span class="en">Production date</span> |
| 9 | `CAPIBLOCK_CREATEDBY`<span class="ty">smallint?</span> | Kaydı oluşturan kullanıcı<span class="en">User who created the record</span> |
| 10 | `CAPIBLOCK_CREADEDDATE`<span class="ty">datetime?</span> | Oluşturma tarihi<span class="en">Creation date</span> |
| 11 | `CAPIBLOCK_CREATEDHOUR`<span class="ty">smallint?</span> | Oluşturma saati<span class="en">Creation hour</span> |
| 12 | `CAPIBLOCK_CREATEDMIN`<span class="ty">smallint?</span> | Oluşturma dakikası<span class="en">Creation minute</span> |
| 13 | `CAPIBLOCK_CREATEDSEC`<span class="ty">smallint?</span> | Oluşturma saniyesi<span class="en">Creation second</span> |
| 14 | `CAPIBLOCK_MODIFIEDBY`<span class="ty">smallint?</span> | Kaydı son değiştiren kullanıcı<span class="en">User who last modified the record</span> |
| 15 | `CAPIBLOCK_MODIFIEDDATE`<span class="ty">datetime?</span> | Son değişiklik tarihi<span class="en">Last modification date</span> |
| 16 | `CAPIBLOCK_MODIFIEDHOUR`<span class="ty">smallint?</span> | Son değişiklik saati<span class="en">Last modification hour</span> |
| 17 | `CAPIBLOCK_MODIFIEDMIN`<span class="ty">smallint?</span> | Son değişiklik dakikası<span class="en">Last modification minute</span> |
| 18 | `CAPIBLOCK_MODIFIEDSEC`<span class="ty">smallint?</span> | Son değişiklik saniyesi<span class="en">Last modification second</span> |
| 19 | `STOCKREF`<span class="ty">int?</span> | Malzeme referansı<span class="en">Item reference</span> |
| 20 | `READFLAG`<span class="ty">smallint?</span> | Okundu<span class="en">Read</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_PTSNOTICE_I1 | evet | `LOGICALREF` |
