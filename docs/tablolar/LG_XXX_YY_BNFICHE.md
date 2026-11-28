---
hide:
  - navigation
---

# BNFICHE

<p class="lede">Banka fişleri<span class="en">Bank slips</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_BNFICHE</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>72</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `DATE_`<span class="ty">datetime?</span> | Tarih<span class="en">Date</span> |
| 3 | `FICHENO`<span class="ty">varchar(17)?</span> | Fiş numarası<span class="en">Voucher number</span> |
| 4 | `SPECODE`<span class="ty">varchar(11)?</span> | Özel kod<span class="en">Special code</span> |
| 5 | `CYPHCODE`<span class="ty">varchar(11)?</span> | Yetki kodu<span class="en">Authorization code</span> |
| 6 | `BRANCH`<span class="ty">smallint?</span> | İşyeri numarası<span class="en">Division (branch) number</span> |
| 7 | `DEPARMENT`<span class="ty">smallint?</span> | Bölüm numarası<span class="en">Department number</span> |
| 8 | [`TRCODE`](#trcode)<span class="ty">smallint?</span> | Hareket türü<span class="en">Transaction type</span> |
| 9 | `MODULENR`<span class="ty">smallint?</span> | Modül numarası<span class="en">Module number</span> |
| 10 | `SOURCEFREF`<span class="ty">int?</span> | Kaynak fiş referansı<span class="en">Source voucher reference</span> |
| 11 | `ACCOUNTED`<span class="ty">smallint?</span> | Muhasebeleştirildi<span class="en">Posted to accounting</span> |
| 12 | `CANCELLED`<span class="ty">smallint?</span> | İptal edildi<span class="en">Cancelled</span> |
| 13 | `SIGN`<span class="ty">smallint?</span> | Borç/Alacak işareti<span class="en">Debit / credit sign</span> |
| 14 | `DEBITTOT`<span class="ty">float?</span> | Borç toplamı<span class="en">Debit total</span> |
| 15 | `CREDITTOT`<span class="ty">float?</span> | Alacak toplamı<span class="en">Credit total</span> |
| 16 | `GENEXP1`<span class="ty">varchar(51)?</span> | Genel açıklama 1<span class="en">General explanation 1</span> |
| 17 | `GENEXP2`<span class="ty">varchar(51)?</span> | Genel açıklama 2<span class="en">General explanation 2</span> |
| 18 | `GENEXP3`<span class="ty">varchar(51)?</span> | Genel açıklama 3<span class="en">General explanation 3</span> |
| 19 | `GENEXP4`<span class="ty">varchar(51)?</span> | Genel açıklama 4<span class="en">General explanation 4</span> |
| 20 | `GENEXP5`<span class="ty">varchar(51)?</span> | Genel açıklama 5<span class="en">General explanation 5</span> |
| 21 | `GENEXP6`<span class="ty">varchar(51)?</span> | Genel açıklama 6<span class="en">General explanation 6</span> |
| 22 | `PRINTCNT`<span class="ty">smallint?</span> | Yazdırılma sayısı<span class="en">Print count</span> |
| 23 | `CAPIBLOCK_CREATEDBY`<span class="ty">smallint?</span> | Kaydı oluşturan kullanıcı<span class="en">User who created the record</span> |
| 24 | `CAPIBLOCK_CREADEDDATE`<span class="ty">datetime?</span> | Oluşturma tarihi<span class="en">Creation date</span> |
| 25 | `CAPIBLOCK_CREATEDHOUR`<span class="ty">smallint?</span> | Oluşturma saati<span class="en">Creation hour</span> |
| 26 | `CAPIBLOCK_CREATEDMIN`<span class="ty">smallint?</span> | Oluşturma dakikası<span class="en">Creation minute</span> |
| 27 | `CAPIBLOCK_CREATEDSEC`<span class="ty">smallint?</span> | Oluşturma saniyesi<span class="en">Creation second</span> |
| 28 | `CAPIBLOCK_MODIFIEDBY`<span class="ty">smallint?</span> | Kaydı son değiştiren kullanıcı<span class="en">User who last modified the record</span> |
| 29 | `CAPIBLOCK_MODIFIEDDATE`<span class="ty">datetime?</span> | Son değişiklik tarihi<span class="en">Last modification date</span> |
| 30 | `CAPIBLOCK_MODIFIEDHOUR`<span class="ty">smallint?</span> | Son değişiklik saati<span class="en">Last modification hour</span> |
| 31 | `CAPIBLOCK_MODIFIEDMIN`<span class="ty">smallint?</span> | Son değişiklik dakikası<span class="en">Last modification minute</span> |
| 32 | `CAPIBLOCK_MODIFIEDSEC`<span class="ty">smallint?</span> | Son değişiklik saniyesi<span class="en">Last modification second</span> |
| 33 | `CANCELLEDACC`<span class="ty">smallint?</span> | Muhasebeleştirme iptal edildi<span class="en">Accounting posting cancelled</span> |
| 34 | `ACCFICHEREF`<span class="ty">int?</span> | Muhasebe fişi referansı<span class="en">Accounting voucher reference</span> |
| 35 | `GENEXCTYP`<span class="ty">smallint?</span> |  |
| 36 | `LINEEXCTYP`<span class="ty">smallint?</span> |  |
| 37 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 38 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 39 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 40 | `REPDEBIT`<span class="ty">float?</span> | Raporlama dövizi cinsinden borç toplamı<span class="en">Debit total in reporting currency</span> |
| 41 | `REPCREDIT`<span class="ty">float?</span> | Raporlama dövizi cinsinden alacak toplamı<span class="en">Credit total in reporting currency</span> |
| 42 | `TEXTINC`<span class="ty">smallint?</span> | Ek açıklama (metin) var<span class="en">Has attached text</span> |
| 43 | `WFSTATUS`<span class="ty">int?</span> | İş akışı durumu<span class="en">Workflow status</span> |
| 44 | `CRCARDWZD`<span class="ty">smallint?</span> |  |
| 45 | `BNACCOUNTREF`<span class="ty">int?</span> | Banka hesabı referansı<span class="en">Bank account reference</span> |
| 46 | `TRANGRPNO`<span class="ty">varchar(17)?</span> | İşlem grubu numarası<span class="en">Transaction group number</span> |
| 47 | `PROJECTREF`<span class="ty">int?</span> | Proje referansı<span class="en">Project reference</span> |
| 48 | `COLLATROLLREF`<span class="ty">int?</span> | Teminat bordrosu referansı<span class="en">Collateral slip reference</span> |
| 49 | `COLLATTRNREF`<span class="ty">int?</span> | Teminat hareketi referansı<span class="en">Collateral transaction reference</span> |
| 50 | `BNCRREF`<span class="ty">int?</span> | Banka kredisi referansı<span class="en">Bank loan reference</span> |
| 51 | `ORGLOGOID`<span class="ty">varchar(25)?</span> |  |
| 52 | `REFLECTED`<span class="ty">smallint?</span> | Yansıtıldı<span class="en">Reflected</span> |
| 53 | `REFLACCFICHEREF`<span class="ty">int?</span> | Yansıtma muhasebe fişi referansı<span class="en">Reflection accounting voucher reference</span> |
| 54 | `CANCELLEDREFLACC`<span class="ty">smallint?</span> | Yansıtma muhasebeleştirmesi iptal edildi<span class="en">Reflection accounting posting cancelled</span> |
| 55 | `APPROVE`<span class="ty">smallint?</span> | Onay durumu<span class="en">Approval status</span> |
| 56 | `APPROVEDATE`<span class="ty">datetime?</span> | Onay tarihi<span class="en">Approval date</span> |
| 57 | `COLLATCARDREF`<span class="ty">int?</span> | Teminat kartı referansı<span class="en">Collateral card reference</span> |
| 58 | `SALESMANREF`<span class="ty">int?</span> | Satış elemanı referansı<span class="en">Salesperson reference</span> |
| 59 | `GUID`<span class="ty">varchar(37)?</span> | Kaydın genel benzersiz kimliği<span class="en">Globally unique record identifier</span> |
| 60 | `CRCARDWZDPER`<span class="ty">smallint?</span> |  |
| 61 | `LEASINGREF`<span class="ty">int?</span> | Leasing kaydı referansı<span class="en">Leasing record reference</span> |
| 62 | `OFFERREF`<span class="ty">int?</span> | Teklif referansı<span class="en">Offer reference</span> |
| 63 | `CRCARDFCREF`<span class="ty">int?</span> |  |
| 64 | `FROMCREDITCLOSE`<span class="ty">smallint?</span> |  |
| 65 | `FROMCURDIFFPROC`<span class="ty">smallint?</span> |  |
| 66 | `PRINTDATE`<span class="ty">datetime?</span> | Yazdırılma tarihi<span class="en">Print date</span> |
| 67 | `FTIME`<span class="ty">int?</span> | Fiş saati<span class="en">Voucher time</span> |
| 68 | `FROMCRSTRUCT`<span class="ty">smallint?</span> |  |
| 69 | `STATUS`<span class="ty">smallint?</span> | Durum<span class="en">Status</span> |
| 70 | `GIBACCFICHEREF`<span class="ty">int?</span> |  |
| 71 | `EXIMVAT`<span class="ty">smallint?</span> |  |
| 72 | `PARTIALCSPAYREF`<span class="ty">int?</span> |  |

## Kod değerleri

### TRCODE

*Banka fişi türü. Tüm modüllerin kodları: [Fiş türleri](../fis-turleri.md#bnfiche-trcode).*

<div class="codes" markdown>

| Kod | Anlamı |
|---:|---|
| 1 | Banka işlem fişi<span class="en">Bank transaction slip</span> |
| 2 | Banka virman fişi<span class="en">Bank transfer slip</span> |
| 3 | Gelen havale/EFT<span class="en">Incoming bank transfer</span> |
| 4 | Gönderilen havale/EFT<span class="en">Outgoing bank transfer</span> |
| 5 | Banka açılış fişi<span class="en">Bank opening slip</span> |
| 6 | Banka kur farkı fişi<span class="en">Bank exchange rate difference slip</span> |

</div>

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `ACCFICHEREF` | [EMFICHE](LG_XXX_YY_EMFICHE.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_BNFICHE_I1 | evet | `LOGICALREF` |
| I021_06_BNFICHE_I2 | evet | `TRCODE`, `FICHENO` |
| I021_06_BNFICHE_I3 | evet | `DATE_`, `TRCODE`, `FICHENO` |
| I021_06_BNFICHE_I4 |  | `ACCFICHEREF` |
| I021_06_BNFICHE_I5 |  | `GUID` |
