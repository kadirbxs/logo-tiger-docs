---
hide:
  - navigation
---

# BANKACC

<p class="lede">Banka hesapları<span class="en">Bank accounts</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_BANKACC</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>60</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `CARDTYPE`<span class="ty">smallint?</span> | Kart türü<span class="en">Card type</span> |
| 3 | `CODE`<span class="ty">varchar(17)?</span> | Banka hesap kodu<span class="en">Bank account code</span> |
| 4 | `DEFINITION_`<span class="ty">varchar(51)?</span> | Banka hesabı adı<span class="en">Bank account name</span> |
| 5 | `SPECODE`<span class="ty">varchar(11)?</span> | Özel kod<span class="en">Special code</span> |
| 6 | `CYPHCODE`<span class="ty">varchar(11)?</span> | Yetki kodu<span class="en">Authorization code</span> |
| 7 | `BANKREF`<span class="ty">int?</span> | Banka referansı<span class="en">Bank reference</span> |
| 8 | `CHECKMARGIN`<span class="ty">float?</span> | Çek kredi marjı<span class="en">Check loan margin</span> |
| 9 | `NOTEMARGIN`<span class="ty">float?</span> | Senet kredi marjı<span class="en">P. note loan margin</span> |
| 10 | `CHECKLIMIT`<span class="ty">float?</span> | Çek kredi limiti<span class="en">Check loan limit</span> |
| 11 | `NOTELIMIT`<span class="ty">float?</span> | Senet kredi limiti<span class="en">P. note loan limit</span> |
| 12 | `CUSTINTEREST`<span class="ty">float?</span> | Cari hesap faizi<span class="en">Current account interest</span> |
| 13 | `SKINTEREST`<span class="ty">float?</span> | Senet karşılığı kredi faiz oranı (aylık)<span class="en">Interest rate of loan against promissory notes (monthly)</span> |
| 14 | `CKINTEREST`<span class="ty">float?</span> | Çek karşılığı kredi faiz oranı (aylık)<span class="en">Interest rate of loan against cheques (monthly)</span> |
| 15 | `STOPAJPER`<span class="ty">float?</span> | Stopaj oranı<span class="en">Withholding tax rate</span> |
| 16 | `FONPER`<span class="ty">float?</span> | Fon oranı<span class="en">Fund rate</span> |
| 17 | `CURRENCY`<span class="ty">smallint?</span> | Hesap para birimi<span class="en">Account currency</span> |
| 18 | `EXTENREF`<span class="ty">int?</span> |  |
| 19 | `CAPIBLOCK_CREATEDBY`<span class="ty">smallint?</span> | Kaydı oluşturan kullanıcı<span class="en">User who created the record</span> |
| 20 | `CAPIBLOCK_CREADEDDATE`<span class="ty">datetime?</span> | Oluşturma tarihi<span class="en">Creation date</span> |
| 21 | `CAPIBLOCK_CREATEDHOUR`<span class="ty">smallint?</span> | Oluşturma saati<span class="en">Creation hour</span> |
| 22 | `CAPIBLOCK_CREATEDMIN`<span class="ty">smallint?</span> | Oluşturma dakikası<span class="en">Creation minute</span> |
| 23 | `CAPIBLOCK_CREATEDSEC`<span class="ty">smallint?</span> | Oluşturma saniyesi<span class="en">Creation second</span> |
| 24 | `CAPIBLOCK_MODIFIEDBY`<span class="ty">smallint?</span> | Kaydı son değiştiren kullanıcı<span class="en">User who last modified the record</span> |
| 25 | `CAPIBLOCK_MODIFIEDDATE`<span class="ty">datetime?</span> | Son değişiklik tarihi<span class="en">Last modification date</span> |
| 26 | `CAPIBLOCK_MODIFIEDHOUR`<span class="ty">smallint?</span> | Son değişiklik saati<span class="en">Last modification hour</span> |
| 27 | `CAPIBLOCK_MODIFIEDMIN`<span class="ty">smallint?</span> | Son değişiklik dakikası<span class="en">Last modification minute</span> |
| 28 | `CAPIBLOCK_MODIFIEDSEC`<span class="ty">smallint?</span> | Son değişiklik saniyesi<span class="en">Last modification second</span> |
| 29 | `ACTIVE`<span class="ty">smallint?</span> | Kullanım durumu<span class="en">Usage status</span> |
| 30 | `ACCOUNTNO`<span class="ty">varchar(51)?</span> | Banka hesap numarası<span class="en">Bank account number</span> |
| 31 | `TEXTINC`<span class="ty">smallint?</span> | Ek açıklama (metin) var<span class="en">Has attached text</span> |
| 32 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 33 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 34 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 35 | `WFSTATUS`<span class="ty">int?</span> | İş akışı durumu<span class="en">Workflow status</span> |
| 36 | `KKUSAGE`<span class="ty">smallint?</span> | Kredi kartı hareketlerinde kullanılır<span class="en">Used in credit card transactions</span> |
| 37 | `COLLATRLLIMIT`<span class="ty">float?</span> | Teminat limiti<span class="en">Collateral limit</span> |
| 38 | `CURRATETYPE`<span class="ty">smallint?</span> | Kur türü<span class="en">Exchange rate type</span> |
| 39 | `WTHCLTRLINTEREST`<span class="ty">float?</span> |  |
| 40 | `WTHCLTRLLIMIT`<span class="ty">float?</span> |  |
| 41 | `USEDINPERIODS`<span class="ty">smallint?</span> |  |
| 42 | `IBAN`<span class="ty">varchar(51)?</span> | IBAN numarası<span class="en">IBAN</span> |
| 43 | `CUTOFFDAY`<span class="ty">smallint?</span> | Hesap kesim günü<span class="en">Statement cut-off day</span> |
| 44 | `LASTPAYMENTDAY`<span class="ty">smallint?</span> | Son ödeme günü<span class="en">Last payment day</span> |
| 45 | `CREDITCARDLIMIT`<span class="ty">float?</span> | Kredi kartı limiti<span class="en">Credit card limit</span> |
| 46 | `CREDITCARDNO`<span class="ty">varchar(25)?</span> | Kredi kartı numarası<span class="en">Credit card number</span> |
| 47 | `GLBBANKBRANCH`<span class="ty">varchar(17)?</span> |  |
| 48 | `DEFBNACCREF`<span class="ty">int?</span> |  |
| 49 | `GUID`<span class="ty">varchar(37)?</span> | Kaydın genel benzersiz kimliği<span class="en">Globally unique record identifier</span> |
| 50 | `BATCHNUM`<span class="ty">varchar(17)?</span> |  |
| 51 | `POSTERMINALNUM`<span class="ty">varchar(31)?</span> | POS terminal numarası<span class="en">POS terminal number</span> |
| 52 | `DEFKSREF`<span class="ty">int?</span> |  |
| 53 | `POSTERMINALNUMUSE2`<span class="ty">smallint?</span> |  |
| 54 | `BRANCH`<span class="ty">smallint?</span> | İşyeri numarası<span class="en">Division (branch) number</span> |
| 55 | `VATACC`<span class="ty">smallint?</span> |  |
| 56 | `ISPRECIOUSMETAL`<span class="ty">smallint?</span> | Kıymetli maden hesabı<span class="en">Precious metal account</span> |
| 57 | `POSTERMINALNUM2`<span class="ty">varchar(31)?</span> | POS terminal numarası 2<span class="en">POS terminal number 2</span> |
| 58 | `POSTERMINALNUMUSE1`<span class="ty">smallint?</span> |  |
| 59 | `EXPBNACCREF`<span class="ty">int?</span> |  |
| 60 | `CRDTCRDEXPDATE`<span class="ty">datetime?</span> | Kredi kartı son kullanma tarihi<span class="en">Credit card expiry date</span> |

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `BANKREF` | [BNCARD](LG_XXX_BNCARD.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_BANKACC_I1 | evet | `LOGICALREF` |
| I021_BANKACC_I2 | evet | `BANKREF`, `CARDTYPE`, `CODE` |
| I021_BANKACC_I3 | evet | `CARDTYPE`, `CODE` |
| I021_BANKACC_I4 | evet | `BANKREF`, `ACTIVE`, `CARDTYPE`, `CODE` |
| I021_BANKACC_I5 |  | `ACTIVE`, `CARDTYPE`, `CODE` |
| I021_BANKACC_I6 |  | `ACCOUNTNO` |
| I021_BANKACC_I7 |  | `GUID` |
