---
hide:
  - navigation
---

# CSROLL

<p class="lede">Çek/senet bordroları<span class="en">Cheque/promissory note rolls</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_CSROLL</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>80</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `CARDREF`<span class="ty">int?</span> | Cari hesap ya da banka hesabı referansı<span class="en">AR/AP account or bank account reference</span> |
| 3 | `CENTERREF`<span class="ty">int?</span> | Masraf merkezi referansı<span class="en">Cost center reference</span> |
| 4 | `ROLLNO`<span class="ty">varchar(9)?</span> | Bordro numarası<span class="en">Roll number</span> |
| 5 | `SPECODE`<span class="ty">varchar(11)?</span> | Özel kod<span class="en">Special code</span> |
| 6 | `CYPHCODE`<span class="ty">varchar(11)?</span> | Yetki kodu<span class="en">Authorization code</span> |
| 7 | `DATE_`<span class="ty">datetime?</span> | Tarih<span class="en">Date</span> |
| 8 | [`TRCODE`](#trcode)<span class="ty">smallint?</span> | Hareket türü<span class="en">Transaction type</span> |
| 9 | `BRANCH`<span class="ty">smallint?</span> | İşyeri numarası<span class="en">Division (branch) number</span> |
| 10 | `DEPARTMENT`<span class="ty">smallint?</span> | Bölüm numarası<span class="en">Department number</span> |
| 11 | `DESTBRANCH`<span class="ty">smallint?</span> | Hedef işyeri<span class="en">Target division</span> |
| 12 | `DESTDEPARTMENT`<span class="ty">smallint?</span> | Hedef bölüm<span class="en">Target department</span> |
| 13 | `CARDMD`<span class="ty">smallint?</span> | Kart modül numarası<span class="en">Card module number</span> |
| 14 | `PROCTYPE`<span class="ty">smallint?</span> | İşlem bordrosu türü<span class="en">Processing roll type</span> |
| 15 | `ONEPAYLINE`<span class="ty">smallint?</span> | (Ortalama) tek satırdaki ödeme<span class="en">(Average) payment on one line</span> |
| 16 | `FROMCASH`<span class="ty">smallint?</span> | Kasadan<span class="en">From cash register</span> |
| 17 | `ACCOUNTED`<span class="ty">smallint?</span> | Muhasebeleştirildi<span class="en">Posted to accounting</span> |
| 18 | `AVERAGEAGE`<span class="ty">int?</span> | Ortalama yaş<span class="en">Average age</span> |
| 19 | `DOCCNT`<span class="ty">smallint?</span> | Bordrodaki çek/senet sayısı<span class="en">Number of cheques/promissory notes in the roll</span> |
| 20 | `PRINTCNT`<span class="ty">smallint?</span> | Yazdırılma sayısı<span class="en">Print count</span> |
| 21 | `TOTAL`<span class="ty">float?</span> | Toplam tutar<span class="en">Total amount</span> |
| 22 | `TRCURR`<span class="ty">smallint?</span> | İşlem dövizi türü<span class="en">Transaction currency</span> |
| 23 | `TRRATE`<span class="ty">float?</span> | İşlem dövizi kuru<span class="en">Transaction currency rate</span> |
| 24 | `TRNET`<span class="ty">float?</span> | İşlem dövizi cinsinden net tutar<span class="en">Net amount in transaction currency</span> |
| 25 | `REPORTRATE`<span class="ty">float?</span> | Raporlama dövizi kuru<span class="en">Reporting currency rate</span> |
| 26 | `REPORTNET`<span class="ty">float?</span> | Raporlama dövizi cinsinden net tutar<span class="en">Net amount in reporting currency</span> |
| 27 | `GENEXP1`<span class="ty">varchar(51)?</span> | Genel açıklama 1<span class="en">General explanation 1</span> |
| 28 | `GENEXP2`<span class="ty">varchar(51)?</span> | Genel açıklama 2<span class="en">General explanation 2</span> |
| 29 | `GENEXP3`<span class="ty">varchar(51)?</span> | Genel açıklama 3<span class="en">General explanation 3</span> |
| 30 | `GENEXP4`<span class="ty">varchar(51)?</span> | Genel açıklama 4<span class="en">General explanation 4</span> |
| 31 | `GENEXP5`<span class="ty">varchar(51)?</span> | Genel açıklama 5<span class="en">General explanation 5</span> |
| 32 | `GENEXP6`<span class="ty">varchar(51)?</span> | Genel açıklama 6<span class="en">General explanation 6</span> |
| 33 | `ACCFICHEREF`<span class="ty">int?</span> | Muhasebe fişi referansı<span class="en">Accounting voucher reference</span> |
| 34 | `CASHTRANSREF`<span class="ty">int?</span> | Kasa hareketi referansı<span class="en">Cash transaction reference</span> |
| 35 | `ACCREF`<span class="ty">int?</span> | Muhasebe hesabı referansı<span class="en">GL account reference</span> |
| 36 | `CAPIBLOCK_CREATEDBY`<span class="ty">smallint?</span> | Kaydı oluşturan kullanıcı<span class="en">User who created the record</span> |
| 37 | `CAPIBLOCK_CREADEDDATE`<span class="ty">datetime?</span> | Oluşturma tarihi<span class="en">Creation date</span> |
| 38 | `CAPIBLOCK_CREATEDHOUR`<span class="ty">smallint?</span> | Oluşturma saati<span class="en">Creation hour</span> |
| 39 | `CAPIBLOCK_CREATEDMIN`<span class="ty">smallint?</span> | Oluşturma dakikası<span class="en">Creation minute</span> |
| 40 | `CAPIBLOCK_CREATEDSEC`<span class="ty">smallint?</span> | Oluşturma saniyesi<span class="en">Creation second</span> |
| 41 | `CAPIBLOCK_MODIFIEDBY`<span class="ty">smallint?</span> | Kaydı son değiştiren kullanıcı<span class="en">User who last modified the record</span> |
| 42 | `CAPIBLOCK_MODIFIEDDATE`<span class="ty">datetime?</span> | Son değişiklik tarihi<span class="en">Last modification date</span> |
| 43 | `CAPIBLOCK_MODIFIEDHOUR`<span class="ty">smallint?</span> | Son değişiklik saati<span class="en">Last modification hour</span> |
| 44 | `CAPIBLOCK_MODIFIEDMIN`<span class="ty">smallint?</span> | Son değişiklik dakikası<span class="en">Last modification minute</span> |
| 45 | `CAPIBLOCK_MODIFIEDSEC`<span class="ty">smallint?</span> | Son değişiklik saniyesi<span class="en">Last modification second</span> |
| 46 | `CANCELLED`<span class="ty">smallint?</span> | İptal edildi<span class="en">Cancelled</span> |
| 47 | `CANCELLEDACC`<span class="ty">smallint?</span> | Muhasebeleştirme iptal edildi<span class="en">Accounting posting cancelled</span> |
| 48 | `TRADINGGRP`<span class="ty">varchar(17)?</span> | Ticari işlem grubu<span class="en">Trading group</span> |
| 49 | `GENEXCTYP`<span class="ty">smallint?</span> |  |
| 50 | `LINEEXCTYP`<span class="ty">smallint?</span> |  |
| 51 | `TEXTINC`<span class="ty">smallint?</span> | Ek açıklama (metin) var<span class="en">Has attached text</span> |
| 52 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 53 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 54 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 55 | `WFSTATUS`<span class="ty">int?</span> | İş akışı durumu<span class="en">Workflow status</span> |
| 56 | `OPSTAT`<span class="ty">smallint?</span> | Hareket durumu<span class="en">Transaction status</span> |
| 57 | `INFIDX`<span class="ty">float?</span> | Enflasyon endeksi<span class="en">Inflation index</span> |
| 58 | `PROJECTREF`<span class="ty">int?</span> | Proje referansı<span class="en">Project reference</span> |
| 59 | `AFFECTCOLLATRL`<span class="ty">smallint?</span> | Teminat riskini etkiler<span class="en">Affects collateral risk</span> |
| 60 | `COLLATROLLREF`<span class="ty">int?</span> | Teminat bordrosu referansı<span class="en">Collateral slip reference</span> |
| 61 | `GRPFIRMTRANS`<span class="ty">smallint?</span> | Grup şirketleri arası işlem<span class="en">Intercompany (group company) transaction</span> |
| 62 | `AFFECTRISK`<span class="ty">smallint?</span> | Riski etkiler<span class="en">Affects risk</span> |
| 63 | `BNCREREF`<span class="ty">int?</span> |  |
| 64 | `ORGLOGOID`<span class="ty">varchar(25)?</span> |  |
| 65 | `FROMBANK`<span class="ty">smallint?</span> | Bankadan<span class="en">From bank</span> |
| 66 | `DEGACTIVE`<span class="ty">smallint?</span> |  |
| 67 | `DEGCURR`<span class="ty">smallint?</span> |  |
| 68 | `DEGCURRRATE`<span class="ty">float?</span> |  |
| 69 | `APPROVE`<span class="ty">smallint?</span> | Onay durumu<span class="en">Approval status</span> |
| 70 | `APPROVEDATE`<span class="ty">datetime?</span> | Onay tarihi<span class="en">Approval date</span> |
| 71 | `DEGACTIVE2`<span class="ty">smallint?</span> |  |
| 72 | `DEGCURR2`<span class="ty">smallint?</span> |  |
| 73 | `DEGCURRRATE2`<span class="ty">float?</span> |  |
| 74 | `SALESMANREF`<span class="ty">int?</span> | Satış elemanı referansı<span class="en">Salesperson reference</span> |
| 75 | `GUID`<span class="ty">varchar(37)?</span> | Kaydın genel benzersiz kimliği<span class="en">Globally unique record identifier</span> |
| 76 | `DOCDATE`<span class="ty">datetime?</span> | Belge tarihi<span class="en">Document date</span> |
| 77 | `PRINTDATE`<span class="ty">datetime?</span> | Yazdırılma tarihi<span class="en">Print date</span> |
| 78 | `DOCODE`<span class="ty">varchar(33)?</span> | Belge numarası<span class="en">Document number</span> |
| 79 | `STATUS`<span class="ty">smallint?</span> | Durum<span class="en">Status</span> |
| 80 | `FROMPARTIALCSPAY`<span class="ty">smallint?</span> |  |

## Kod değerleri

### TRCODE

*Çek/senet bordrosu türü. Tüm modüllerin kodları: [Fiş türleri](../fis-turleri.md#csroll-trcode).*

<div class="codes" markdown>

| Kod | Anlamı |
|---:|---|
| 1 | Çek girişi (müşteriden)<span class="en">Cheque receipt (from customer)</span> |
| 2 | Senet girişi (müşteriden)<span class="en">Promissory note receipt (from customer)</span> |
| 3 | Çek çıkışı (cari hesaba)<span class="en">Cheque issued to account</span> |
| 4 | Senet çıkışı (cari hesaba)<span class="en">Promissory note issued to account</span> |
| 5 | Çek çıkışı (bankaya tahsile)<span class="en">Cheque sent to bank for collection</span> |
| 6 | Senet çıkışı (bankaya tahsile)<span class="en">Promissory note sent to bank for collection</span> |
| 7 | Çek çıkışı (bankaya teminata)<span class="en">Cheque given to bank as collateral</span> |
| 8 | Senet çıkışı (bankaya teminata)<span class="en">Promissory note given to bank as collateral</span> |
| 9 | İşyerleri arası işlem bordrosu (müşteri çeki)<span class="en">Inter-division roll (customer cheque)</span> |
| 10 | İşyerleri arası işlem bordrosu (müşteri senedi)<span class="en">Inter-division roll (customer note)</span> |

</div>

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `CARDREF` | [CLCARD](LG_XXX_CLCARD.md) | `LOGICALREF` | TRCODE=01, 02, 03, 04, 09, 10, 11, 12 |
| `CARDREF` | [BANKACC](LG_XXX_BANKACC.md) | `LOGICALREF` | TRCODE=05, 06, 07, 08, |
| `CENTERREF` | [EMCENTER](LG_XXX_EMCENTER.md) | `LOGICALREF` |  |
| `ACCFICHEREF` | [EMFICHE](LG_XXX_YY_EMFICHE.md) | `LOGICALREF` |  |
| `CASHTRANSREF` | [KSLINES](LG_XXX_YY_KSLINES.md) | `LOGICALREF` |  |
| `ACCREF` | [EMUHACC](LG_XXX_EMUHACC.md) | `LOGICALREF` |  |
| `PROJECTREF` | [PROJECT](LG_XXX_PROJECT.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_CSROLL_I1 | evet | `LOGICALREF` |
| I021_06_CSROLL_I2 | evet | `TRCODE`, `ROLLNO` |
| I021_06_CSROLL_I3 | evet | `DATE_`, `TRCODE`, `ROLLNO` |
| I021_06_CSROLL_I4 |  | `ACCFICHEREF` |
| I021_06_CSROLL_I5 |  | `GUID` |
