---
hide:
  - navigation
---

# INSTALCARD

<p class="lede">Taksit kartları<span class="en">Installment cards</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_INSTALCARD</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>34</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `INSTALNO`<span class="ty">varchar(17)?</span> | Taksit numarası<span class="en">Instalment number</span> |
| 3 | `FICHETYPE`<span class="ty">smallint?</span> | Fiş türü (fatura - sipariş)<span class="en">Fiche type (invoice - order)</span> |
| 4 | `FICHEREF`<span class="ty">int?</span> | Sipariş fişi referansı - fatura referansı<span class="en">Order voucher reference - invoices reference</span> |
| 5 | `CLIENTREF`<span class="ty">int?</span> | Cari hesap referansı<span class="en">Accounts receivable / payable reference</span> |
| 6 | `DATE_`<span class="ty">datetime?</span> | Tanzim tarihi<span class="en">Issue date</span> |
| 7 | `DUEDATE`<span class="ty">datetime?</span> | Vade<span class="en">Due date</span> |
| 8 | `SPECODE`<span class="ty">varchar(11)?</span> | Özel kod<span class="en">Special code</span> |
| 9 | `CYPHCODE`<span class="ty">varchar(11)?</span> | Yetki kodu<span class="en">Authorization code</span> |
| 10 | `SERINO`<span class="ty">varchar(25)?</span> | Seri numarası<span class="en">Serial number</span> |
| 11 | `GUARANTOR1`<span class="ty">varchar(201)?</span> | Kefil 1<span class="en">Guarantor 1</span> |
| 12 | `GUARANTOR2`<span class="ty">varchar(201)?</span> | Kefil 2<span class="en">Guarantor 2</span> |
| 13 | `STAMP`<span class="ty">float?</span> | Pul<span class="en">Stamp</span> |
| 14 | `TRCURR`<span class="ty">smallint?</span> | İşlem dövizi türü<span class="en">Transaction currency</span> |
| 15 | `TRANSFER`<span class="ty">smallint?</span> | Devir kaydı<span class="en">Carried-over record</span> |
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
| 29 | `WFSTATUS`<span class="ty">int?</span> | İş akışı durumu<span class="en">Workflow status</span> |
| 30 | `TEXTINC`<span class="ty">smallint?</span> | Ek açıklama (metin) var<span class="en">Has attached text</span> |
| 31 | `PRINTCNT`<span class="ty">smallint?</span> | Yazdırılma sayısı<span class="en">Print count</span> |
| 32 | `RETURN_`<span class="ty">float?</span> |  |
| 33 | `DEVIR`<span class="ty">smallint?</span> | Devir<span class="en">Carry-over</span> |
| 34 | `GUID`<span class="ty">varchar(37)?</span> | Kaydın genel benzersiz kimliği<span class="en">Globally unique record identifier</span> |

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `FICHEREF` | [ORFICHE](LG_XXX_YY_ORFICHE.md) | `LOGICALREF` | If FicheType = 0 |
| `FICHEREF` | [INVOICE](LG_XXX_YY_INVOICE.md) | `LOGICALREF` | If FicheType = 1 |
| `CLIENTREF` | [CLCARD](LG_XXX_CLCARD.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_INSTALCARD_I1 | evet | `LOGICALREF` |
| I021_06_INSTALCARD_I2 |  | `FICHETYPE`, `FICHEREF` |
| I021_06_INSTALCARD_I3 |  | `DATE_` |
| I021_06_INSTALCARD_I4 |  | `DUEDATE` |
