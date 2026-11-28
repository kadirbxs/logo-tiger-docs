---
hide:
  - navigation
---

# COLLCOMMPAYTR

<p class="lede">Teminat komisyon ödeme hareketleri<span class="en">Collateral commission payment transactions</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_COLLCOMMPAYTR</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>37</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `COLLATCARDREF`<span class="ty">int?</span> | Teminat kartı referansı<span class="en">Collateral card reference</span> |
| 3 | `COLLATROLLREF`<span class="ty">int?</span> | Teminat bordrosu referansı<span class="en">Collateral slip reference</span> |
| 4 | `COLLATTRNREF`<span class="ty">int?</span> | Teminat hareketi referansı<span class="en">Collateral transaction reference</span> |
| 5 | `PERNR`<span class="ty">smallint?</span> |  |
| 6 | `TRANSTYPE`<span class="ty">smallint?</span> |  |
| 7 | `PARENTREF`<span class="ty">int?</span> | Üst kayıt referansı<span class="en">Parent record reference</span> |
| 8 | `DUEDATE`<span class="ty">datetime?</span> | Vade tarihi<span class="en">Due date</span> |
| 9 | `OPRDATE`<span class="ty">datetime?</span> | İşlem tarihi<span class="en">Operation date</span> |
| 10 | `LINENR`<span class="ty">smallint?</span> | Satır numarası<span class="en">Line number</span> |
| 11 | `COMMISSIONTOTAL`<span class="ty">float?</span> | Komisyon toplamı<span class="en">Commission total</span> |
| 12 | `BSMVTOTAL`<span class="ty">float?</span> | BSMV toplamı<span class="en">BSMV total</span> |
| 13 | `STAMPTAXTOTAL`<span class="ty">float?</span> | Damga vergisi toplamı<span class="en">Stamp tax total</span> |
| 14 | `BNFCHREF`<span class="ty">int?</span> | Banka fişi referansı<span class="en">Bank voucher reference</span> |
| 15 | `MODIFIED`<span class="ty">smallint?</span> | Değiştirildi<span class="en">Modified</span> |
| 16 | `BNACCREF`<span class="ty">int?</span> | Banka hesabı referansı<span class="en">Bank account reference</span> |
| 17 | `TRRATECR`<span class="ty">float?</span> |  |
| 18 | `TRRATEACC`<span class="ty">float?</span> |  |
| 19 | `EARLYINTRATE`<span class="ty">float?</span> | Erken ödeme faiz oranı<span class="en">Early payment interest rate</span> |
| 20 | `EARLYINTTOT`<span class="ty">float?</span> | Erken ödeme faiz tutarı<span class="en">Early payment interest amount</span> |
| 21 | `LATEINTRATE`<span class="ty">float?</span> | Gecikme faizi oranı<span class="en">Late interest rate</span> |
| 22 | `LATEINTTOT`<span class="ty">float?</span> | Gecikme faizi tutarı<span class="en">Late interest amount</span> |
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
| 33 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 34 | `ORGLOGICALREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 35 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 36 | `WFSTATUS`<span class="ty">int?</span> | İş akışı durumu<span class="en">Workflow status</span> |
| 37 | `DEVIR`<span class="ty">smallint?</span> | Devir<span class="en">Carry-over</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_COLLCOMMPAYTR_I1 | evet | `LOGICALREF` |
| I021_06_COLLCOMMPAYTR_I2 |  | `COLLATCARDREF` |
