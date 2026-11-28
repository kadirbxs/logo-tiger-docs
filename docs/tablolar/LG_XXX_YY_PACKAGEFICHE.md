---
hide:
  - navigation
---

# PACKAGEFICHE

<p class="lede">Paketleme fişleri<span class="en">Packaging slips</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_PACKAGEFICHE</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>32</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `FICHENO`<span class="ty">varchar(17)?</span> | Paket fişi numarası<span class="en">Package slip number</span> |
| 3 | `DATE_`<span class="ty">datetime?</span> | Paket fiş tarihi<span class="en">Packet voucher date</span> |
| 4 | `TIME_`<span class="ty">int?</span> | Zaman<span class="en">Time</span> |
| 5 | `USERNO`<span class="ty">smallint?</span> | Kullanıcı numarası<span class="en">User number</span> |
| 6 | `SPECODE`<span class="ty">varchar(11)?</span> | Özel kod<span class="en">Special code</span> |
| 7 | `EXPLAIN`<span class="ty">varchar(51)?</span> | Paket fişi açıklaması<span class="en">Packet voucher description</span> |
| 8 | `GROSSWEIGHT`<span class="ty">float?</span> | Bürüt ağırlık (fiş geneli)<span class="en">Gross weight (voucher bottom)</span> |
| 9 | `NETWEIGHT`<span class="ty">float?</span> | Net ağırlık (fiş geneli)<span class="en">Net weight (voucher bottom)</span> |
| 10 | `CYPHCODE`<span class="ty">varchar(11)?</span> | Yetki kodu<span class="en">Authorization code</span> |
| 11 | `BRANCHNO`<span class="ty">smallint?</span> | Paket fişi işyeri num<span class="en">Packet voucher division number</span> |
| 12 | `DEPARTMENTNO`<span class="ty">smallint?</span> | Paket fişi bölüm num<span class="en">Packet voucher department number</span> |
| 13 | `FACTORYNO`<span class="ty">smallint?</span> | Fabrika numarası<span class="en">Factory number</span> |
| 14 | `INVENNO`<span class="ty">smallint?</span> | Paket fişi ambar num<span class="en">Packet voucher warehouse number</span> |
| 15 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 16 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 17 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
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
| 28 | `GROSSWEIGHTREF`<span class="ty">int?</span> | Bürüt ağırlık birim referansı<span class="en">Gross weight unit reference</span> |
| 29 | `NETWEIGHTREF`<span class="ty">int?</span> | Net ağırlık birimi referansı<span class="en">Net weight unit reference</span> |
| 30 | `COMPINGREDPACK`<span class="ty">smallint?</span> | Karma koli içerikleri paketlenecektir<span class="en">Mixed case contents will be packaged</span> |
| 31 | `PRINTCNT`<span class="ty">smallint?</span> | Yazdırılma sayısı<span class="en">Print count</span> |
| 32 | `PRINTDATE`<span class="ty">datetime?</span> | Yazdırılma tarihi<span class="en">Print date</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_PACKAGEFICHE_I1 | evet | `LOGICALREF` |
| I021_06_PACKAGEFICHE_I2 | evet | `FICHENO` |
| I021_06_PACKAGEFICHE_I3 |  | `DATE_` |
