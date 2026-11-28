---
hide:
  - navigation
---

# CREDITLETTERS

<p class="lede">Akreditifler<span class="en">Letters of credit</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_CREDITLETTERS</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>72</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `TYP`<span class="ty">smallint?</span> |  |
| 3 | `LETTERNR`<span class="ty">varchar(33)?</span> | Akreditif numarası<span class="en">Letter of credit number</span> |
| 4 | `ISSUEDATE`<span class="ty">datetime?</span> | Düzenleme tarihi<span class="en">Issue date</span> |
| 5 | `DUEDATE`<span class="ty">datetime?</span> | Vade tarihi<span class="en">Due date</span> |
| 6 | `DOCDELIVERYDATE`<span class="ty">datetime?</span> | Belge teslim tarihi<span class="en">Document delivery date</span> |
| 7 | `POLICYDUE`<span class="ty">datetime?</span> |  |
| 8 | `SPECODE`<span class="ty">varchar(11)?</span> | Özel kod<span class="en">Special code</span> |
| 9 | `CYPHCODE`<span class="ty">varchar(11)?</span> | Yetki kodu<span class="en">Authorization code</span> |
| 10 | `EXPLAIN`<span class="ty">varchar(51)?</span> | Açıklama<span class="en">Explanation</span> |
| 11 | `EXIMFICHEREF`<span class="ty">int?</span> |  |
| 12 | `CURRENCYTYPE`<span class="ty">smallint?</span> | Döviz türü<span class="en">Currency type</span> |
| 13 | `CURRENCYRATE`<span class="ty">float?</span> | Kur<span class="en">Exchange rate</span> |
| 14 | `CURRTOTAL`<span class="ty">float?</span> |  |
| 15 | `REPORTRATE`<span class="ty">float?</span> | Raporlama dövizi kuru<span class="en">Reporting currency rate</span> |
| 16 | `REPORTNET`<span class="ty">float?</span> | Raporlama dövizi cinsinden net tutar<span class="en">Net amount in reporting currency</span> |
| 17 | `TOTAL`<span class="ty">float?</span> | Toplam<span class="en">Total</span> |
| 18 | `SENDLTDFLAG`<span class="ty">smallint?</span> |  |
| 19 | `TRANSFERFLAG`<span class="ty">smallint?</span> |  |
| 20 | `RETURNFLAG`<span class="ty">smallint?</span> |  |
| 21 | `CONFIRMFLAG`<span class="ty">smallint?</span> | Teyitli<span class="en">Confirmed</span> |
| 22 | `INSURANCERANGE`<span class="ty">smallint?</span> |  |
| 23 | `USAGETYPE`<span class="ty">smallint?</span> |  |
| 24 | `BANKREF`<span class="ty">int?</span> | Banka referansı<span class="en">Bank reference</span> |
| 25 | `BNACCREF`<span class="ty">int?</span> | Banka hesabı referansı<span class="en">Bank account reference</span> |
| 26 | `REFERENCENR`<span class="ty">varchar(51)?</span> | Referans numarası<span class="en">Reference number</span> |
| 27 | `INFOBANKNAME`<span class="ty">varchar(51)?</span> |  |
| 28 | `INFOBANKADDR1`<span class="ty">varchar(51)?</span> |  |
| 29 | `INFOBANKADDR2`<span class="ty">varchar(51)?</span> |  |
| 30 | `CONFBANKNAME`<span class="ty">varchar(51)?</span> | Teyit bankası adı<span class="en">Confirming bank name</span> |
| 31 | `CONFBANKADDR1`<span class="ty">varchar(51)?</span> | Teyit bankası adresi 1<span class="en">Confirming bank address 1</span> |
| 32 | `CONFBANKADDR2`<span class="ty">varchar(51)?</span> | Teyit bankası adresi 2<span class="en">Confirming bank address 2</span> |
| 33 | `PAYMENTTYPE`<span class="ty">smallint?</span> | Ödeme türü<span class="en">Payment type</span> |
| 34 | `RAMSBANKNAME`<span class="ty">varchar(51)?</span> |  |
| 35 | `RAMSBANKADDR1`<span class="ty">varchar(51)?</span> |  |
| 36 | `RAMSBANKADDR2`<span class="ty">varchar(51)?</span> |  |
| 37 | `EXPINFLAG`<span class="ty">smallint?</span> |  |
| 38 | `EXPOUTFLAG`<span class="ty">smallint?</span> |  |
| 39 | `INFOBANKCOMMFLAG`<span class="ty">smallint?</span> |  |
| 40 | `COMMASTBANK`<span class="ty">float?</span> |  |
| 41 | `COMINFOBANK`<span class="ty">float?</span> |  |
| 42 | `DELIVERYPLACE`<span class="ty">varchar(51)?</span> | Teslim yeri<span class="en">Delivery place</span> |
| 43 | `DELIVERYDATE`<span class="ty">datetime?</span> | Teslim tarihi<span class="en">Delivery date</span> |
| 44 | `DELIVERYADDR`<span class="ty">varchar(51)?</span> | Teslim adresi<span class="en">Delivery address</span> |
| 45 | `CAPIBLOCK_CREATEDBY`<span class="ty">smallint?</span> | Kaydı oluşturan kullanıcı<span class="en">User who created the record</span> |
| 46 | `CAPIBLOCK_CREADEDDATE`<span class="ty">datetime?</span> | Oluşturma tarihi<span class="en">Creation date</span> |
| 47 | `CAPIBLOCK_CREATEDHOUR`<span class="ty">smallint?</span> | Oluşturma saati<span class="en">Creation hour</span> |
| 48 | `CAPIBLOCK_CREATEDMIN`<span class="ty">smallint?</span> | Oluşturma dakikası<span class="en">Creation minute</span> |
| 49 | `CAPIBLOCK_CREATEDSEC`<span class="ty">smallint?</span> | Oluşturma saniyesi<span class="en">Creation second</span> |
| 50 | `CAPIBLOCK_MODIFIEDBY`<span class="ty">smallint?</span> | Kaydı son değiştiren kullanıcı<span class="en">User who last modified the record</span> |
| 51 | `CAPIBLOCK_MODIFIEDDATE`<span class="ty">datetime?</span> | Son değişiklik tarihi<span class="en">Last modification date</span> |
| 52 | `CAPIBLOCK_MODIFIEDHOUR`<span class="ty">smallint?</span> | Son değişiklik saati<span class="en">Last modification hour</span> |
| 53 | `CAPIBLOCK_MODIFIEDMIN`<span class="ty">smallint?</span> | Son değişiklik dakikası<span class="en">Last modification minute</span> |
| 54 | `CAPIBLOCK_MODIFIEDSEC`<span class="ty">smallint?</span> | Son değişiklik saniyesi<span class="en">Last modification second</span> |
| 55 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 56 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 57 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 58 | `CREDITREF`<span class="ty">int?</span> |  |
| 59 | `CREDITTOTAL`<span class="ty">float?</span> |  |
| 60 | `CREDITCRATE`<span class="ty">float?</span> |  |
| 61 | `FRGTYPCOD`<span class="ty">varchar(13)?</span> | Taşıma türü kodu<span class="en">Transport type code</span> |
| 62 | `STATUS`<span class="ty">smallint?</span> | Durum<span class="en">Status</span> |
| 63 | `REVOLVING`<span class="ty">smallint?</span> | Rotatif akreditif<span class="en">Revolving letter of credit</span> |
| 64 | `BACKTOBACK`<span class="ty">smallint?</span> | Back-to-back akreditif<span class="en">Back-to-back letter of credit</span> |
| 65 | `STANDBY`<span class="ty">smallint?</span> |  |
| 66 | `REDCLAUSE`<span class="ty">smallint?</span> | Kırmızı şartlı akreditif<span class="en">Red clause letter of credit</span> |
| 67 | `GREENCLAUSE`<span class="ty">smallint?</span> | Yeşil şartlı (green clause)<span class="en">Green clause</span> |
| 68 | `TEXTINC`<span class="ty">smallint?</span> | Ek açıklama (metin) var<span class="en">Has attached text</span> |
| 69 | `GUID`<span class="ty">varchar(37)?</span> | Kaydın genel benzersiz kimliği<span class="en">Globally unique record identifier</span> |
| 70 | `INSTALLDATE`<span class="ty">datetime?</span> |  |
| 71 | `LASTINSTALLDATE`<span class="ty">datetime?</span> |  |
| 72 | `CLIENTREF`<span class="ty">int?</span> | Cari hesap referansı<span class="en">Account reference</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_CREDITLETTERS_I1 | evet | `LOGICALREF` |
| I021_CREDITLETTERS_I2 | evet | `TYP`, `LETTERNR` |
