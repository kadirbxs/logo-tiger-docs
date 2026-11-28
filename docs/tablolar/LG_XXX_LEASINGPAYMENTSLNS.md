---
hide:
  - navigation
---

# LEASINGPAYMENTSLNS

<p class="lede">Kiralama ödeme planı satırları<span class="en">Leasing payment plan lines</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_LEASINGPAYMENTSLNS</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>39</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `FICHEREF`<span class="ty">int?</span> | Fiş referansı<span class="en">Voucher reference</span> |
| 3 | `LINENR`<span class="ty">smallint?</span> | Satır numarası<span class="en">Line number</span> |
| 4 | `PAYMENTDATE`<span class="ty">datetime?</span> | Ödeme tarihi<span class="en">Payment date</span> |
| 5 | `PAYMENTTOTAL`<span class="ty">float?</span> | Ödeme tutarı<span class="en">Payment amount</span> |
| 6 | `INTTOTAL`<span class="ty">float?</span> | Faiz tutarı<span class="en">Interest amount</span> |
| 7 | `MAINTOTAL`<span class="ty">float?</span> |  |
| 8 | `MAINREMAINED`<span class="ty">float?</span> |  |
| 9 | `TRCURR`<span class="ty">smallint?</span> | İşlem dövizi türü<span class="en">Transaction currency</span> |
| 10 | `TRRATE`<span class="ty">float?</span> | İşlem dövizi kuru<span class="en">Transaction currency rate</span> |
| 11 | `BOSTATUS`<span class="ty">smallint?</span> |  |
| 12 | `VATINPAYMENTTOTAL`<span class="ty">float?</span> |  |
| 13 | `PAYMENTTYPE`<span class="ty">smallint?</span> | Ödeme türü<span class="en">Payment type</span> |
| 14 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 15 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 16 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 17 | `WFSTATUS`<span class="ty">int?</span> | İş akışı durumu<span class="en">Workflow status</span> |
| 18 | `CAPIBLOCK_CREATEDBY`<span class="ty">smallint?</span> | Kaydı oluşturan kullanıcı<span class="en">User who created the record</span> |
| 19 | `CAPIBLOCK_CREADEDDATE`<span class="ty">datetime?</span> | Oluşturma tarihi<span class="en">Creation date</span> |
| 20 | `CAPIBLOCK_CREATEDHOUR`<span class="ty">smallint?</span> | Oluşturma saati<span class="en">Creation hour</span> |
| 21 | `CAPIBLOCK_CREATEDMIN`<span class="ty">smallint?</span> | Oluşturma dakikası<span class="en">Creation minute</span> |
| 22 | `CAPIBLOCK_CREATEDSEC`<span class="ty">smallint?</span> | Oluşturma saniyesi<span class="en">Creation second</span> |
| 23 | `CAPIBLOCK_MODIFIEDBY`<span class="ty">smallint?</span> | Kaydı son değiştiren kullanıcı<span class="en">User who last modified the record</span> |
| 24 | `CAPIBLOCK_MODIFIEDDATE`<span class="ty">datetime?</span> | Son değişiklik tarihi<span class="en">Last modification date</span> |
| 25 | `CAPIBLOCK_MODIFIEDHOUR`<span class="ty">smallint?</span> | Son değişiklik saati<span class="en">Last modification hour</span> |
| 26 | `CAPIBLOCK_MODIFIEDMIN`<span class="ty">smallint?</span> | Son değişiklik dakikası<span class="en">Last modification minute</span> |
| 27 | `CAPIBLOCK_MODIFIEDSEC`<span class="ty">smallint?</span> | Son değişiklik saniyesi<span class="en">Last modification second</span> |
| 28 | `BNACCREF`<span class="ty">int?</span> | Banka hesabı referansı<span class="en">Bank account reference</span> |
| 29 | `LEASINGREF`<span class="ty">int?</span> | Leasing kaydı referansı<span class="en">Leasing record reference</span> |
| 30 | `TRANSTYPE`<span class="ty">smallint?</span> |  |
| 31 | `PARENTREF`<span class="ty">int?</span> | Üst kayıt referansı<span class="en">Parent record reference</span> |
| 32 | `BNFCHREF`<span class="ty">int?</span> | Banka fişi referansı<span class="en">Bank voucher reference</span> |
| 33 | `DEPRECIATION`<span class="ty">float?</span> |  |
| 34 | `PROFITLOSS`<span class="ty">float?</span> |  |
| 35 | `ACTACCREF`<span class="ty">int?</span> |  |
| 36 | `RENTOBL`<span class="ty">float?</span> |  |
| 37 | `INTRATE`<span class="ty">float?</span> | Faiz oranı<span class="en">Interest rate</span> |
| 38 | `NPVTODAYVAL`<span class="ty">float?</span> | Bugünkü net değer<span class="en">Net present value</span> |
| 39 | `TENANCY`<span class="ty">float?</span> |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_LEASINGPAYMENTSLNS_I1 | evet | `LOGICALREF` |
