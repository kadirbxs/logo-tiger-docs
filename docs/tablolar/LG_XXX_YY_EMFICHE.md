---
hide:
  - navigation
---

# EMFICHE

<p class="lede">Muhasebe fişleri<span class="en">General ledger vouchers</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_EMFICHE</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>72</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | [`TRCODE`](#trcode)<span class="ty">smallint?</span> | Fiş türü<span class="en">Voucher type</span> |
| 3 | `FICHENO`<span class="ty">varchar(33)?</span> | Fiş numarası<span class="en">Voucher number</span> |
| 4 | `DATE_`<span class="ty">datetime?</span> | Tarih<span class="en">Date</span> |
| 5 | `SPECODE`<span class="ty">varchar(11)?</span> | Özel kod<span class="en">Special code</span> |
| 6 | `CYPHCODE`<span class="ty">varchar(11)?</span> | Yetki kodu<span class="en">Authorization code</span> |
| 7 | `DOCODE`<span class="ty">varchar(33)?</span> | Belge numarası<span class="en">Document number</span> |
| 8 | `BRANCH`<span class="ty">smallint?</span> | İşyeri numarası<span class="en">Division (branch) number</span> |
| 9 | `DEPARTMENT`<span class="ty">smallint?</span> | Bölüm numarası<span class="en">Department number</span> |
| 10 | `MODULENO`<span class="ty">smallint?</span> | Kullanımda değil<span class="en">Not in use</span> |
| 11 | `SOURCEFREF`<span class="ty">int?</span> | Kullanımda değil<span class="en">Not in use</span> |
| 12 | `EXTENREF`<span class="ty">int?</span> |  |
| 13 | `GENEXP1`<span class="ty">varchar(51)?</span> | Genel açıklama 1<span class="en">General explanation 1</span> |
| 14 | `GENEXP2`<span class="ty">varchar(51)?</span> | Genel açıklama 2<span class="en">General explanation 2</span> |
| 15 | `GENEXP3`<span class="ty">varchar(51)?</span> | Genel açıklama 3<span class="en">General explanation 3</span> |
| 16 | `GENEXP4`<span class="ty">varchar(51)?</span> | Genel açıklama 4<span class="en">General explanation 4</span> |
| 17 | `GENEXP5`<span class="ty">varchar(51)?</span> | Genel açıklama 5<span class="en">General explanation 5</span> |
| 18 | `GENEXP6`<span class="ty">varchar(51)?</span> | Genel açıklama 6<span class="en">General explanation 6</span> |
| 19 | `JOURNALNO`<span class="ty">int?</span> | Yevmiye madde numarası<span class="en">Journal entry number</span> |
| 20 | `TOTALACTIVE`<span class="ty">float?</span> | Borç toplamı<span class="en">Debit total</span> |
| 21 | `TOTALPASSIVE`<span class="ty">float?</span> | Alacak toplamı<span class="en">Credit total</span> |
| 22 | `CANCELLED`<span class="ty">smallint?</span> | İptal edildi<span class="en">Cancelled</span> |
| 23 | `PRINTCNT`<span class="ty">smallint?</span> | Yazdırılma sayısı<span class="en">Print count</span> |
| 24 | `CAPIBLOCK_CREATEDBY`<span class="ty">smallint?</span> | Kaydı oluşturan kullanıcı<span class="en">User who created the record</span> |
| 25 | `CAPIBLOCK_CREADEDDATE`<span class="ty">datetime?</span> | Oluşturma tarihi<span class="en">Creation date</span> |
| 26 | `CAPIBLOCK_CREATEDHOUR`<span class="ty">smallint?</span> | Oluşturma saati<span class="en">Creation hour</span> |
| 27 | `CAPIBLOCK_CREATEDMIN`<span class="ty">smallint?</span> | Oluşturma dakikası<span class="en">Creation minute</span> |
| 28 | `CAPIBLOCK_CREATEDSEC`<span class="ty">smallint?</span> | Oluşturma saniyesi<span class="en">Creation second</span> |
| 29 | `CAPIBLOCK_MODIFIEDBY`<span class="ty">smallint?</span> | Kaydı son değiştiren kullanıcı<span class="en">User who last modified the record</span> |
| 30 | `CAPIBLOCK_MODIFIEDDATE`<span class="ty">datetime?</span> | Son değişiklik tarihi<span class="en">Last modification date</span> |
| 31 | `CAPIBLOCK_MODIFIEDHOUR`<span class="ty">smallint?</span> | Son değişiklik saati<span class="en">Last modification hour</span> |
| 32 | `CAPIBLOCK_MODIFIEDMIN`<span class="ty">smallint?</span> | Son değişiklik dakikası<span class="en">Last modification minute</span> |
| 33 | `CAPIBLOCK_MODIFIEDSEC`<span class="ty">smallint?</span> | Son değişiklik saniyesi<span class="en">Last modification second</span> |
| 34 | [`MODULENR`](#modulenr)<span class="ty">smallint?</span> | Modül numarası<span class="en">Module number</span> |
| 35 | `CANCFREF`<span class="ty">int?</span> | Kullanımda değil<span class="en">Not in use</span> |
| 36 | `EMUTOTACTIVE`<span class="ty">float?</span> | Borç toplamı (EURO)<span class="en">Total debit (EURO)</span> |
| 37 | `EMUTOTPASSIVE`<span class="ty">float?</span> | Alacak toplamı (EURO)<span class="en">Total credit (EURO)</span> |
| 38 | `GENEXCTYP`<span class="ty">smallint?</span> |  |
| 39 | `LINEEXCTYP`<span class="ty">smallint?</span> |  |
| 40 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 41 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 42 | `ORGLOGICALREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 43 | `REPTOTACTIVE`<span class="ty">float?</span> | Raporlama dövizi cinsinden borç toplamı<span class="en">Debit total in reporting currency</span> |
| 44 | `REPTOTPASSIVE`<span class="ty">float?</span> | Raporlama dövizi cinsinden alacak toplamı<span class="en">Credit total in reporting currency</span> |
| 45 | `TEXTINC`<span class="ty">smallint?</span> | Ek açıklama (metin) var<span class="en">Has attached text</span> |
| 46 | `WFSTATUS`<span class="ty">int?</span> | İş akışı durumu<span class="en">Workflow status</span> |
| 47 | `CROSSFREF`<span class="ty">int?</span> | Ters kayıt referansı<span class="en">Reverse entry reference</span> |
| 48 | `CROSSFLAG`<span class="ty">smallint?</span> | Ters kayıt işareti<span class="en">Reverse entry flag</span> |
| 49 | `DOCTYPE`<span class="ty">smallint?</span> | Belge türü<span class="en">Document type</span> |
| 50 | `ORGLOGOID`<span class="ty">varchar(25)?</span> |  |
| 51 | `STATUS`<span class="ty">smallint?</span> | Durum<span class="en">Status</span> |
| 52 | `BDGTFCTYPE`<span class="ty">smallint?</span> |  |
| 53 | `BDGTFCREF`<span class="ty">int?</span> |  |
| 54 | `FROMDEMTYPE`<span class="ty">smallint?</span> |  |
| 55 | `EMDEMFCREF`<span class="ty">int?</span> |  |
| 56 | `WFLOWCRDREF`<span class="ty">int?</span> | İş akışı kartı referansı<span class="en">Workflow card reference</span> |
| 57 | `VIAAUTOGL`<span class="ty">smallint?</span> |  |
| 58 | `APPROVE`<span class="ty">smallint?</span> | Onay durumu<span class="en">Approval status</span> |
| 59 | `APPROVEDATE`<span class="ty">datetime?</span> | Onay tarihi<span class="en">Approval date</span> |
| 60 | `DOCDATE`<span class="ty">datetime?</span> | Belge tarihi<span class="en">Document date</span> |
| 61 | `BATCHTYPE`<span class="ty">smallint?</span> |  |
| 62 | `GUID`<span class="ty">varchar(37)?</span> | Kaydın genel benzersiz kimliği<span class="en">Globally unique record identifier</span> |
| 63 | `LINEBASEDDOCDET`<span class="ty">smallint?</span> |  |
| 64 | `ISIMPDISTFC`<span class="ty">smallint?</span> |  |
| 65 | `PRINTDATE`<span class="ty">datetime?</span> | Yazdırılma tarihi<span class="en">Print date</span> |
| 66 | `PROJECTREF`<span class="ty">int?</span> | Proje referansı<span class="en">Project reference</span> |
| 67 | `PERSBEGDATE`<span class="ty">datetime?</span> |  |
| 68 | `PERSENDDATE`<span class="ty">datetime?</span> |  |
| 69 | `NOTIFYCRDREF`<span class="ty">int?</span> |  |
| 70 | `CONTROLINFO`<span class="ty">smallint?</span> |  |
| 71 | `INFLATIONDIFF`<span class="ty">smallint?</span> |  |
| 72 | `INFDIFFFCREF`<span class="ty">int?</span> |  |

## Kod değerleri

### TRCODE

*Muhasebe fişi türü. Tüm modüllerin kodları: [Fiş türleri](../fis-turleri.md#emfiche-trcode).*

<div class="codes" markdown>

| Kod | Anlamı |
|---:|---|
| 1 | Açılış fişi<span class="en">Opening voucher</span> |
| 2 | Tahsil fişi<span class="en">Receipt voucher</span> |
| 3 | Tediye fişi<span class="en">Payment voucher</span> |
| 4 | Mahsup fişi<span class="en">Journal voucher</span> |
| 5 | Özel fiş<span class="en">Special voucher</span> |
| 6 | Kur farkı fişi<span class="en">Exchange rate difference voucher</span> |
| 7 | Kapanış fişi<span class="en">Closing voucher</span> |

</div>

### MODULENR

*Fişi oluşturan modül. Numaralandırma CLFLINE/PAYTRANS/BNFLINE.MODULENR'den farklıdır (burada 6 banka, 7 kasa). Tüm modüllerin kodları: [Fiş türleri](../fis-turleri.md#emfiche-modulenr).*

<div class="codes" markdown>

| Kod | Anlamı |
|---:|---|
| 0 | Genel muhasebe (doğrudan girilen fiş)<span class="en">General ledger (entered directly)</span> |
| 1 | Malzeme yönetimi<span class="en">Materials management</span> |
| 2 | Satınalma<span class="en">Purchasing</span> |
| 3 | Satış<span class="en">Sales</span> |
| 4 | Cari hesap<span class="en">Accounts</span> |
| 5 | Çek/senet<span class="en">Cheque / promissory note</span> |
| 6 | Banka<span class="en">Bank</span> |
| 7 | Kasa<span class="en">Cash register</span> |

</div>

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_EMFICHE_I1 | evet | `LOGICALREF` |
| I021_06_EMFICHE_I2 | evet | `TRCODE`, `FICHENO` |
| I021_06_EMFICHE_I3 | evet | `DATE_`, `TRCODE`, `FICHENO` |
| I021_06_EMFICHE_I4 |  | `MODULENR`, `CANCFREF` |
| I021_06_EMFICHE_I5 | evet | `DATE_`, `LOGICALREF` |
| I021_06_EMFICHE_I6 |  | `JOURNALNO` |
| I021_06_EMFICHE_I7 |  | `GUID` |
