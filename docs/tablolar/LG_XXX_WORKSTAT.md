---
hide:
  - navigation
---

# WORKSTAT

<p class="lede">İş istasyonları<span class="en">Workstations</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_WORKSTAT</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>41</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `CODE`<span class="ty">varchar(25)?</span> | İş istasyonu kodu<span class="en">Workstation code</span> |
| 3 | `NAME`<span class="ty">varchar(51)?</span> | İş istasyonu açıklaması<span class="en">Workstation description</span> |
| 4 | `SPECODE`<span class="ty">varchar(11)?</span> | Özel kod<span class="en">Special code</span> |
| 5 | `CYPHCODE`<span class="ty">varchar(11)?</span> | Yetki kodu<span class="en">Authorization code</span> |
| 6 | `FACTORYDIVNR`<span class="ty">smallint?</span> | Fabrika işyeri numarası<span class="en">Plant division number</span> |
| 7 | `FACTORYNR`<span class="ty">smallint?</span> | Fabrika numarası<span class="en">Factory number</span> |
| 8 | `CALENDARREF`<span class="ty">int?</span> | Takvim referansı<span class="en">Calendar reference</span> |
| 9 | `APPROVED`<span class="ty">smallint?</span> | Onay bilgisi<span class="en">Approval info</span> |
| 10 | `OPERATIONTIME`<span class="ty">float?</span> | Günlük çalışma saati<span class="en">Daily work hour</span> |
| 11 | `HOURLYSTDCOST`<span class="ty">float?</span> | Saatlik maliyet<span class="en">Hourly cost</span> |
| 12 | `HOURLYSTDRPCOST`<span class="ty">float?</span> | Saatlik maliyet (RD)<span class="en">Hourly cost (reporting currency)</span> |
| 13 | `ACCOUNTREF`<span class="ty">int?</span> | Muhasebe hesabı referansı<span class="en">GL account reference</span> |
| 14 | `CENTERREF`<span class="ty">int?</span> | Masraf merkezi referansı<span class="en">Cost center reference</span> |
| 15 | `ACTIVE`<span class="ty">smallint?</span> | Kullanım durumu<span class="en">Usage status</span> |
| 16 | `CAPIBLOCK_CREATEDBY`<span class="ty">smallint?</span> | Kaydı oluşturan kullanıcı<span class="en">User who created the record</span> |
| 17 | `CAPIBLOCK_CREADEDDATE`<span class="ty">datetime?</span> | Oluşturma tarihi<span class="en">Creation date</span> |
| 18 | `CAPIBLOCK_CREATEDHOUR`<span class="ty">smallint?</span> | Oluşturma saati<span class="en">Creation hour</span> |
| 19 | `CAPIBLOCK_CREATEDMIN`<span class="ty">smallint?</span> | Oluşturma dakikası<span class="en">Creation minute</span> |
| 20 | `CAPIBLOCK_CREATEDSEC`<span class="ty">smallint?</span> | Oluşturma saniyesi<span class="en">Creation second</span> |
| 21 | `CAPIBLOCK_MODIFIEDBY`<span class="ty">smallint?</span> | Kaydı son değiştiren kullanıcı<span class="en">User who last modified the record</span> |
| 22 | `CAPIBLOCK_MODIFIEDDATE`<span class="ty">datetime?</span> | Son değişiklik tarihi<span class="en">Last modification date</span> |
| 23 | `CAPIBLOCK_MODIFIEDHOUR`<span class="ty">smallint?</span> | Son değişiklik saati<span class="en">Last modification hour</span> |
| 24 | `CAPIBLOCK_MODIFIEDMIN`<span class="ty">smallint?</span> | Son değişiklik dakikası<span class="en">Last modification minute</span> |
| 25 | `CAPIBLOCK_MODIFIEDSEC`<span class="ty">smallint?</span> | Son değişiklik saniyesi<span class="en">Last modification second</span> |
| 26 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 27 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 28 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 29 | `TEXTINC`<span class="ty">smallint?</span> | Ek açıklama (metin) var<span class="en">Has attached text</span> |
| 30 | `IMAGEINC`<span class="ty">smallint?</span> | Resim içeriyor<span class="en">Contains image</span> |
| 31 | `WFSTATUS`<span class="ty">int?</span> | İş akışı durumu<span class="en">Workflow status</span> |
| 32 | `ININVENNR`<span class="ty">smallint?</span> | Mamül/Yarı mamül ambar numarası<span class="en">Finished Good/Semi finished good warehouse number</span> |
| 33 | `OUTINVENNR`<span class="ty">smallint?</span> | Hammadde ambar numarası<span class="en">Raw material warehouse number</span> |
| 34 | `SHFTGRPREF`<span class="ty">int?</span> | Vardiya tarafından kullanılan iş istasyonu grubu referansı<span class="en">Workstation group reference used by shift</span> |
| 35 | `HOURDIFFACCREF`<span class="ty">int?</span> | Zaman farkı muhasebe hesabı referansı<span class="en">Time difference GL account reference</span> |
| 36 | `HOURDIFFCENTER`<span class="ty">int?</span> | Zaman farkı masraf merkezi referansı<span class="en">Time difference cost center reference</span> |
| 37 | `PAYDIFFACCREF`<span class="ty">int?</span> | Ödeme farkları muhasebe hesabı referansı<span class="en">Payment differences account reference</span> |
| 38 | `PAYDIFFCENTER`<span class="ty">int?</span> | Ödeme farkları masraf merkezi referansı<span class="en">Payment differences cost center reference</span> |
| 39 | `PROJECTREF`<span class="ty">int?</span> | Proje referansı<span class="en">Project reference</span> |
| 40 | `GUID`<span class="ty">varchar(37)?</span> | Kaydın genel benzersiz kimliği<span class="en">Globally unique record identifier</span> |
| 41 | `CARDTYPE`<span class="ty">smallint?</span> |  |

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `ACCOUNTREF` | [EMUHACC](LG_XXX_EMUHACC.md) | `LOGICALREF` |  |
| `CENTERREF` | [EMCENTER](LG_XXX_EMCENTER.md) | `LOGICALREF` |  |
| `SHFTGRPREF` | [WSGRPF](LG_XXX_WSGRPF.md) | `LOGICALREF` |  |
| `HOURDIFFACCREF` | [EMUHACC](LG_XXX_EMUHACC.md) | `LOGICALREF` |  |
| `HOURDIFFCENTER` | [EMCENTER](LG_XXX_EMCENTER.md) | `LOGICALREF` |  |
| `PAYDIFFACCREF` | [EMUHACC](LG_XXX_EMUHACC.md) | `LOGICALREF` |  |
| `PAYDIFFCENTER` | [EMCENTER](LG_XXX_EMCENTER.md) | `LOGICALREF` |  |
| `PROJECTREF` | [PROJECT](LG_XXX_PROJECT.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_WORKSTAT_I1 | evet | `LOGICALREF` |
| I021_WORKSTAT_I2 | evet | `CARDTYPE`, `CODE` |
| I021_WORKSTAT_I3 |  | `CARDTYPE`, `NAME` |
| I021_WORKSTAT_I4 | evet | `ACTIVE`, `CARDTYPE`, `CODE` |
| I021_WORKSTAT_I5 |  | `ACTIVE`, `CARDTYPE`, `NAME` |
