---
hide:
  - navigation
---

# LEASINGPAYMENTS

<p class="lede">Kiralama ödeme planları<span class="en">Leasing payment plans</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_LEASINGPAYMENTS</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>25</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `FICHEREF`<span class="ty">int?</span> | Fiş referansı<span class="en">Voucher reference</span> |
| 3 | `PAYMENTSTARTDATE`<span class="ty">datetime?</span> | Ödeme başlangıç tarihi<span class="en">Payment start date</span> |
| 4 | `INTRATE`<span class="ty">float?</span> | Faiz oranı<span class="en">Interest rate</span> |
| 5 | `PAYMENTCOUNT`<span class="ty">smallint?</span> | Ödeme sayısı<span class="en">Number of payments</span> |
| 6 | `PAYMENTPERIOD`<span class="ty">smallint?</span> | Ödeme periyodu<span class="en">Payment period</span> |
| 7 | `VATRATE`<span class="ty">float?</span> | KDV oranı<span class="en">VAT rate</span> |
| 8 | `CASHAMOUNT`<span class="ty">float?</span> |  |
| 9 | `INTERESTTYPE`<span class="ty">smallint?</span> | Faiz türü<span class="en">Interest type</span> |
| 10 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 11 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 12 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 13 | `WFSTATUS`<span class="ty">int?</span> | İş akışı durumu<span class="en">Workflow status</span> |
| 14 | `CAPIBLOCK_CREATEDBY`<span class="ty">smallint?</span> | Kaydı oluşturan kullanıcı<span class="en">User who created the record</span> |
| 15 | `CAPIBLOCK_CREADEDDATE`<span class="ty">datetime?</span> | Oluşturma tarihi<span class="en">Creation date</span> |
| 16 | `CAPIBLOCK_CREATEDHOUR`<span class="ty">smallint?</span> | Oluşturma saati<span class="en">Creation hour</span> |
| 17 | `CAPIBLOCK_CREATEDMIN`<span class="ty">smallint?</span> | Oluşturma dakikası<span class="en">Creation minute</span> |
| 18 | `CAPIBLOCK_CREATEDSEC`<span class="ty">smallint?</span> | Oluşturma saniyesi<span class="en">Creation second</span> |
| 19 | `CAPIBLOCK_MODIFIEDBY`<span class="ty">smallint?</span> | Kaydı son değiştiren kullanıcı<span class="en">User who last modified the record</span> |
| 20 | `CAPIBLOCK_MODIFIEDDATE`<span class="ty">datetime?</span> | Son değişiklik tarihi<span class="en">Last modification date</span> |
| 21 | `CAPIBLOCK_MODIFIEDHOUR`<span class="ty">smallint?</span> | Son değişiklik saati<span class="en">Last modification hour</span> |
| 22 | `CAPIBLOCK_MODIFIEDMIN`<span class="ty">smallint?</span> | Son değişiklik dakikası<span class="en">Last modification minute</span> |
| 23 | `CAPIBLOCK_MODIFIEDSEC`<span class="ty">smallint?</span> | Son değişiklik saniyesi<span class="en">Last modification second</span> |
| 24 | `LEASINGREF`<span class="ty">int?</span> | Leasing kaydı referansı<span class="en">Leasing record reference</span> |
| 25 | `PAYMENTENDDATE`<span class="ty">datetime?</span> | Ödeme bitiş tarihi<span class="en">Payment end date</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_LEASINGPAYMENTS_I1 | evet | `LOGICALREF` |
