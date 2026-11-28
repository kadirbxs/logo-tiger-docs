---
hide:
  - navigation
---

# EXIMDISTLN

<p class="lede">İthalat masraf dağıtım fişi hizmet satırları<span class="en">Import expense distribution service lines</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_EXIMDISTLN</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>20</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `SRVREF`<span class="ty">int?</span> | Hizmet kartları referansı<span class="en">Service cards reference</span> |
| 3 | `DATE_`<span class="ty">datetime?</span> | Fiş tarihi<span class="en">Slip date</span> |
| 4 | `FTIME`<span class="ty">int?</span> | Fiş saati<span class="en">Slip hour</span> |
| 5 | `SOURCEINDEX`<span class="ty">smallint?</span> | Ambar numarası<span class="en">Warehouse number</span> |
| 6 | `EXIMINFOREF`<span class="ty">int?</span> | İthalat/ihracat dosyası referansı<span class="en">Import/export file reference</span> |
| 7 | `EXIMDISTFCREF`<span class="ty">int?</span> | Dağıtım fişi referansı<span class="en">Distribution slip reference</span> |
| 8 | `PROCESSNR`<span class="ty">smallint?</span> | İşlem sırası<span class="en">Transaction order</span> |
| 9 | `SRVTRANSREF`<span class="ty">int?</span> | Malzeme hareketleri referansı<span class="en">Item transactions reference</span> |
| 10 | `LINENR`<span class="ty">smallint?</span> | Satır numarası<span class="en">Line number</span> |
| 11 | `SRVDISTTYPE`<span class="ty">smallint?</span> | Dağıtım türü<span class="en">Distribution type</span> |
| 12 | `DISTTOTAL`<span class="ty">float?</span> | Dağılacak toplam<span class="en">Total to distribute</span> |
| 13 | `SRVACCREF`<span class="ty">int?</span> | Genel muhasebe hesapları referansı<span class="en">General ledger accounts reference</span> |
| 14 | `SRVCENTERREF`<span class="ty">int?</span> | Masraf merkezi referansı<span class="en">Cost center reference</span> |
| 15 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 16 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 17 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 18 | `WFSTATUS`<span class="ty">int?</span> | İş akışı durumu<span class="en">Workflow status</span> |
| 19 | `FICHETYPE`<span class="ty">smallint?</span> | Fiş türü<span class="en">Voucher type</span> |
| 20 | `DISTTOTALUFRS`<span class="ty">float?</span> | Dağıtım tutarı (UFRS)<span class="en">Distribution amount (IFRS)</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_EXIMDISTLN_I1 | evet | `LOGICALREF` |
| I021_06_EXIMDISTLN_I2 |  | `SRVREF` |
| I021_06_EXIMDISTLN_I3 |  | `SRVREF`, `DATE_`, `FTIME` |
| I021_06_EXIMDISTLN_I4 |  | `EXIMDISTFCREF`, `LINENR` |
| I021_06_EXIMDISTLN_I5 |  | `EXIMINFOREF`, `PROCESSNR` |
