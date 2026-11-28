---
hide:
  - navigation
---

# FATRANS

<p class="lede">Demirbaş zimmet hareketleri<span class="en">Fixed asset assignment (custody) transactions</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_FATRANS</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>41</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `PERREF`<span class="ty">int?</span> |  |
| 3 | `EMPGRPREF`<span class="ty">int?</span> |  |
| 4 | `FAREF`<span class="ty">int?</span> | Sabit kıymet kaydı referansı<span class="en">Fixed asset record reference</span> |
| 5 | `TRCODE`<span class="ty">smallint?</span> |  |
| 6 | `FICHENO`<span class="ty">varchar(17)?</span> | Fiş numarası<span class="en">Voucher number</span> |
| 7 | `DOCODE`<span class="ty">varchar(33)?</span> | Belge numarası<span class="en">Document number</span> |
| 8 | `SPECODE`<span class="ty">varchar(17)?</span> | Özel kod<span class="en">Special code</span> |
| 9 | `CYPHCODE`<span class="ty">varchar(17)?</span> | Yetki kodu<span class="en">Authorization code</span> |
| 10 | `BRANCH`<span class="ty">smallint?</span> | İşyeri numarası<span class="en">Division (branch) number</span> |
| 11 | `FACTORY`<span class="ty">smallint?</span> | Fabrika numarası<span class="en">Factory number</span> |
| 12 | `DEPARTMENT`<span class="ty">smallint?</span> | Bölüm numarası<span class="en">Department number</span> |
| 13 | `WAREHOUSE`<span class="ty">smallint?</span> | Ambar numarası<span class="en">Warehouse number</span> |
| 14 | `FADEPARTMENT`<span class="ty">varchar(17)?</span> |  |
| 15 | `AMOUNT`<span class="ty">float?</span> |  |
| 16 | `DATE_`<span class="ty">datetime?</span> | Tarih<span class="en">Date</span> |
| 17 | `LASTTRANDATE`<span class="ty">datetime?</span> |  |
| 18 | `HAVEDATE`<span class="ty">datetime?</span> |  |
| 19 | `PLNDUEDATE`<span class="ty">datetime?</span> |  |
| 20 | `DUEDATE`<span class="ty">datetime?</span> | Vade tarihi<span class="en">Due date</span> |
| 21 | `FASTATUS`<span class="ty">smallint?</span> |  |
| 22 | `EXP`<span class="ty">varchar(81)?</span> | Açıklama<span class="en">Explanation</span> |
| 23 | `ISEMPGRP`<span class="ty">smallint?</span> |  |
| 24 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 25 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 26 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 27 | `CAPIBLOCK_CREATEDBY`<span class="ty">smallint?</span> | Kaydı oluşturan kullanıcı<span class="en">User who created the record</span> |
| 28 | `CAPIBLOCK_CREADEDDATE`<span class="ty">datetime?</span> | Oluşturma tarihi<span class="en">Creation date</span> |
| 29 | `CAPIBLOCK_CREATEDHOUR`<span class="ty">smallint?</span> | Oluşturma saati<span class="en">Creation hour</span> |
| 30 | `CAPIBLOCK_CREATEDMIN`<span class="ty">smallint?</span> | Oluşturma dakikası<span class="en">Creation minute</span> |
| 31 | `CAPIBLOCK_CREATEDSEC`<span class="ty">smallint?</span> | Oluşturma saniyesi<span class="en">Creation second</span> |
| 32 | `CAPIBLOCK_MODIFIEDBY`<span class="ty">smallint?</span> | Kaydı son değiştiren kullanıcı<span class="en">User who last modified the record</span> |
| 33 | `CAPIBLOCK_MODIFIEDDATE`<span class="ty">datetime?</span> | Son değişiklik tarihi<span class="en">Last modification date</span> |
| 34 | `CAPIBLOCK_MODIFIEDHOUR`<span class="ty">smallint?</span> | Son değişiklik saati<span class="en">Last modification hour</span> |
| 35 | `CAPIBLOCK_MODIFIEDMIN`<span class="ty">smallint?</span> | Son değişiklik dakikası<span class="en">Last modification minute</span> |
| 36 | `CAPIBLOCK_MODIFIEDSEC`<span class="ty">smallint?</span> | Son değişiklik saniyesi<span class="en">Last modification second</span> |
| 37 | `FATRANSREF`<span class="ty">int?</span> |  |
| 38 | `OLDAMNT`<span class="ty">float?</span> |  |
| 39 | `GROUPNR`<span class="ty">int?</span> |  |
| 40 | `LINENR`<span class="ty">smallint?</span> | Satır numarası<span class="en">Line number</span> |
| 41 | `PROJECTREF`<span class="ty">int?</span> | Proje referansı<span class="en">Project reference</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_FATRANS_I1 | evet | `LOGICALREF` |
| I021_FATRANS_I2 |  | `FAREF` |
| I021_FATRANS_I3 |  | `PERREF` |
| I021_FATRANS_I4 | evet | `FICHENO` |
| I021_FATRANS_I5 |  | `DATE_` |
| I021_FATRANS_I6 |  | `FATRANSREF` |
