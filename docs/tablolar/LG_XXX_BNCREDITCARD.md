---
hide:
  - navigation
---

# BNCREDITCARD

<p class="lede">Banka kredileri<span class="en">Bank loans</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_BNCREDITCARD</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>55</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `CODE`<span class="ty">varchar(25)?</span> | Kod<span class="en">Code</span> |
| 3 | `NAME_`<span class="ty">varchar(51)?</span> | Adı<span class="en">Name</span> |
| 4 | `SPECODE`<span class="ty">varchar(11)?</span> | Özel kod<span class="en">Special code</span> |
| 5 | `CYPHCODE`<span class="ty">varchar(11)?</span> | Yetki kodu<span class="en">Authorization code</span> |
| 6 | `CRCARDTYPE`<span class="ty">smallint?</span> |  |
| 7 | `CREDITTYPE`<span class="ty">smallint?</span> | Kredi türü<span class="en">Credit type</span> |
| 8 | `CRCALCTYPE`<span class="ty">smallint?</span> |  |
| 9 | `GKSNO`<span class="ty">varchar(11)?</span> |  |
| 10 | `BEGDATE`<span class="ty">datetime?</span> | Başlangıç tarihi<span class="en">Start date</span> |
| 11 | `ENDDATE`<span class="ty">datetime?</span> | Bitiş tarihi<span class="en">End date</span> |
| 12 | `TRCURR`<span class="ty">smallint?</span> | İşlem dövizi türü<span class="en">Transaction currency</span> |
| 13 | `TRTOTAL`<span class="ty">float?</span> |  |
| 14 | `TRRATECR`<span class="ty">float?</span> |  |
| 15 | `TRRATEACC`<span class="ty">float?</span> |  |
| 16 | `REPORTRATE`<span class="ty">float?</span> | Raporlama dövizi kuru<span class="en">Reporting currency rate</span> |
| 17 | `BNCRACCREF`<span class="ty">int?</span> |  |
| 18 | `BNCRREF`<span class="ty">int?</span> |  |
| 19 | `BNACCREF`<span class="ty">int?</span> | Banka hesabı referansı<span class="en">Bank account reference</span> |
| 20 | `BNREF`<span class="ty">int?</span> | Banka referansı<span class="en">Bank reference</span> |
| 21 | `REPAYPLANREF`<span class="ty">int?</span> | Geri ödeme planı referansı<span class="en">Repayment plan reference</span> |
| 22 | `INTRATE`<span class="ty">float?</span> | Faiz oranı<span class="en">Interest rate</span> |
| 23 | `INTTOTAL`<span class="ty">float?</span> | Faiz tutarı<span class="en">Interest amount</span> |
| 24 | `BSMVRATE`<span class="ty">float?</span> | BSMV oranı<span class="en">BSMV rate</span> |
| 25 | `BSMVTOTAL`<span class="ty">float?</span> | BSMV toplamı<span class="en">BSMV total</span> |
| 26 | `KKDFRATE`<span class="ty">float?</span> | KKDF oranı<span class="en">Resource utilization support fund (KKDF) rate</span> |
| 27 | `KKDFTOTAL`<span class="ty">float?</span> | KKDF tutarı<span class="en">Resource utilization support fund (KKDF) amount</span> |
| 28 | `COMMTOTAL`<span class="ty">float?</span> | Komisyon toplamı<span class="en">Commission total</span> |
| 29 | `TEXTINC`<span class="ty">smallint?</span> | Ek açıklama (metin) var<span class="en">Has attached text</span> |
| 30 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 31 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 32 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 33 | `CAPIBLOCK_CREATEDBY`<span class="ty">smallint?</span> | Kaydı oluşturan kullanıcı<span class="en">User who created the record</span> |
| 34 | `CAPIBLOCK_CREADEDDATE`<span class="ty">datetime?</span> | Oluşturma tarihi<span class="en">Creation date</span> |
| 35 | `CAPIBLOCK_CREATEDHOUR`<span class="ty">smallint?</span> | Oluşturma saati<span class="en">Creation hour</span> |
| 36 | `CAPIBLOCK_CREATEDMIN`<span class="ty">smallint?</span> | Oluşturma dakikası<span class="en">Creation minute</span> |
| 37 | `CAPIBLOCK_CREATEDSEC`<span class="ty">smallint?</span> | Oluşturma saniyesi<span class="en">Creation second</span> |
| 38 | `CAPIBLOCK_MODIFIEDBY`<span class="ty">smallint?</span> | Kaydı son değiştiren kullanıcı<span class="en">User who last modified the record</span> |
| 39 | `CAPIBLOCK_MODIFIEDDATE`<span class="ty">datetime?</span> | Son değişiklik tarihi<span class="en">Last modification date</span> |
| 40 | `CAPIBLOCK_MODIFIEDHOUR`<span class="ty">smallint?</span> | Son değişiklik saati<span class="en">Last modification hour</span> |
| 41 | `CAPIBLOCK_MODIFIEDMIN`<span class="ty">smallint?</span> | Son değişiklik dakikası<span class="en">Last modification minute</span> |
| 42 | `CAPIBLOCK_MODIFIEDSEC`<span class="ty">smallint?</span> | Son değişiklik saniyesi<span class="en">Last modification second</span> |
| 43 | `BRANCH`<span class="ty">smallint?</span> | İşyeri numarası<span class="en">Division (branch) number</span> |
| 44 | `DUEDATE`<span class="ty">smallint?</span> | Vade tarihi<span class="en">Due date</span> |
| 45 | `REVERSEPAYMENT`<span class="ty">smallint?</span> |  |
| 46 | `PROJECTREF`<span class="ty">int?</span> | Proje referansı<span class="en">Project reference</span> |
| 47 | `CREATEBNFICHE`<span class="ty">smallint?</span> |  |
| 48 | `PAYBEGDATE`<span class="ty">datetime?</span> | Ödeme başlangıç tarihi<span class="en">Payment start date</span> |
| 49 | `GUID`<span class="ty">varchar(37)?</span> | Kaydın genel benzersiz kimliği<span class="en">Globally unique record identifier</span> |
| 50 | `CRESTATUS`<span class="ty">smallint?</span> |  |
| 51 | `PPIASDEBT`<span class="ty">smallint?</span> |  |
| 52 | `PERIODENDPAY`<span class="ty">smallint?</span> |  |
| 53 | `STRUCTDATE`<span class="ty">datetime?</span> |  |
| 54 | `PARENTREF`<span class="ty">int?</span> | Üst kayıt referansı<span class="en">Parent record reference</span> |
| 55 | `VALORCALC`<span class="ty">smallint?</span> |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_BNCREDITCARD_I1 | evet | `LOGICALREF` |
| I021_BNCREDITCARD_I2 | evet | `CRCARDTYPE`, `CODE` |
| I021_BNCREDITCARD_I3 |  | `CRCARDTYPE`, `NAME_` |
| I021_BNCREDITCARD_I4 |  | `BEGDATE` |
| I021_BNCREDITCARD_I5 |  | `ENDDATE` |
