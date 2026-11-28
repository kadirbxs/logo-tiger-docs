---
hide:
  - navigation
---

# L_SMS

<dl class="facts">
<div><dt>Tam ad</dt><dd>L_SMS</dd></div>
<div><dt>Kapsam</dt><dd>Sistem</dd></div>
<div><dt>Alan</dt><dd>33</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `CODE`<span class="ty">varchar(25)?</span> | Kod<span class="en">Code</span> |
| 3 | `BEGDATE`<span class="ty">datetime?</span> | Başlangıç tarihi<span class="en">Start date</span> |
| 4 | `BEGTIME`<span class="ty">int?</span> | Başlangıç saati<span class="en">Start time</span> |
| 5 | `STATUS`<span class="ty">smallint?</span> | Durum<span class="en">Status</span> |
| 6 | `USERNR`<span class="ty">smallint?</span> | Kullanıcı numarası<span class="en">User number</span> |
| 7 | `DEFINITION_`<span class="ty">varchar(251)?</span> | Açıklama<span class="en">Description</span> |
| 8 | `REPEATTYPE`<span class="ty">smallint?</span> | Tekrarlama türü<span class="en">Repeat type</span> |
| 9 | `REPDATE`<span class="ty">datetime?</span> |  |
| 10 | `REPTIME`<span class="ty">int?</span> |  |
| 11 | `REPMONTH`<span class="ty">smallint?</span> |  |
| 12 | `REPDAY36`<span class="ty">smallint?</span> |  |
| 13 | `CARDTYPE`<span class="ty">smallint?</span> |  |
| 14 | `MISSEDSMSCOUNT`<span class="ty">smallint?</span> |  |
| 15 | `SMSSERVICE`<span class="ty">smallint?</span> |  |
| 16 | `SENDEDSMSCOUNT`<span class="ty">smallint?</span> | Gönderilen SMS sayısı<span class="en">Number of SMS sent</span> |
| 17 | `SMSFIRMS`<span class="ty">varchar(101)?</span> |  |
| 18 | `SUPPLIERCODE`<span class="ty">varchar(25)?</span> |  |
| 19 | `SMSUSERS`<span class="ty">varchar(251)?</span> |  |
| 20 | `CAPIBLOCK_CREATEDBY`<span class="ty">smallint?</span> | Kaydı oluşturan kullanıcı<span class="en">User who created the record</span> |
| 21 | `CAPIBLOCK_CREADEDDATE`<span class="ty">datetime?</span> | Oluşturma tarihi<span class="en">Creation date</span> |
| 22 | `CAPIBLOCK_CREATEDHOUR`<span class="ty">smallint?</span> | Oluşturma saati<span class="en">Creation hour</span> |
| 23 | `CAPIBLOCK_CREATEDMIN`<span class="ty">smallint?</span> | Oluşturma dakikası<span class="en">Creation minute</span> |
| 24 | `CAPIBLOCK_CREATEDSEC`<span class="ty">smallint?</span> | Oluşturma saniyesi<span class="en">Creation second</span> |
| 25 | `CAPIBLOCK_MODIFIEDBY`<span class="ty">smallint?</span> | Kaydı son değiştiren kullanıcı<span class="en">User who last modified the record</span> |
| 26 | `CAPIBLOCK_MODIFIEDDATE`<span class="ty">datetime?</span> | Son değişiklik tarihi<span class="en">Last modification date</span> |
| 27 | `CAPIBLOCK_MODIFIEDHOUR`<span class="ty">smallint?</span> | Son değişiklik saati<span class="en">Last modification hour</span> |
| 28 | `CAPIBLOCK_MODIFIEDMIN`<span class="ty">smallint?</span> | Son değişiklik dakikası<span class="en">Last modification minute</span> |
| 29 | `CAPIBLOCK_MODIFIEDSEC`<span class="ty">smallint?</span> | Son değişiklik saniyesi<span class="en">Last modification second</span> |
| 30 | `SMSLOCK`<span class="ty">smallint?</span> |  |
| 31 | `ISSMS`<span class="ty">smallint?</span> |  |
| 32 | `LASTSMSDAY`<span class="ty">datetime?</span> |  |
| 33 | `GRPCODE`<span class="ty">varchar(11)?</span> |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| SMS_I1 | evet | `LOGICALREF` |
| SMS_I2 | evet | `BEGDATE`, `BEGTIME` |
