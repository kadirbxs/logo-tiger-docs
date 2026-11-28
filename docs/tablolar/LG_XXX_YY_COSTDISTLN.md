---
hide:
  - navigation
---

# COSTDISTLN

<p class="lede">Maliyet dağıtım fişi hizmet satırları<span class="en">Cost distribution slip service lines</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_COSTDISTLN</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>19</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `SRVREF`<span class="ty">int?</span> | Hizmet kartı referansı<span class="en">Service card reference</span> |
| 3 | `DATE_`<span class="ty">datetime?</span> | Tarih<span class="en">Date</span> |
| 4 | `FTIME`<span class="ty">int?</span> | Fiş saati<span class="en">Voucher time</span> |
| 5 | `COSTDISTFCREF`<span class="ty">int?</span> | Maliyet dağıtım fişi referansı<span class="en">Cost distribution slip reference</span> |
| 6 | `SRVFICHEREF`<span class="ty">int?</span> |  |
| 7 | `SRVTRANSREF`<span class="ty">int?</span> |  |
| 8 | `LINENR`<span class="ty">smallint?</span> | Satır numarası<span class="en">Line number</span> |
| 9 | `SRVDISTTYPE`<span class="ty">smallint?</span> | Dağıtım türü<span class="en">Distribution type</span> |
| 10 | `DISTTOTAL`<span class="ty">float?</span> | Dağıtım tutarı<span class="en">Distribution amount</span> |
| 11 | `SRVACCREF`<span class="ty">int?</span> | Muhasebe hesabı referansı<span class="en">GL account reference</span> |
| 12 | `SRVCENTERREF`<span class="ty">int?</span> | Masraf merkezi referansı<span class="en">Cost center reference</span> |
| 13 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 14 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 15 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 16 | `WFSTATUS`<span class="ty">int?</span> | İş akışı durumu<span class="en">Workflow status</span> |
| 17 | `TRCODE`<span class="ty">smallint?</span> |  |
| 18 | `DISTTOTALUFRS`<span class="ty">float?</span> | Dağıtım tutarı (UFRS)<span class="en">Distribution amount (IFRS)</span> |
| 19 | `FICHETYPE`<span class="ty">smallint?</span> | Fiş türü<span class="en">Voucher type</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_COSTDISTLN_I1 | evet | `LOGICALREF` |
| I021_06_COSTDISTLN_I2 |  | `SRVREF` |
| I021_06_COSTDISTLN_I3 |  | `SRVREF`, `DATE_`, `FTIME` |
| I021_06_COSTDISTLN_I4 |  | `COSTDISTFCREF`, `LINENR` |
