---
hide:
  - navigation
---

# CLFICHE

<p class="lede">Cari hesap fişleri<span class="en">Customer/vendor account slips</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_CLFICHE</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>83</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `FICHENO`<span class="ty">varchar(17)?</span> | Fiş numarası<span class="en">Voucher number</span> |
| 3 | `DATE_`<span class="ty">datetime?</span> | Tarih<span class="en">Date</span> |
| 4 | `DOCODE`<span class="ty">varchar(33)?</span> | Belge numarası<span class="en">Document number</span> |
| 5 | [`TRCODE`](#trcode)<span class="ty">smallint?</span> | Fiş türü<span class="en">Voucher type</span> |
| 6 | `SPECCODE`<span class="ty">varchar(11)?</span> | Özel kod<span class="en">Special code</span> |
| 7 | `CYPHCODE`<span class="ty">varchar(11)?</span> | Yetki kodu<span class="en">Authorization code</span> |
| 8 | `BRANCH`<span class="ty">smallint?</span> | İşyeri numarası<span class="en">Division (branch) number</span> |
| 9 | `DEPARTMENT`<span class="ty">smallint?</span> | Bölüm numarası<span class="en">Department number</span> |
| 10 | `GENEXP1`<span class="ty">varchar(51)?</span> | Genel açıklama 1<span class="en">General explanation 1</span> |
| 11 | `GENEXP2`<span class="ty">varchar(51)?</span> | Genel açıklama 2<span class="en">General explanation 2</span> |
| 12 | `GENEXP3`<span class="ty">varchar(51)?</span> | Genel açıklama 3<span class="en">General explanation 3</span> |
| 13 | `GENEXP4`<span class="ty">varchar(51)?</span> | Genel açıklama 4<span class="en">General explanation 4</span> |
| 14 | `GENEXP5`<span class="ty">varchar(51)?</span> | Genel açıklama 5<span class="en">General explanation 5</span> |
| 15 | `GENEXP6`<span class="ty">varchar(51)?</span> | Genel açıklama 6<span class="en">General explanation 6</span> |
| 16 | `DEBIT`<span class="ty">float?</span> | Borç<span class="en">Debit</span> |
| 17 | `CREDIT`<span class="ty">float?</span> | Alacak<span class="en">Credit</span> |
| 18 | `REPDEBIT`<span class="ty">float?</span> | Borç (RD)<span class="en">Debit (reporting currency)</span> |
| 19 | `REPCREDIT`<span class="ty">float?</span> | Alacak (RD)<span class="en">Credit (reporting currency)</span> |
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
| 30 | `ACCOUNTED`<span class="ty">smallint?</span> | Muhasebeleştirildi<span class="en">Posted to accounting</span> |
| 31 | `INVOREF`<span class="ty">int?</span> | Cari hesap hareketi referansı<span class="en">Account transaction reference</span> |
| 32 | `CASHACCREF`<span class="ty">int?</span> | Kasa muhasebe hesabı referansı<span class="en">Cash register general ledger account reference</span> |
| 33 | `CASHCENREF`<span class="ty">int?</span> | Kasa masraf merkezi referansı<span class="en">Cash register cost center reference</span> |
| 34 | `PRINTCNT`<span class="ty">smallint?</span> | Yazdırılma sayısı<span class="en">Print count</span> |
| 35 | `CANCELLED`<span class="ty">smallint?</span> | İptal edildi<span class="en">Cancelled</span> |
| 36 | `CANCELLEDACC`<span class="ty">smallint?</span> | Muhasebeleştirme iptal edildi<span class="en">Accounting posting cancelled</span> |
| 37 | `ACCFICHEREF`<span class="ty">int?</span> | Muhasebe fişi referansı<span class="en">Accounting voucher reference</span> |
| 38 | `GENEXCTYP`<span class="ty">smallint?</span> |  |
| 39 | `LINEEXCTYP`<span class="ty">smallint?</span> |  |
| 40 | `TEXTINC`<span class="ty">smallint?</span> | Ek açıklama (metin) var<span class="en">Has attached text</span> |
| 41 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 42 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 43 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 44 | `WFSTATUS`<span class="ty">int?</span> | İş akışı durumu<span class="en">Workflow status</span> |
| 45 | `TIME`<span class="ty">int?</span> | Fiş saati<span class="en">Voucher time</span> |
| 46 | `CLCARDREF`<span class="ty">int?</span> | Cari hesap referansı<span class="en">Account reference</span> |
| 47 | `BANKACCREF`<span class="ty">int?</span> | Banka hesabı referansı<span class="en">Bank account reference</span> |
| 48 | `BNACCREF`<span class="ty">int?</span> | Banka muhasebe hesabı referansı<span class="en">Bank GL account reference</span> |
| 49 | `BNCENTERREF`<span class="ty">int?</span> | Banka masraf merkezi referansı<span class="en">Bank cost center reference</span> |
| 50 | `TRADINGGRP`<span class="ty">varchar(17)?</span> | Ticari işlem grubu<span class="en">Trading group</span> |
| 51 | `POSCOMMACCREF`<span class="ty">int?</span> | Hizmet komisyonu muhasebe hesabı referansı<span class="en">Service commission GL account reference</span> |
| 52 | `POSCOMMCENREF`<span class="ty">int?</span> | Hizmet komisyonu masraf merkezi referansı<span class="en">Service commission cost center reference</span> |
| 53 | `POINTCOMMACCREF`<span class="ty">int?</span> | Puan komisyonu muhasebe hesabı referansı<span class="en">Point commission GL account reference</span> |
| 54 | `POINTCOMMCENREF`<span class="ty">int?</span> | Puan komisyonu masraf merkezi referansı<span class="en">Point commission cost center reference</span> |
| 55 | `PROJECTREF`<span class="ty">int?</span> | Proje referansı<span class="en">Project reference</span> |
| 56 | `STATUS`<span class="ty">smallint?</span> | Durum<span class="en">Status</span> |
| 57 | `WFLOWCRDREF`<span class="ty">int?</span> |  |
| 58 | `ORGLOGOID`<span class="ty">varchar(25)?</span> |  |
| 59 | `AFFECTCOLLATRL`<span class="ty">smallint?</span> | Teminat riskini etkiler<span class="en">Affects collateral risk</span> |
| 60 | `GRPFIRMTRANS`<span class="ty">smallint?</span> | Grup şirketleri arası işlem<span class="en">Intercompany (group company) transaction</span> |
| 61 | `AFFECTRISK`<span class="ty">smallint?</span> | Riski etkiler<span class="en">Affects risk</span> |
| 62 | `POSTERMINALNR`<span class="ty">int?</span> | POS terminal numarası<span class="en">POS terminal number</span> |
| 63 | `POSTERMINALNUM`<span class="ty">varchar(31)?</span> | POS terminal numarası<span class="en">POS terminal number</span> |
| 64 | `APPROVE`<span class="ty">smallint?</span> | Onay durumu<span class="en">Approval status</span> |
| 65 | `APPROVEDATE`<span class="ty">datetime?</span> | Onay tarihi<span class="en">Approval date</span> |
| 66 | `SALESMANREF`<span class="ty">int?</span> | Satış elemanı referansı<span class="en">Salesperson reference</span> |
| 67 | `CSTRANSREF`<span class="ty">int?</span> | Çek/senet hareketi referansı<span class="en">Cheque/promissory note transaction reference</span> |
| 68 | `DOCDATE`<span class="ty">datetime?</span> | Belge tarihi<span class="en">Document date</span> |
| 69 | `GUID`<span class="ty">varchar(37)?</span> | Kaydın genel benzersiz kimliği<span class="en">Globally unique record identifier</span> |
| 70 | `DEVIR`<span class="ty">smallint?</span> | Devir<span class="en">Carry-over</span> |
| 71 | `PRINTDATE`<span class="ty">datetime?</span> | Yazdırılma tarihi<span class="en">Print date</span> |
| 72 | `FOREXIM`<span class="ty">smallint?</span> |  |
| 73 | `TYPECODE`<span class="ty">varchar(5)?</span> |  |
| 74 | `EINVOICE`<span class="ty">smallint?</span> | E-Fatura<span class="en">E-Invoice</span> |
| 75 | `HOUR_`<span class="ty">smallint?</span> | Saat<span class="en">Hour</span> |
| 76 | `MINUTE_`<span class="ty">smallint?</span> | Dakika<span class="en">Minute</span> |
| 77 | `DEDUCTCODE`<span class="ty">varchar(11)?</span> | Tevkifat kodu<span class="en">Withholding code</span> |
| 78 | `ELECTDOC`<span class="ty">smallint?</span> | Elektronik belge<span class="en">Electronic document</span> |
| 79 | `NOTIFYCRDREF`<span class="ty">int?</span> |  |
| 80 | `GIBACCFICHEREF`<span class="ty">int?</span> |  |
| 81 | `PARTIALCSPAYREF`<span class="ty">int?</span> |  |
| 82 | `GIBINCMTAXREF`<span class="ty">int?</span> |  |
| 83 | `EXIMVAT`<span class="ty">smallint?</span> |  |

## Kod değerleri

### TRCODE

*Cari hesap fişi türü. Tüm modüllerin kodları: [Fiş türleri](../fis-turleri.md#clfiche-trcode).*

<div class="codes" markdown>

| Kod | Anlamı |
|---:|---|
| 1 | Nakit tahsilat<span class="en">Cash collection</span> |
| 2 | Nakit ödeme<span class="en">Cash payment</span> |
| 3 | Borç dekontu<span class="en">Debit note</span> |
| 4 | Alacak dekontu<span class="en">Credit note</span> |
| 5 | Virman fişi<span class="en">Transfer slip</span> |
| 6 | Kur farkı fişi<span class="en">Exchange rate difference slip</span> |
| 14 | Açılış fişi<span class="en">Opening slip</span> |
| 45 | Verilen serbest meslek makbuzu<span class="en">Issued self-employment receipt</span> |
| 46 | Alınan serbest meslek makbuzu<span class="en">Received self-employment receipt</span> |
| 70 | Kredi kartı fişi<span class="en">Credit card slip</span> |
| 71 | Kredi kartı iade fişi<span class="en">Credit card refund slip</span> |
| 72 | Firma kredi kartı fişi<span class="en">Company credit card slip</span> |
| 73 | Firma kredi kartı iade fişi<span class="en">Company credit card refund slip</span> |

</div>

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `INVOREF` | [CLFLINE](LG_XXX_YY_CLFLINE.md) | `LOGICALREF` |  |
| `CASHACCREF` | [EMUHACC](LG_XXX_EMUHACC.md) | `LOGICALREF` |  |
| `CASHCENREF` | [EMCENTER](LG_XXX_EMCENTER.md) | `LOGICALREF` |  |
| `PROJECTREF` | [PROJECT](LG_XXX_PROJECT.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_CLFICHE_I1 | evet | `LOGICALREF` |
| I021_06_CLFICHE_I2 | evet | `TRCODE`, `FICHENO` |
| I021_06_CLFICHE_I3 |  | `DATE_`, `TRCODE`, `FICHENO` |
| I021_06_CLFICHE_I4 |  | `ACCFICHEREF` |
| I021_06_CLFICHE_I5 |  | `BANKACCREF` |
| I021_06_CLFICHE_I6 |  | `GUID` |
