---
hide:
  - navigation
---

# EXIMDISTPEG

<p class="lede">İthalat masraf dağıtımı malzeme hareketi bağlantıları<span class="en">Import expense distribution links to item transactions</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_EXIMDISTPEG</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>28</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `EXIMINFOREF`<span class="ty">int?</span> | İthalat/ihracat dosyası referansı<span class="en">Import/export file reference</span> |
| 3 | `EXIMDISTFCREF`<span class="ty">int?</span> | Dağıtım fişi referansı<span class="en">Distribution slip reference</span> |
| 4 | `EXIMDISTLNREF`<span class="ty">int?</span> | Dağıtım fişi satırı referansı<span class="en">Distribution slip line reference</span> |
| 5 | `PROCESSNR`<span class="ty">smallint?</span> | İşlem sırası<span class="en">Transaction order</span> |
| 6 | `SRVTRANSREF`<span class="ty">int?</span> | Malzeme hareketleri referansı<span class="en">Item transactions reference</span> |
| 7 | `STTRANSREF`<span class="ty">int?</span> | Malzeme hareketleri referansı<span class="en">Item transactions reference</span> |
| 8 | `LINENR`<span class="ty">smallint?</span> | Satır numarası<span class="en">Line number</span> |
| 9 | `ITEMREF`<span class="ty">int?</span> | Malzeme kartları referansı<span class="en">Item cards reference</span> |
| 10 | `TOTALAMNT`<span class="ty">float?</span> | Miktar<span class="en">Quantity</span> |
| 11 | `UNITPRICE`<span class="ty">float?</span> | Birim fiyat<span class="en">Unit price</span> |
| 12 | `UNITRPPRICE`<span class="ty">float?</span> | Birim fiyat (RD)<span class="en">Unit price (reporting currency)</span> |
| 13 | `ADDEXPENSE`<span class="ty">float?</span> | Dağıtılan masraf<span class="en">Distributed surcharge</span> |
| 14 | `ADDRPEXPENSE`<span class="ty">float?</span> | Dağıtılan masraf (raporlama dövizi)<span class="en">Distributed expense (reporting currency)</span> |
| 15 | `ISDISTRIBUTED`<span class="ty">smallint?</span> | Maliyet dağıtılacak<span class="en">Cost to be distributed</span> |
| 16 | `DISTRATE`<span class="ty">float?</span> | Dağıtım oranı<span class="en">Distribution rate</span> |
| 17 | `DISTTOTAL`<span class="ty">float?</span> | Dağıtım tutarı<span class="en">Distribution amount</span> |
| 18 | `STACCREF`<span class="ty">int?</span> | Genel muhasebe hesapları referansı<span class="en">General ledger accounts reference</span> |
| 19 | `STCENTERREF`<span class="ty">int?</span> | Masraf merkezi referansı<span class="en">Cost center reference</span> |
| 20 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 21 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 22 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 23 | `WFSTATUS`<span class="ty">int?</span> | İş akışı durumu<span class="en">Workflow status</span> |
| 24 | `IMPPRICE`<span class="ty">float?</span> |  |
| 25 | `VARIANTREF`<span class="ty">int?</span> | Varyant referansı<span class="en">Variant reference</span> |
| 26 | `ADDEXPENSEUFRS`<span class="ty">float?</span> | Dağıtılan masraf (UFRS)<span class="en">Distributed expense (IFRS)</span> |
| 27 | `ADDRPEXPENSEUFRS`<span class="ty">float?</span> | Dağıtılan masraf (UFRS, raporlama dövizi)<span class="en">Distributed expense (IFRS, reporting currency)</span> |
| 28 | `DISTTOTALUFRS`<span class="ty">float?</span> | Dağıtım tutarı (UFRS)<span class="en">Distribution amount (IFRS)</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_EXIMDISTPEG_I1 | evet | `LOGICALREF` |
| I021_06_EXIMDISTPEG_I2 |  | `EXIMDISTFCREF`, `EXIMDISTLNREF` |
| I021_06_EXIMDISTPEG_I3 |  | `EXIMDISTLNREF`, `LINENR` |
| I021_06_EXIMDISTPEG_I4 |  | `EXIMINFOREF` |
| I021_06_EXIMDISTPEG_I5 |  | `STTRANSREF` |
| IX_ISDISTRIBUTED_TOTALAMNT |  | `ISDISTRIBUTED`, `TOTALAMNT` · INCLUDE `EXIMINFOREF`, `ITEMREF`, `ADDEXPENSE` |
