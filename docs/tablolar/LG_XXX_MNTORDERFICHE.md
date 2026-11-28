---
hide:
  - navigation
---

# MNTORDERFICHE

<p class="lede">Bakım iş emirleri<span class="en">Maintenance work orders</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_MNTORDERFICHE</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>61</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `FICHENO`<span class="ty">varchar(17)?</span> | Fiş numarası<span class="en">Voucher number</span> |
| 3 | `DATE_`<span class="ty">datetime?</span> | Tarih<span class="en">Date</span> |
| 4 | `TIME_`<span class="ty">int?</span> | Zaman<span class="en">Time</span> |
| 5 | `DOCODE`<span class="ty">varchar(33)?</span> | Belge numarası<span class="en">Document number</span> |
| 6 | `STATUS`<span class="ty">smallint?</span> | Durum<span class="en">Status</span> |
| 7 | `SPECODE`<span class="ty">varchar(11)?</span> | Özel kod<span class="en">Special code</span> |
| 8 | `CYPHCODE`<span class="ty">varchar(11)?</span> | Yetki kodu<span class="en">Authorization code</span> |
| 9 | `BRANCH`<span class="ty">smallint?</span> | İşyeri numarası<span class="en">Division (branch) number</span> |
| 10 | `DEPARTMENT`<span class="ty">smallint?</span> | Bölüm numarası<span class="en">Department number</span> |
| 11 | `FACTORYNR`<span class="ty">smallint?</span> | Fabrika numarası<span class="en">Factory number</span> |
| 12 | `SOURCEINDEX`<span class="ty">smallint?</span> | Ambar numarası<span class="en">Warehouse number</span> |
| 13 | `GENEXP1`<span class="ty">varchar(256)?</span> | Genel açıklama 1<span class="en">General explanation 1</span> |
| 14 | `DEMANDLREF`<span class="ty">int?</span> |  |
| 15 | `MAINTITEMREF`<span class="ty">int?</span> | Bakım yapılacak malzeme referansı<span class="en">Item to be maintained reference</span> |
| 16 | `MAINTFAREGREF`<span class="ty">int?</span> | Bakım yapılacak sabit kıymet referansı<span class="en">Fixed asset to be maintained reference</span> |
| 17 | `MAINTWSREF`<span class="ty">int?</span> | Bakım yapılacak iş istasyonu referansı<span class="en">Workstation to be maintained reference</span> |
| 18 | `MAINTTYPE`<span class="ty">smallint?</span> | Bakım türü<span class="en">Maintenance type</span> |
| 19 | `MAINTITEMTYPE`<span class="ty">smallint?</span> |  |
| 20 | `MAINTTMPLREF`<span class="ty">int?</span> | Bakım şablonu referansı<span class="en">Maintenance template reference</span> |
| 21 | `MAINTDURATION`<span class="ty">float?</span> | Bakım süresi<span class="en">Maintenance duration</span> |
| 22 | `MAINTDURATIONTYPE`<span class="ty">smallint?</span> |  |
| 23 | `PLNBEGDATE`<span class="ty">datetime?</span> | Planlanan başlangıç tarihi<span class="en">Planned start date</span> |
| 24 | `PLNBEGTIME`<span class="ty">int?</span> | Planlanan başlangıç zamanı<span class="en">Planned start time</span> |
| 25 | `PLNENDDATE`<span class="ty">datetime?</span> | Planlanan bitiş tarihi<span class="en">Planned end date</span> |
| 26 | `PLNENDTIME`<span class="ty">int?</span> | Planlanan bitiş zamanı<span class="en">Planned end time</span> |
| 27 | `ACTBEGDATE`<span class="ty">datetime?</span> | Gerçekleşen başlangıç tarihi<span class="en">Actual start date</span> |
| 28 | `ACTBEGTIME`<span class="ty">int?</span> | Gerçekleşen başlangıç saati<span class="en">Actual start time</span> |
| 29 | `ACTENDDATE`<span class="ty">datetime?</span> | Gerçekleşen bitiş tarihi<span class="en">Actual end date</span> |
| 30 | `ACTENDTIME`<span class="ty">int?</span> | Gerçekleşen bitiş saati<span class="en">Actual end time</span> |
| 31 | `ISEXPENSE`<span class="ty">smallint?</span> |  |
| 32 | `ACTMTRLCOST`<span class="ty">float?</span> | Gerçekleşen malzeme maliyeti<span class="en">Actual material cost</span> |
| 33 | `ACTSRVCOST`<span class="ty">float?</span> | Gerçekleşen hizmet maliyeti<span class="en">Actual service cost</span> |
| 34 | `ACTEMPCOST`<span class="ty">float?</span> | Gerçekleşen çalışan maliyeti<span class="en">Actual employee cost</span> |
| 35 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 36 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 37 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 38 | `WFSTATUS`<span class="ty">int?</span> | İş akışı durumu<span class="en">Workflow status</span> |
| 39 | `CAPIBLOCK_CREATEDBY`<span class="ty">smallint?</span> | Kaydı oluşturan kullanıcı<span class="en">User who created the record</span> |
| 40 | `CAPIBLOCK_CREADEDDATE`<span class="ty">datetime?</span> | Oluşturma tarihi<span class="en">Creation date</span> |
| 41 | `CAPIBLOCK_CREATEDHOUR`<span class="ty">smallint?</span> | Oluşturma saati<span class="en">Creation hour</span> |
| 42 | `CAPIBLOCK_CREATEDMIN`<span class="ty">smallint?</span> | Oluşturma dakikası<span class="en">Creation minute</span> |
| 43 | `CAPIBLOCK_CREATEDSEC`<span class="ty">smallint?</span> | Oluşturma saniyesi<span class="en">Creation second</span> |
| 44 | `CAPIBLOCK_MODIFIEDBY`<span class="ty">smallint?</span> | Kaydı son değiştiren kullanıcı<span class="en">User who last modified the record</span> |
| 45 | `CAPIBLOCK_MODIFIEDDATE`<span class="ty">datetime?</span> | Son değişiklik tarihi<span class="en">Last modification date</span> |
| 46 | `CAPIBLOCK_MODIFIEDHOUR`<span class="ty">smallint?</span> | Son değişiklik saati<span class="en">Last modification hour</span> |
| 47 | `CAPIBLOCK_MODIFIEDMIN`<span class="ty">smallint?</span> | Son değişiklik dakikası<span class="en">Last modification minute</span> |
| 48 | `CAPIBLOCK_MODIFIEDSEC`<span class="ty">smallint?</span> | Son değişiklik saniyesi<span class="en">Last modification second</span> |
| 49 | `PRINTCNT`<span class="ty">smallint?</span> | Yazdırılma sayısı<span class="en">Print count</span> |
| 50 | `TEXTINC`<span class="ty">smallint?</span> | Ek açıklama (metin) var<span class="en">Has attached text</span> |
| 51 | `WFLOWCRDREF`<span class="ty">int?</span> |  |
| 52 | `PROJECTREF`<span class="ty">int?</span> | Proje referansı<span class="en">Project reference</span> |
| 53 | `PERREF`<span class="ty">int?</span> |  |
| 54 | `GUID`<span class="ty">varchar(37)?</span> | Kaydın genel benzersiz kimliği<span class="en">Globally unique record identifier</span> |
| 55 | `PRINTDATE`<span class="ty">datetime?</span> | Yazdırılma tarihi<span class="en">Print date</span> |
| 56 | `APPROVE`<span class="ty">smallint?</span> | Onay durumu<span class="en">Approval status</span> |
| 57 | `APPROVEDATE`<span class="ty">datetime?</span> | Onay tarihi<span class="en">Approval date</span> |
| 58 | `CANCELLED`<span class="ty">smallint?</span> | İptal edildi<span class="en">Cancelled</span> |
| 59 | `ACTMTRLRPCOST`<span class="ty">float?</span> | Gerçekleşen malzeme maliyeti (raporlama dövizi)<span class="en">Actual material cost (reporting currency)</span> |
| 60 | `ACTSRVRPCOST`<span class="ty">float?</span> | Gerçekleşen hizmet maliyeti (raporlama dövizi)<span class="en">Actual service cost (reporting currency)</span> |
| 61 | `ACTEMPRPCOST`<span class="ty">float?</span> | Gerçekleşen çalışan maliyeti (raporlama dövizi)<span class="en">Actual employee cost (reporting currency)</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_MNTORDERFICHE_I1 | evet | `LOGICALREF` |
| I021_MNTORDERFICHE_I2 | evet | `FICHENO` |
| I021_MNTORDERFICHE_I3 |  | `DATE_`, `TIME_` |
