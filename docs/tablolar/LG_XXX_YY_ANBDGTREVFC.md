---
hide:
  - navigation
---

# ANBDGTREVFC

<p class="lede">Analitik bütçe revizyon fişleri<span class="en">Analytic budget revision slips</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_ANBDGTREVFC</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>31</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `FICHENO`<span class="ty">varchar(17)?</span> | Fiş numarası<span class="en">Voucher number</span> |
| 3 | `DATE_`<span class="ty">datetime?</span> | Tarih<span class="en">Date</span> |
| 4 | `FTIME`<span class="ty">int?</span> | Fiş saati<span class="en">Voucher time</span> |
| 5 | `STATUS`<span class="ty">smallint?</span> | Durum<span class="en">Status</span> |
| 6 | `SPECODE`<span class="ty">varchar(11)?</span> | Özel kod<span class="en">Special code</span> |
| 7 | `CYPHCODE`<span class="ty">varchar(11)?</span> | Yetki kodu<span class="en">Authorization code</span> |
| 8 | `DOCODE`<span class="ty">varchar(33)?</span> | Belge numarası<span class="en">Document number</span> |
| 9 | `BDGTREF`<span class="ty">int?</span> | Bütçe referansı<span class="en">Budget reference</span> |
| 10 | `BDALLOCFCREF`<span class="ty">int?</span> |  |
| 11 | `DIFFACCFCCRE`<span class="ty">smallint?</span> |  |
| 12 | `PRVBDRVFCREF`<span class="ty">int?</span> | Önceki bütçe revizyon fişi referansı<span class="en">Previous budget revision slip reference</span> |
| 13 | `PRVBDRVNO`<span class="ty">smallint?</span> | Önceki bütçe revizyon numarası<span class="en">Previous budget revision number</span> |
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
| 24 | `SITEID`<span class="ty">int?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 25 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 26 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 27 | `ORGLOGOID`<span class="ty">varchar(25)?</span> |  |
| 28 | `TEXTINC`<span class="ty">smallint?</span> | Ek açıklama (metin) var<span class="en">Has attached text</span> |
| 29 | `GUID`<span class="ty">varchar(37)?</span> | Kaydın genel benzersiz kimliği<span class="en">Globally unique record identifier</span> |
| 30 | `PRINTCNT`<span class="ty">smallint?</span> | Yazdırılma sayısı<span class="en">Print count</span> |
| 31 | `PRINTDATE`<span class="ty">datetime?</span> | Yazdırılma tarihi<span class="en">Print date</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_ANBDGTREVFC_I1 | evet | `LOGICALREF` |
| I021_06_ANBDGTREVFC_I2 | evet | `FICHENO` |
| I021_06_ANBDGTREVFC_I3 | evet | `DATE_`, `FTIME`, `FICHENO` |
