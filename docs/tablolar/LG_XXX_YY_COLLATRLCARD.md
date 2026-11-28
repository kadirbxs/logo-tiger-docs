---
hide:
  - navigation
---

# COLLATRLCARD

<p class="lede">Teminat kartları<span class="en">Collateral cards</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_COLLATRLCARD</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>82</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `DOC`<span class="ty">smallint?</span> |  |
| 3 | `CURRSTAT`<span class="ty">smallint?</span> | Mevcut durum<span class="en">Current status</span> |
| 4 | `PORTFOYNO`<span class="ty">varchar(9)?</span> | Portföy numarası<span class="en">Portfolio number</span> |
| 5 | `PERIODIC`<span class="ty">smallint?</span> |  |
| 6 | `BEGDATE`<span class="ty">datetime?</span> | Başlangıç tarihi<span class="en">Start date</span> |
| 7 | `ENDDATE`<span class="ty">datetime?</span> | Bitiş tarihi<span class="en">End date</span> |
| 8 | `SPECODE`<span class="ty">varchar(11)?</span> | Özel kod<span class="en">Special code</span> |
| 9 | `CYPHCODE`<span class="ty">varchar(11)?</span> | Yetki kodu<span class="en">Authorization code</span> |
| 10 | `DOCODE`<span class="ty">varchar(33)?</span> | Belge numarası<span class="en">Document number</span> |
| 11 | `COLLATRLTYPE`<span class="ty">smallint?</span> | Teminat türü<span class="en">Collateral type</span> |
| 12 | `COLLUSETYPE`<span class="ty">smallint?</span> |  |
| 13 | `PROJECTREF`<span class="ty">int?</span> | Proje referansı<span class="en">Project reference</span> |
| 14 | `BANKREF`<span class="ty">int?</span> | Banka referansı<span class="en">Bank reference</span> |
| 15 | `BANKPROCTYPE`<span class="ty">smallint?</span> |  |
| 16 | `CLCARDREF`<span class="ty">int?</span> | Cari hesap referansı<span class="en">Account reference</span> |
| 17 | `CLBANKNAME`<span class="ty">varchar(21)?</span> | Cari hesap banka adı<span class="en">Account's bank name</span> |
| 18 | `CLBANKBRANCH`<span class="ty">varchar(51)?</span> | Cari hesap banka şubesi<span class="en">Account's bank branch</span> |
| 19 | `CLBANKACCNO`<span class="ty">varchar(51)?</span> | Cari hesap banka hesap numarası<span class="en">Account's bank account number</span> |
| 20 | `LINEEXCTYP`<span class="ty">smallint?</span> |  |
| 21 | `TEXTINC`<span class="ty">smallint?</span> | Ek açıklama (metin) var<span class="en">Has attached text</span> |
| 22 | `AMOUNT`<span class="ty">float?</span> | Tutar<span class="en">Amount</span> |
| 23 | `TRCURR`<span class="ty">smallint?</span> | İşlem dövizi türü<span class="en">Transaction currency</span> |
| 24 | `TRRATE`<span class="ty">float?</span> | İşlem dövizi kuru<span class="en">Transaction currency rate</span> |
| 25 | `TRNET`<span class="ty">float?</span> | İşlem dövizi cinsinden net tutar<span class="en">Net amount in transaction currency</span> |
| 26 | `REPORTRATE`<span class="ty">float?</span> | Raporlama dövizi kuru<span class="en">Reporting currency rate</span> |
| 27 | `REPORTNET`<span class="ty">float?</span> | Raporlama dövizi cinsinden net tutar<span class="en">Net amount in reporting currency</span> |
| 28 | `COMMTYPE`<span class="ty">smallint?</span> | Komisyon türü<span class="en">Commission type</span> |
| 29 | `COMMRATE`<span class="ty">float?</span> | Komisyon oranı<span class="en">Commission rate</span> |
| 30 | `COMMAMOUNT`<span class="ty">float?</span> | Komisyon tutarı<span class="en">Commission amount</span> |
| 31 | `BSMV`<span class="ty">float?</span> |  |
| 32 | `STAMPTAX`<span class="ty">float?</span> | Damga vergisi<span class="en">Stamp tax</span> |
| 33 | `CANCELLED`<span class="ty">smallint?</span> | İptal edildi<span class="en">Cancelled</span> |
| 34 | `RISKFACTOR`<span class="ty">float?</span> | Risk faktörü<span class="en">Risk factor</span> |
| 35 | `DEFINITION_`<span class="ty">varchar(51)?</span> | Açıklama<span class="en">Description</span> |
| 36 | `OWING`<span class="ty">varchar(201)?</span> | Borçlu<span class="en">Debtor</span> |
| 37 | `SERINO`<span class="ty">varchar(31)?</span> |  |
| 38 | `MUHABIR`<span class="ty">varchar(31)?</span> | Muhabir<span class="en">Correspondent</span> |
| 39 | `BRANCH`<span class="ty">smallint?</span> | İşyeri numarası<span class="en">Division (branch) number</span> |
| 40 | `DEPARTMENT`<span class="ty">smallint?</span> | Bölüm numarası<span class="en">Department number</span> |
| 41 | `CITY`<span class="ty">varchar(51)?</span> | Şehir<span class="en">City</span> |
| 42 | `KEFIL`<span class="ty">varchar(31)?</span> | Kefil<span class="en">Guarantor</span> |
| 43 | `STAMPAMOUNT`<span class="ty">float?</span> |  |
| 44 | `COMPAYOWNER`<span class="ty">smallint?</span> |  |
| 45 | `COMPAYBANKREF`<span class="ty">int?</span> |  |
| 46 | `MORTGTYPE`<span class="ty">varchar(17)?</span> | İpotek türü<span class="en">Mortgage type</span> |
| 47 | `MORTGRANK`<span class="ty">varchar(17)?</span> | İpotek derecesi<span class="en">Mortgage rank</span> |
| 48 | `MORTGYEVMINO`<span class="ty">varchar(17)?</span> | Tapu yevmiye numarası<span class="en">Land registry journal number</span> |
| 49 | `MORTGCILTNO`<span class="ty">varchar(17)?</span> | Tapu cilt numarası<span class="en">Land registry volume number</span> |
| 50 | `MORTGPAGENO`<span class="ty">varchar(17)?</span> | Tapu sayfa numarası<span class="en">Land registry page number</span> |
| 51 | `MORTGLINENO`<span class="ty">varchar(17)?</span> |  |
| 52 | `MORTGDATE`<span class="ty">datetime?</span> | İpotek tarihi<span class="en">Mortgage date</span> |
| 53 | `MORTGPAFTANO`<span class="ty">varchar(17)?</span> | Pafta numarası<span class="en">Map sheet (pafta) number</span> |
| 54 | `MORTGADANO`<span class="ty">varchar(17)?</span> | İpotek ada numarası<span class="en">Mortgage block (ada) number</span> |
| 55 | `MORTGPARSELNO`<span class="ty">varchar(17)?</span> | Parsel numarası<span class="en">Parcel number</span> |
| 56 | `MORTGAREA`<span class="ty">varchar(17)?</span> | İpotekli taşınmazın yüzölçümü<span class="en">Area of mortgaged property</span> |
| 57 | `MORTGBUILDAMNT`<span class="ty">varchar(17)?</span> |  |
| 58 | `MORTGBLOCKNO`<span class="ty">varchar(17)?</span> | İpotekli taşınmazın blok numarası<span class="en">Building block number of mortgaged property</span> |
| 59 | `MORTGLAYERNO`<span class="ty">varchar(17)?</span> | Kat numarası<span class="en">Floor number</span> |
| 60 | `MORTGINDPARTNO`<span class="ty">varchar(17)?</span> | Bağımsız bölüm numarası<span class="en">Independent unit number</span> |
| 61 | `MORTGADDR1`<span class="ty">varchar(51)?</span> | İpotek adresi 1<span class="en">Mortgage address 1</span> |
| 62 | `MORTGADDR2`<span class="ty">varchar(51)?</span> | İpotek adresi 2<span class="en">Mortgage address 2</span> |
| 63 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 64 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 65 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 66 | `CAPIBLOCK_CREATEDBY`<span class="ty">smallint?</span> | Kaydı oluşturan kullanıcı<span class="en">User who created the record</span> |
| 67 | `CAPIBLOCK_CREADEDDATE`<span class="ty">datetime?</span> | Oluşturma tarihi<span class="en">Creation date</span> |
| 68 | `CAPIBLOCK_CREATEDHOUR`<span class="ty">smallint?</span> | Oluşturma saati<span class="en">Creation hour</span> |
| 69 | `CAPIBLOCK_CREATEDMIN`<span class="ty">smallint?</span> | Oluşturma dakikası<span class="en">Creation minute</span> |
| 70 | `CAPIBLOCK_CREATEDSEC`<span class="ty">smallint?</span> | Oluşturma saniyesi<span class="en">Creation second</span> |
| 71 | `CAPIBLOCK_MODIFIEDBY`<span class="ty">smallint?</span> | Kaydı son değiştiren kullanıcı<span class="en">User who last modified the record</span> |
| 72 | `CAPIBLOCK_MODIFIEDDATE`<span class="ty">datetime?</span> | Son değişiklik tarihi<span class="en">Last modification date</span> |
| 73 | `CAPIBLOCK_MODIFIEDHOUR`<span class="ty">smallint?</span> | Son değişiklik saati<span class="en">Last modification hour</span> |
| 74 | `CAPIBLOCK_MODIFIEDMIN`<span class="ty">smallint?</span> | Son değişiklik dakikası<span class="en">Last modification minute</span> |
| 75 | `CAPIBLOCK_MODIFIEDSEC`<span class="ty">smallint?</span> | Son değişiklik saniyesi<span class="en">Last modification second</span> |
| 76 | `REPAYPLANREF`<span class="ty">int?</span> | Geri ödeme planı referansı<span class="en">Repayment plan reference</span> |
| 77 | `DEVIR`<span class="ty">smallint?</span> | Devir<span class="en">Carry-over</span> |
| 78 | `GUID`<span class="ty">varchar(37)?</span> | Kaydın genel benzersiz kimliği<span class="en">Globally unique record identifier</span> |
| 79 | `PRINTCNT`<span class="ty">smallint?</span> | Yazdırılma sayısı<span class="en">Print count</span> |
| 80 | `PRINTDATE`<span class="ty">datetime?</span> | Yazdırılma tarihi<span class="en">Print date</span> |
| 81 | `EXCSTAMPTAX`<span class="ty">smallint?</span> |  |
| 82 | `BSMVTAX`<span class="ty">smallint?</span> |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_COLLATRLCARD_I1 | evet | `LOGICALREF` |
| I021_06_COLLATRLCARD_I2 | evet | `DOC`, `PORTFOYNO` |
| I021_06_COLLATRLCARD_I3 |  | `DOC`, `ENDDATE` |
| I021_06_COLLATRLCARD_I4 |  | `DOC`, `SERINO` |
| I021_06_COLLATRLCARD_I5 |  | `BEGDATE` |
