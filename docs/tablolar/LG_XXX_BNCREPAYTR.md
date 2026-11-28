---
hide:
  - navigation
---

# BNCREPAYTR

<p class="lede">Banka kredisi geri ödeme hareketleri<span class="en">Bank loan repayment transactions</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_BNCREPAYTR</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>46</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `CREDITREF`<span class="ty">int?</span> | Banka kredisi referansı<span class="en">Bank loan reference</span> |
| 3 | `PERNR`<span class="ty">smallint?</span> |  |
| 4 | `TRANSTYPE`<span class="ty">smallint?</span> |  |
| 5 | `PARENTREF`<span class="ty">int?</span> | Üst kayıt referansı<span class="en">Parent record reference</span> |
| 6 | `DUEDATE`<span class="ty">datetime?</span> | Vade tarihi<span class="en">Due date</span> |
| 7 | `OPRDATE`<span class="ty">datetime?</span> | İşlem tarihi<span class="en">Operation date</span> |
| 8 | `LINENR`<span class="ty">smallint?</span> | Satır numarası<span class="en">Line number</span> |
| 9 | `TOTAL`<span class="ty">float?</span> | Toplam<span class="en">Total</span> |
| 10 | `INTTOTAL`<span class="ty">float?</span> | Faiz tutarı<span class="en">Interest amount</span> |
| 11 | `BSMVTOTAL`<span class="ty">float?</span> | BSMV toplamı<span class="en">BSMV total</span> |
| 12 | `KKDFTOTAL`<span class="ty">float?</span> | KKDF tutarı<span class="en">Resource utilization support fund (KKDF) amount</span> |
| 13 | `BNFCHREF`<span class="ty">int?</span> | Banka fişi referansı<span class="en">Bank voucher reference</span> |
| 14 | `MODIFIED`<span class="ty">smallint?</span> | Değiştirildi<span class="en">Modified</span> |
| 15 | `BNACCREF`<span class="ty">int?</span> | Banka hesabı referansı<span class="en">Bank account reference</span> |
| 16 | `TRRATECR`<span class="ty">float?</span> |  |
| 17 | `TRRATEACC`<span class="ty">float?</span> |  |
| 18 | `EARLYINTRATE`<span class="ty">float?</span> | Erken ödeme faiz oranı<span class="en">Early payment interest rate</span> |
| 19 | `EARLYINTTOT`<span class="ty">float?</span> | Erken ödeme faiz tutarı<span class="en">Early payment interest amount</span> |
| 20 | `LATEINTRATE`<span class="ty">float?</span> | Gecikme faizi oranı<span class="en">Late interest rate</span> |
| 21 | `LATEINTTOT`<span class="ty">float?</span> | Gecikme faizi tutarı<span class="en">Late interest amount</span> |
| 22 | `CAPIBLOCK_CREATEDBY`<span class="ty">smallint?</span> | Kaydı oluşturan kullanıcı<span class="en">User who created the record</span> |
| 23 | `CAPIBLOCK_CREADEDDATE`<span class="ty">datetime?</span> | Oluşturma tarihi<span class="en">Creation date</span> |
| 24 | `CAPIBLOCK_CREATEDHOUR`<span class="ty">smallint?</span> | Oluşturma saati<span class="en">Creation hour</span> |
| 25 | `CAPIBLOCK_CREATEDMIN`<span class="ty">smallint?</span> | Oluşturma dakikası<span class="en">Creation minute</span> |
| 26 | `CAPIBLOCK_CREATEDSEC`<span class="ty">smallint?</span> | Oluşturma saniyesi<span class="en">Creation second</span> |
| 27 | `CAPIBLOCK_MODIFIEDBY`<span class="ty">smallint?</span> | Kaydı son değiştiren kullanıcı<span class="en">User who last modified the record</span> |
| 28 | `CAPIBLOCK_MODIFIEDDATE`<span class="ty">datetime?</span> | Son değişiklik tarihi<span class="en">Last modification date</span> |
| 29 | `CAPIBLOCK_MODIFIEDHOUR`<span class="ty">smallint?</span> | Son değişiklik saati<span class="en">Last modification hour</span> |
| 30 | `CAPIBLOCK_MODIFIEDMIN`<span class="ty">smallint?</span> | Son değişiklik dakikası<span class="en">Last modification minute</span> |
| 31 | `CAPIBLOCK_MODIFIEDSEC`<span class="ty">smallint?</span> | Son değişiklik saniyesi<span class="en">Last modification second</span> |
| 32 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 33 | `ORGLOGICALREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 34 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 35 | `WFSTATUS`<span class="ty">int?</span> | İş akışı durumu<span class="en">Workflow status</span> |
| 36 | `LINEEXP`<span class="ty">varchar(51)?</span> | Satır açıklaması<span class="en">Line description</span> |
| 37 | `INTRATE`<span class="ty">float?</span> | Faiz oranı<span class="en">Interest rate</span> |
| 38 | `BSMVRATE`<span class="ty">float?</span> | BSMV oranı<span class="en">BSMV rate</span> |
| 39 | `FROMCREDITCLOSE`<span class="ty">smallint?</span> |  |
| 40 | `TRANLINEEXP`<span class="ty">varchar(201)?</span> | Satır açıklaması<span class="en">Line explanation</span> |
| 41 | `TRANSPECODE`<span class="ty">varchar(11)?</span> | Hareket özel kodu<span class="en">Transaction special code</span> |
| 42 | `STRUCTED`<span class="ty">smallint?</span> |  |
| 43 | `SBSMVRATE`<span class="ty">float?</span> |  |
| 44 | `SINTRATE`<span class="ty">float?</span> |  |
| 45 | `BNCRPARENTREF`<span class="ty">int?</span> |  |
| 46 | `VALORCALC`<span class="ty">smallint?</span> |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_BNCREPAYTR_I1 | evet | `LOGICALREF` |
| I021_BNCREPAYTR_I2 |  | `CREDITREF` |
| I021_BNCREPAYTR_I3 |  | `DUEDATE` |
