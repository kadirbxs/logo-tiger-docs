---
hide:
  - navigation
---

# EBOOKINFO

<p class="lede">e-Defter bilgileri<span class="en">e-Ledger records</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_EBOOKINFO</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>71</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `TYP`<span class="ty">smallint?</span> |  |
| 3 | `CONTROLNO`<span class="ty">varchar(16)?</span> |  |
| 4 | `DATEOFCREATE`<span class="ty">datetime?</span> | Oluşturma tarihi<span class="en">Creation date</span> |
| 5 | `PERMONTH`<span class="ty">smallint?</span> |  |
| 6 | `PERYEAR`<span class="ty">smallint?</span> |  |
| 7 | `FTELNRTYPE`<span class="ty">smallint?</span> |  |
| 8 | `FTELCODE`<span class="ty">varchar(4)?</span> |  |
| 9 | `FTELNR`<span class="ty">varchar(8)?</span> |  |
| 10 | `REPORTSTARTDATE`<span class="ty">datetime?</span> | Rapor başlangıç tarihi<span class="en">Report start date</span> |
| 11 | `REPORTENDDATE`<span class="ty">datetime?</span> | Rapor bitiş tarihi<span class="en">Report end date</span> |
| 12 | `SMMTELNRTYPE`<span class="ty">smallint?</span> |  |
| 13 | `SMMTELCODE`<span class="ty">varchar(4)?</span> |  |
| 14 | `SMMTELNR`<span class="ty">varchar(8)?</span> |  |
| 15 | `BOOKSTATUS`<span class="ty">smallint?</span> |  |
| 16 | `GENEXP1`<span class="ty">varchar(51)?</span> | Genel açıklama 1<span class="en">General explanation 1</span> |
| 17 | `GENEXP2`<span class="ty">varchar(51)?</span> | Genel açıklama 2<span class="en">General explanation 2</span> |
| 18 | `GENEXP3`<span class="ty">varchar(51)?</span> | Genel açıklama 3<span class="en">General explanation 3</span> |
| 19 | `GENEXP4`<span class="ty">varchar(51)?</span> | Genel açıklama 4<span class="en">General explanation 4</span> |
| 20 | `GENEXP5`<span class="ty">varchar(51)?</span> | Genel açıklama 5<span class="en">General explanation 5</span> |
| 21 | `GENEXP6`<span class="ty">varchar(51)?</span> | Genel açıklama 6<span class="en">General explanation 6</span> |
| 22 | `CAPIBLOCK_CREATEDBY`<span class="ty">smallint?</span> | Kaydı oluşturan kullanıcı<span class="en">User who created the record</span> |
| 23 | `CAPIBLOCK_CREADEDDATE`<span class="ty">datetime?</span> | Oluşturma tarihi<span class="en">Creation date</span> |
| 24 | `CAPIBLOCK_CREATEDHOUR`<span class="ty">smallint?</span> | Oluşturma saati<span class="en">Creation hour</span> |
| 25 | `CAPIBLOCK_CREATEDMIN`<span class="ty">smallint?</span> | Oluşturma dakikası<span class="en">Creation minute</span> |
| 26 | `CAPIBLOCK_CREATEDSEC`<span class="ty">smallint?</span> | Oluşturma saniyesi<span class="en">Creation second</span> |
| 27 | `CAPIBLOCK_MODIFIEDBY`<span class="ty">smallint?</span> | Kaydı son değiştiren kullanıcı<span class="en">User who last modified the record</span> |
| 28 | `CAPIBLOCK_MODIFIEDDATE`<span class="ty">datetime?</span> | Son değişiklik tarihi<span class="en">Last modification date</span> |
| 29 | `CAPIBLOCK_MODIFIEDHOUR`<span class="ty">smallint?</span> | Son değişiklik saati<span class="en">Last modification hour</span> |
| 30 | `CAPIBLOCK_MODIFIEDMIN`<span class="ty">smallint?</span> | Son değişiklik dakikası<span class="en">Last modification minute</span> |
| 31 | `CAPIBLOCK_MODIFIEDSEC`<span class="ty">smallint?</span> | Son değişiklik saniyesi<span class="en">Last modification second</span> |
| 32 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 33 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 34 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 35 | `FILESIZE`<span class="ty">int?</span> | Dosya boyutu<span class="en">File size</span> |
| 36 | `CONTROLNOBEG`<span class="ty">varchar(16)?</span> |  |
| 37 | `FILECOUNT`<span class="ty">smallint?</span> | Dosya sayısı<span class="en">File count</span> |
| 38 | `BRANCH`<span class="ty">smallint?</span> | İşyeri numarası<span class="en">Division (branch) number</span> |
| 39 | `WITHTIMESTAMP`<span class="ty">smallint?</span> | Zaman damgalı<span class="en">Time-stamped</span> |
| 40 | `TIMESTAMPDATE`<span class="ty">datetime?</span> | Zaman damgası tarihi<span class="en">Timestamp date</span> |
| 41 | `TIMESTAMPTIME`<span class="ty">int?</span> | Zaman damgası saati<span class="en">Timestamp time</span> |
| 42 | `WITHGROUP`<span class="ty">smallint?</span> |  |
| 43 | `TAXNR`<span class="ty">varchar(21)?</span> | Vergi numarası<span class="en">Tax number</span> |
| 44 | `GROUPNO`<span class="ty">smallint?</span> |  |
| 45 | `PARTLYSENT`<span class="ty">smallint?</span> | Kısmen gönderildi<span class="en">Partly sent</span> |
| 46 | `SENDSTATUSSTR`<span class="ty">varchar(251)?</span> | Gönderim durumu açıklaması<span class="en">Sending status description</span> |
| 47 | `BJOURNALNO`<span class="ty">int?</span> |  |
| 48 | `EJOURNALNO`<span class="ty">int?</span> | E-Defter yevmiye numarası<span class="en">E-Ledger journal number</span> |
| 49 | `BGLOBLINENO`<span class="ty">int?</span> |  |
| 50 | `EGLOBLINENO`<span class="ty">int?</span> |  |
| 51 | `TOTALDEBIT`<span class="ty">float?</span> | Toplam borç<span class="en">Total debit</span> |
| 52 | `TOTALCREDIT`<span class="ty">float?</span> | Toplam alacak<span class="en">Total credit</span> |
| 53 | `CURRTYPE`<span class="ty">smallint?</span> | Döviz türü<span class="en">Currency type</span> |
| 54 | `ORJREPSTARTDATE`<span class="ty">datetime?</span> |  |
| 55 | `SENDINGCNT`<span class="ty">smallint?</span> | Gönderim sayısı<span class="en">Send count</span> |
| 56 | `BACKUPSTATUS`<span class="ty">smallint?</span> |  |
| 57 | `ACCVALUES1`<span class="ty">float?</span> |  |
| 58 | `ACCVALUES2`<span class="ty">float?</span> |  |
| 59 | `ACCVALUES3`<span class="ty">float?</span> |  |
| 60 | `ACCVALUES4`<span class="ty">float?</span> |  |
| 61 | `ACCVALUES5`<span class="ty">float?</span> |  |
| 62 | `ACCVALUES6`<span class="ty">float?</span> |  |
| 63 | `ACCVALUES7`<span class="ty">float?</span> |  |
| 64 | `ACCVALUES8`<span class="ty">float?</span> |  |
| 65 | `ACCVALUES9`<span class="ty">float?</span> |  |
| 66 | `ACCVALUES10`<span class="ty">float?</span> |  |
| 67 | `JOURNALCOUNT`<span class="ty">int?</span> |  |
| 68 | `CIDSTATUSCODE`<span class="ty">smallint?</span> |  |
| 69 | `CIDSTATUSSTR`<span class="ty">varchar(251)?</span> |  |
| 70 | `SIGNMETHOD`<span class="ty">smallint?</span> | İmza yöntemi<span class="en">Signing method</span> |
| 71 | `CID`<span class="ty">varchar(81)?</span> |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_EBOOKINFO_I1 | evet | `LOGICALREF` |
