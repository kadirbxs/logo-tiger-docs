---
hide:
  - navigation
---

# WFTASK

<p class="lede">İş akış görevleri<span class="en">Workflow tasks</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_WFTASK</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>99</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `CODE`<span class="ty">varchar(25)?</span> | Kod<span class="en">Code</span> |
| 3 | `WFCARDREF`<span class="ty">int?</span> | İş akışı kartı referansı<span class="en">Workflow card reference</span> |
| 4 | `WFLINEREF`<span class="ty">int?</span> |  |
| 5 | `LEVEL_`<span class="ty">smallint?</span> | Seviye<span class="en">Level</span> |
| 6 | `TASKDEF`<span class="ty">varchar(251)?</span> | Görev tanımı<span class="en">Task definition</span> |
| 7 | `BEGDATE`<span class="ty">datetime?</span> | Başlangıç tarihi<span class="en">Start date</span> |
| 8 | `BEGTIME`<span class="ty">int?</span> | Başlangıç saati<span class="en">Start time</span> |
| 9 | `ENDDATE`<span class="ty">datetime?</span> | Bitiş tarihi<span class="en">End date</span> |
| 10 | `ENDTIME`<span class="ty">int?</span> | Bitiş saati<span class="en">End time</span> |
| 11 | `STATUS`<span class="ty">smallint?</span> | Durum<span class="en">Status</span> |
| 12 | `COMPLETEDPER`<span class="ty">smallint?</span> | Tamamlanma yüzdesi<span class="en">Completion percentage</span> |
| 13 | `USERNR`<span class="ty">smallint?</span> | Kullanıcı numarası<span class="en">User number</span> |
| 14 | `WFROLEREF`<span class="ty">int?</span> | İş akışı rolü referansı<span class="en">Workflow role reference</span> |
| 15 | `TASKTYPE`<span class="ty">smallint?</span> | Görev türü<span class="en">Task type</span> |
| 16 | `PROCESSTYPE`<span class="ty">smallint?</span> |  |
| 17 | `PERTASKREF`<span class="ty">int?</span> |  |
| 18 | `REMINDCOUNT`<span class="ty">int?</span> | Hatırlatma sayısı<span class="en">Reminder count</span> |
| 19 | `REMINDER`<span class="ty">smallint?</span> | Hatırlatıcı var<span class="en">Reminder enabled</span> |
| 20 | `REMINDDATE`<span class="ty">datetime?</span> | Hatırlatma tarihi<span class="en">Reminder date</span> |
| 21 | `REMINDTIME`<span class="ty">int?</span> | Hatırlatma saati<span class="en">Reminder time</span> |
| 22 | `REMINDDAY`<span class="ty">smallint?</span> |  |
| 23 | `REMINDMINUTE`<span class="ty">smallint?</span> |  |
| 24 | `DEFINITION_`<span class="ty">varchar(251)?</span> | Açıklama<span class="en">Description</span> |
| 25 | `WORKPLACETYPE`<span class="ty">int?</span> |  |
| 26 | `RECORDREF`<span class="ty">int?</span> | İlgili kayıt referansı<span class="en">Related record reference</span> |
| 27 | `RECORDPERIOD`<span class="ty">smallint?</span> |  |
| 28 | `CAPIBLOCK_CREATEDBY`<span class="ty">smallint?</span> | Kaydı oluşturan kullanıcı<span class="en">User who created the record</span> |
| 29 | `CAPIBLOCK_CREADEDDATE`<span class="ty">datetime?</span> | Oluşturma tarihi<span class="en">Creation date</span> |
| 30 | `CAPIBLOCK_CREATEDHOUR`<span class="ty">smallint?</span> | Oluşturma saati<span class="en">Creation hour</span> |
| 31 | `CAPIBLOCK_CREATEDMIN`<span class="ty">smallint?</span> | Oluşturma dakikası<span class="en">Creation minute</span> |
| 32 | `CAPIBLOCK_CREATEDSEC`<span class="ty">smallint?</span> | Oluşturma saniyesi<span class="en">Creation second</span> |
| 33 | `CAPIBLOCK_MODIFIEDBY`<span class="ty">smallint?</span> | Kaydı son değiştiren kullanıcı<span class="en">User who last modified the record</span> |
| 34 | `CAPIBLOCK_MODIFIEDDATE`<span class="ty">datetime?</span> | Son değişiklik tarihi<span class="en">Last modification date</span> |
| 35 | `CAPIBLOCK_MODIFIEDHOUR`<span class="ty">smallint?</span> | Son değişiklik saati<span class="en">Last modification hour</span> |
| 36 | `CAPIBLOCK_MODIFIEDMIN`<span class="ty">smallint?</span> | Son değişiklik dakikası<span class="en">Last modification minute</span> |
| 37 | `CAPIBLOCK_MODIFIEDSEC`<span class="ty">smallint?</span> | Son değişiklik saniyesi<span class="en">Last modification second</span> |
| 38 | `PARENTTASKREF`<span class="ty">int?</span> | Üst görev referansı<span class="en">Parent task reference</span> |
| 39 | `RECORDCUROP`<span class="ty">smallint?</span> |  |
| 40 | `APPROVESTAT`<span class="ty">smallint?</span> | Onay durumu<span class="en">Approval status</span> |
| 41 | `WARNED`<span class="ty">smallint?</span> |  |
| 42 | `TASKGRPNR`<span class="ty">smallint?</span> |  |
| 43 | `ACTENDDATE`<span class="ty">datetime?</span> | Gerçekleşen bitiş tarihi<span class="en">Actual end date</span> |
| 44 | `ACTENDTIME`<span class="ty">int?</span> | Gerçekleşen bitiş saati<span class="en">Actual end time</span> |
| 45 | `DELAYSTATUS`<span class="ty">smallint?</span> | Gecikme durumu<span class="en">Delay status</span> |
| 46 | `SENDWARN`<span class="ty">smallint?</span> |  |
| 47 | `WARNTYPE`<span class="ty">smallint?</span> | Uyarı türü<span class="en">Warning type</span> |
| 48 | `WARNUSERNR`<span class="ty">smallint?</span> | Uyarılacak kullanıcı numarası<span class="en">Number of the user to be warned</span> |
| 49 | `WARNROLEREF`<span class="ty">int?</span> | Uyarılacak rol referansı<span class="en">Reference of the role to be warned</span> |
| 50 | `WARNSENDED`<span class="ty">smallint?</span> |  |
| 51 | `BEGINMAILGROUP`<span class="ty">varchar(101)?</span> |  |
| 52 | `ENDMAILGROUP`<span class="ty">varchar(101)?</span> |  |
| 53 | `BEGINALERT`<span class="ty">smallint?</span> |  |
| 54 | `ENDALERT`<span class="ty">smallint?</span> |  |
| 55 | `REPEATTYPE`<span class="ty">smallint?</span> | Tekrarlama türü<span class="en">Repeat type</span> |
| 56 | `REPDATE`<span class="ty">int?</span> |  |
| 57 | `REPTIME`<span class="ty">int?</span> |  |
| 58 | `REPMONTH`<span class="ty">smallint?</span> |  |
| 59 | `REPDAY36`<span class="ty">smallint?</span> |  |
| 60 | `REPDAY7`<span class="ty">smallint?</span> |  |
| 61 | `REPDAY6`<span class="ty">smallint?</span> |  |
| 62 | `REPYEARSPIN`<span class="ty">smallint?</span> |  |
| 63 | `REPMONTHSPIN`<span class="ty">smallint?</span> |  |
| 64 | `REPDAYSPIN`<span class="ty">smallint?</span> |  |
| 65 | `REPHOURSPIN`<span class="ty">smallint?</span> |  |
| 66 | `REPMINSPIN`<span class="ty">smallint?</span> |  |
| 67 | `BEGINREPEATINGTIME`<span class="ty">int?</span> |  |
| 68 | `BEGINREPEATINGDATE`<span class="ty">int?</span> |  |
| 69 | `ENDREPEATINGTYPE`<span class="ty">smallint?</span> | Tekrar bitiş türü<span class="en">Recurrence end type</span> |
| 70 | `ENDREPEATINGDATE`<span class="ty">int?</span> | Tekrar bitiş tarihi<span class="en">Recurrence end date</span> |
| 71 | `ENDREPEATINGTIME`<span class="ty">int?</span> | Tekrar bitiş saati<span class="en">Recurrence end time</span> |
| 72 | `ENDREPEATINGCOUNT`<span class="ty">smallint?</span> | Tekrar bitiş sayısı<span class="en">Recurrence end count</span> |
| 73 | `PRIORITY`<span class="ty">smallint?</span> | Öncelik<span class="en">Priority</span> |
| 74 | `TASKPARAMS`<span class="ty">int?</span> |  |
| 75 | `WAITTIME`<span class="ty">smallint?</span> |  |
| 76 | `CARDTYPE`<span class="ty">smallint?</span> |  |
| 77 | `BMAILTO`<span class="ty">varchar(251)?</span> |  |
| 78 | `BMAILCC`<span class="ty">varchar(251)?</span> |  |
| 79 | `BMAILBCC`<span class="ty">varchar(251)?</span> |  |
| 80 | `BMAILUSER`<span class="ty">varchar(25)?</span> |  |
| 81 | `BMAILROLE`<span class="ty">varchar(25)?</span> |  |
| 82 | `EMAILTO`<span class="ty">varchar(251)?</span> | E-posta alıcıları<span class="en">E-mail recipients</span> |
| 83 | `EMAILCC`<span class="ty">varchar(251)?</span> | E-posta bilgi alıcıları<span class="en">E-mail CC recipients</span> |
| 84 | `EMAILBCC`<span class="ty">varchar(251)?</span> | E-posta gizli bilgi alıcıları<span class="en">E-mail BCC recipients</span> |
| 85 | `EMAILROLE`<span class="ty">varchar(25)?</span> |  |
| 86 | `EMAILUSER`<span class="ty">varchar(25)?</span> |  |
| 87 | `MAILTYPE`<span class="ty">smallint?</span> |  |
| 88 | `ISSMS`<span class="ty">smallint?</span> |  |
| 89 | `SENDMAILREPORT`<span class="ty">smallint?</span> |  |
| 90 | `GUID`<span class="ty">varchar(41)?</span> | Kaydın genel benzersiz kimliği<span class="en">Globally unique record identifier</span> |
| 91 | `USESMS`<span class="ty">smallint?</span> |  |
| 92 | `ACTIVE`<span class="ty">smallint?</span> |  |
| 93 | `BEGTOTAL`<span class="ty">float?</span> |  |
| 94 | `ENDTOTAL`<span class="ty">float?</span> |  |
| 95 | `PAYMENTS`<span class="ty">int?</span> |  |
| 96 | `ARRIVALS`<span class="ty">int?</span> |  |
| 97 | `COLLECTIONS`<span class="ty">int?</span> |  |
| 98 | `PROCUREMENTS`<span class="ty">int?</span> |  |
| 99 | `SALESMANREF`<span class="ty">int?</span> | Satış elemanı referansı<span class="en">Salesperson reference</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_WFTASK_I1 | evet | `LOGICALREF` |
| I021_WFTASK_I2 | evet | `CODE` |
| I021_WFTASK_I3 |  | `USERNR` |
