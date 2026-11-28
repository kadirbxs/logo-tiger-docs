---
hide:
  - navigation
---

# ANBUDGET

<p class="lede">Analitik bütçeler<span class="en">Analytic budgets</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_ANBUDGET</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>44</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `CODE`<span class="ty">varchar(25)?</span> | Kod<span class="en">Code</span> |
| 3 | `DEFINITION_`<span class="ty">varchar(51)?</span> | Açıklama<span class="en">Description</span> |
| 4 | `SPECODE`<span class="ty">varchar(11)?</span> | Özel kod<span class="en">Special code</span> |
| 5 | `CYPHCODE`<span class="ty">varchar(11)?</span> | Yetki kodu<span class="en">Authorization code</span> |
| 6 | `DOCODE`<span class="ty">varchar(33)?</span> | Belge numarası<span class="en">Document number</span> |
| 7 | `BRANCH`<span class="ty">smallint?</span> | İşyeri numarası<span class="en">Division (branch) number</span> |
| 8 | `DEPARTMENT`<span class="ty">smallint?</span> | Bölüm numarası<span class="en">Department number</span> |
| 9 | `STATUS`<span class="ty">smallint?</span> | Durum<span class="en">Status</span> |
| 10 | `BDGTTYPE`<span class="ty">smallint?</span> |  |
| 11 | `BDGTPRDREF`<span class="ty">int?</span> |  |
| 12 | `BDGTREVFCREF`<span class="ty">int?</span> |  |
| 13 | `BDGTREVNO`<span class="ty">smallint?</span> | Bütçe revizyon numarası<span class="en">Budget revision number</span> |
| 14 | `PARBDGTREF`<span class="ty">int?</span> | Üst bütçe referansı<span class="en">Parent budget reference</span> |
| 15 | `LOWLEVELCODES1`<span class="ty">int?</span> |  |
| 16 | `LOWLEVELCODES2`<span class="ty">int?</span> |  |
| 17 | `LOWLEVELCODES3`<span class="ty">int?</span> |  |
| 18 | `LOWLEVELCODES4`<span class="ty">int?</span> |  |
| 19 | `LOWLEVELCODES5`<span class="ty">int?</span> |  |
| 20 | `LOWLEVELCODES6`<span class="ty">int?</span> |  |
| 21 | `LOWLEVELCODES7`<span class="ty">int?</span> |  |
| 22 | `LOWLEVELCODES8`<span class="ty">int?</span> |  |
| 23 | `LOWLEVELCODES9`<span class="ty">int?</span> |  |
| 24 | `LOWLEVELCODES10`<span class="ty">int?</span> |  |
| 25 | `TOTALDEBIT`<span class="ty">float?</span> | Toplam borç<span class="en">Total debit</span> |
| 26 | `TOTALCREDIT`<span class="ty">float?</span> | Toplam alacak<span class="en">Total credit</span> |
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
| 37 | `SITEID`<span class="ty">int?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 38 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 39 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 40 | `ORGLOGOID`<span class="ty">varchar(25)?</span> |  |
| 41 | `TEXTINC`<span class="ty">smallint?</span> | Ek açıklama (metin) var<span class="en">Has attached text</span> |
| 42 | `GUID`<span class="ty">varchar(37)?</span> | Kaydın genel benzersiz kimliği<span class="en">Globally unique record identifier</span> |
| 43 | `PRINTCNT`<span class="ty">smallint?</span> | Yazdırılma sayısı<span class="en">Print count</span> |
| 44 | `PRINTDATE`<span class="ty">datetime?</span> | Yazdırılma tarihi<span class="en">Print date</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_ANBUDGET_I1 | evet | `LOGICALREF` |
| I021_ANBUDGET_I2 | evet | `CODE` |
| I021_ANBUDGET_I3 |  | `DEFINITION_` |
| I021_ANBUDGET_I4 | evet | `LOWLEVELCODES1`, `LOWLEVELCODES2`, `LOWLEVELCODES3`, `LOWLEVELCODES4`, `LOWLEVELCODES5`, `LOWLEVELCODES6`, `LOWLEVELCODES7`, `LOWLEVELCODES8`, `LOGICALREF` |
