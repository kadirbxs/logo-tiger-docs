---
hide:
  - navigation
---

# CAMPAIGN

<p class="lede">Kampanya kartları<span class="en">Campaign cards</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_CAMPAIGN</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>66</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `ACTIVE`<span class="ty">smallint?</span> | Kullanım durumu<span class="en">Usage status</span> |
| 3 | `CARDTYPE`<span class="ty">smallint?</span> | Kart türü<span class="en">Card type</span> |
| 4 | `CODE`<span class="ty">varchar(25)?</span> | Kod<span class="en">Code</span> |
| 5 | `NAME`<span class="ty">varchar(51)?</span> | Açıklama<span class="en">Description</span> |
| 6 | `SPECODE`<span class="ty">varchar(11)?</span> | Özel kod<span class="en">Special code</span> |
| 7 | `CYPHCODE`<span class="ty">varchar(11)?</span> | Yetki kodu<span class="en">Authorization code</span> |
| 8 | `BEGDATE`<span class="ty">datetime?</span> | Kampanya başlangıç tarihi<span class="en">Start date of campaign</span> |
| 9 | `ENDDATE`<span class="ty">datetime?</span> | Kampanya bitiş tarihi<span class="en">End date of campaign</span> |
| 10 | `PRIORITYGRP`<span class="ty">varchar(11)?</span> | Öncelik grubu<span class="en">Priority group</span> |
| 11 | `PRIORITY`<span class="ty">smallint?</span> | Öncelik<span class="en">Priority</span> |
| 12 | `DONTFIXLINES`<span class="ty">smallint?</span> | Kampanya koşullarını sağlayan malzeme satırları dağıtılabilir<span class="en">Material lines that realize campaign conditions can be distributed</span> |
| 13 | `CLIENTCODE`<span class="ty">varchar(17)?</span> | Cari hesap kodu<span class="en">Account receivable / payable code</span> |
| 14 | `CLSPECODE`<span class="ty">varchar(11)?</span> | Cari hesap özel kodu<span class="en">Account receivable / payable aux. code</span> |
| 15 | `TRADINGGRP`<span class="ty">varchar(17)?</span> | Ticari işlem grubu<span class="en">Trading group</span> |
| 16 | `PAYPLANCODE`<span class="ty">varchar(17)?</span> | Ödeme planı kodu<span class="en">Payment plan code</span> |
| 17 | `PPGROUPCODE`<span class="ty">varchar(11)?</span> | Ödeme planı grup kodu<span class="en">Payment plan group code</span> |
| 18 | `TOWNCODE`<span class="ty">varchar(13)?</span> | İlçe kodu<span class="en">Town code</span> |
| 19 | `DISTRICTCODE`<span class="ty">varchar(13)?</span> | Semt kodu<span class="en">District code</span> |
| 20 | `CITYCODE`<span class="ty">varchar(13)?</span> | Şehir kodu<span class="en">City code</span> |
| 21 | `COUNTRYCODE`<span class="ty">varchar(13)?</span> | Ülke kodu<span class="en">Country code</span> |
| 22 | `VARIABLEDEFS1`<span class="ty">varchar(251)?</span> | Değişken tanımı 1<span class="en">Variable definition 1</span> |
| 23 | `VARIABLEDEFS2`<span class="ty">varchar(251)?</span> | Değişken tanımı 2<span class="en">Variable definition 2</span> |
| 24 | `VARIABLEDEFS3`<span class="ty">varchar(251)?</span> | Değişken tanımı 3<span class="en">Variable definition 3</span> |
| 25 | `VARIABLEDEFS4`<span class="ty">varchar(251)?</span> | Değişken tanımı 4<span class="en">Variable definition 4</span> |
| 26 | `VARIABLEDEFS5`<span class="ty">varchar(251)?</span> | Değişken tanımı 5<span class="en">Variable definition 5</span> |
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
| 37 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 38 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 39 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 40 | `WFSTATUS`<span class="ty">int?</span> | İş akışı durumu<span class="en">Workflow status</span> |
| 41 | `ORGLOGOID`<span class="ty">varchar(25)?</span> |  |
| 42 | `DOCDOCODE`<span class="ty">varchar(33)?</span> |  |
| 43 | `DOCSPECODE`<span class="ty">varchar(11)?</span> | Belge özel kodu<span class="en">Document special code</span> |
| 44 | `DOCCYPHCODE`<span class="ty">varchar(11)?</span> |  |
| 45 | `CLSPECODE2`<span class="ty">varchar(11)?</span> | Cari hesap özel kodu 2<span class="en">Account special code 2</span> |
| 46 | `CLSPECODE3`<span class="ty">varchar(11)?</span> | Cari hesap özel kodu 3<span class="en">Account special code 3</span> |
| 47 | `CLSPECODE4`<span class="ty">varchar(11)?</span> | Cari hesap özel kodu 4<span class="en">Account special code 4</span> |
| 48 | `CLSPECODE5`<span class="ty">varchar(11)?</span> | Cari hesap özel kodu 5<span class="en">Account special code 5</span> |
| 49 | `CLCYPHCODE`<span class="ty">varchar(11)?</span> | Cari hesap yetki kodu<span class="en">Account authorization code</span> |
| 50 | `VARIABLEDEFS21`<span class="ty">varchar(251)?</span> |  |
| 51 | `VARIABLEDEFS22`<span class="ty">varchar(251)?</span> |  |
| 52 | `VARIABLEDEFS23`<span class="ty">varchar(251)?</span> |  |
| 53 | `VARIABLEDEFS24`<span class="ty">varchar(251)?</span> |  |
| 54 | `VARIABLEDEFS25`<span class="ty">varchar(251)?</span> |  |
| 55 | `CLAPPLYCOUNT`<span class="ty">smallint?</span> |  |
| 56 | `GUID`<span class="ty">varchar(37)?</span> | Kaydın genel benzersiz kimliği<span class="en">Globally unique record identifier</span> |
| 57 | `VARIABLEDEFS37`<span class="ty">varchar(251)?</span> |  |
| 58 | `VARIABLEDEFS36`<span class="ty">varchar(251)?</span> |  |
| 59 | `VARIABLEDEFS38`<span class="ty">varchar(251)?</span> |  |
| 60 | `VARIABLEDEFS310`<span class="ty">varchar(251)?</span> |  |
| 61 | `VARIABLEDEFS39`<span class="ty">varchar(251)?</span> |  |
| 62 | `VARIABLEDEFS32`<span class="ty">varchar(251)?</span> |  |
| 63 | `VARIABLEDEFS31`<span class="ty">varchar(251)?</span> |  |
| 64 | `VARIABLEDEFS33`<span class="ty">varchar(251)?</span> |  |
| 65 | `VARIABLEDEFS35`<span class="ty">varchar(251)?</span> |  |
| 66 | `VARIABLEDEFS34`<span class="ty">varchar(251)?</span> |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_CAMPAIGN_I1 | evet | `LOGICALREF` |
| I021_CAMPAIGN_I2 | evet | `CARDTYPE`, `CODE` |
| I021_CAMPAIGN_I3 |  | `CARDTYPE`, `NAME` |
| I021_CAMPAIGN_I4 | evet | `CARDTYPE`, `ACTIVE`, `CODE` |
| I021_CAMPAIGN_I5 |  | `CARDTYPE`, `ACTIVE`, `NAME` |
