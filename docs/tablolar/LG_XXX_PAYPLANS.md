---
hide:
  - navigation
---

# PAYPLANS

<p class="lede">Ödeme planları<span class="en">Payment plans</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_PAYPLANS</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>33</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `CODE`<span class="ty">varchar(17)?</span> | Ödeme planı kodu<span class="en">Payment plan code</span> |
| 3 | `DEFINITION_`<span class="ty">varchar(201)?</span> | Ödeme planı açıklaması<span class="en">Payment plan description</span> |
| 4 | `SPECODE`<span class="ty">varchar(11)?</span> | Özel kod<span class="en">Special code</span> |
| 5 | `CYPHCODE`<span class="ty">varchar(11)?</span> | Yetki kodu<span class="en">Authorization code</span> |
| 6 | `EARLYINTEREST`<span class="ty">float?</span> | Erken ödeme faizi<span class="en">Prepayment interest</span> |
| 7 | `LATEINTEREST`<span class="ty">float?</span> | Geç ödeme faizi<span class="en">Late payment interest</span> |
| 8 | `COUNTER`<span class="ty">int?</span> |  |
| 9 | `WRKDAYS`<span class="ty">smallint?</span> | Çalışma günleri<span class="en">Working days</span> |
| 10 | `CAPIBLOCK_CREATEDBY`<span class="ty">smallint?</span> | Kaydı oluşturan kullanıcı<span class="en">User who created the record</span> |
| 11 | `CAPIBLOCK_CREADEDDATE`<span class="ty">datetime?</span> | Oluşturma tarihi<span class="en">Creation date</span> |
| 12 | `CAPIBLOCK_CREATEDHOUR`<span class="ty">smallint?</span> | Oluşturma saati<span class="en">Creation hour</span> |
| 13 | `CAPIBLOCK_CREATEDMIN`<span class="ty">smallint?</span> | Oluşturma dakikası<span class="en">Creation minute</span> |
| 14 | `CAPIBLOCK_CREATEDSEC`<span class="ty">smallint?</span> | Oluşturma saniyesi<span class="en">Creation second</span> |
| 15 | `CAPIBLOCK_MODIFIEDBY`<span class="ty">smallint?</span> | Kaydı son değiştiren kullanıcı<span class="en">User who last modified the record</span> |
| 16 | `CAPIBLOCK_MODIFIEDDATE`<span class="ty">datetime?</span> | Son değişiklik tarihi<span class="en">Last modification date</span> |
| 17 | `CAPIBLOCK_MODIFIEDHOUR`<span class="ty">smallint?</span> | Son değişiklik saati<span class="en">Last modification hour</span> |
| 18 | `CAPIBLOCK_MODIFIEDMIN`<span class="ty">smallint?</span> | Son değişiklik dakikası<span class="en">Last modification minute</span> |
| 19 | `CAPIBLOCK_MODIFIEDSEC`<span class="ty">smallint?</span> | Son değişiklik saniyesi<span class="en">Last modification second</span> |
| 20 | `ACTIVE`<span class="ty">smallint?</span> | Kullanım durumu<span class="en">Usage status</span> |
| 21 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 22 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 23 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 24 | `WFSTATUS`<span class="ty">int?</span> | İş akışı durumu<span class="en">Workflow status</span> |
| 25 | `PPGROUPCODE`<span class="ty">varchar(17)?</span> | Ödeme planı grup kodu<span class="en">Payment plan group code</span> |
| 26 | `PPGROUPREF`<span class="ty">int?</span> | Ödeme planı grup referansı<span class="en">Payment plan group reference</span> |
| 27 | `BANKACCREF`<span class="ty">int?</span> | Banka hesabı referansı<span class="en">Bank account reference</span> |
| 28 | `DEFINITION2`<span class="ty">varchar(201)?</span> | Açıklama 2<span class="en">Description 2</span> |
| 29 | `GLOBALCODE`<span class="ty">varchar(11)?</span> | Global kod<span class="en">Global code</span> |
| 30 | `SEPDAYS`<span class="ty">smallint?</span> |  |
| 31 | `LASTDAYMONTH`<span class="ty">smallint?</span> |  |
| 32 | `WRKWEEKS`<span class="ty">smallint?</span> |  |
| 33 | `ISINCHOLIDAY`<span class="ty">smallint?</span> |  |

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `PPGROUPREF` | [PAYPLANS](LG_XXX_PAYPLANS.md) | `LOGICALREF` |  |
| `BANKACCREF` | [BANKACC](LG_XXX_BANKACC.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_PAYPLANS_I1 | evet | `LOGICALREF` |
| I021_PAYPLANS_I2 | evet | `CODE` |
| I021_PAYPLANS_I3 | evet | `ACTIVE`, `CODE` |
| I021_PAYPLANS_I4 |  | `BANKACCREF` |
