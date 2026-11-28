---
hide:
  - navigation
---

# COSTDISTPEG

<p class="lede">Maliyet dağıtımı malzeme hareketi bağlantıları<span class="en">Cost distribution links to item transactions</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_COSTDISTPEG</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>35</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `COSTDISTFCREF`<span class="ty">int?</span> | Maliyet dağıtım fişi referansı<span class="en">Cost distribution slip reference</span> |
| 3 | `COSTDISTLNREF`<span class="ty">int?</span> | Maliyet dağıtım satırı referansı<span class="en">Cost distribution line reference</span> |
| 4 | `SRVFICHEREF`<span class="ty">int?</span> |  |
| 5 | `SRVTRANSREF`<span class="ty">int?</span> |  |
| 6 | `INVOICEREF`<span class="ty">int?</span> | Fatura referansı<span class="en">Invoice reference</span> |
| 7 | `STFICHEREF`<span class="ty">int?</span> | Malzeme fişi referansı<span class="en">Item slip reference</span> |
| 8 | `STTRANSREF`<span class="ty">int?</span> | Malzeme hareketi referansı<span class="en">Item transaction reference</span> |
| 9 | `PARENTSTTRREF`<span class="ty">int?</span> |  |
| 10 | `EXIMWHFCREF`<span class="ty">int?</span> | İthalat / ihracat ambar fişi referansı<span class="en">Import / export warehouse slip reference</span> |
| 11 | `EXIMWHLNREF`<span class="ty">int?</span> | İthalat / ihracat ambar hareketi referansı<span class="en">Import / export warehouse transaction reference</span> |
| 12 | `LINENR`<span class="ty">smallint?</span> | Satır numarası<span class="en">Line number</span> |
| 13 | `ITEMREF`<span class="ty">int?</span> | Malzeme referansı<span class="en">Item reference</span> |
| 14 | `TOTALAMNT`<span class="ty">float?</span> |  |
| 15 | `UNITPRICE`<span class="ty">float?</span> | Birim fiyat<span class="en">Unit price</span> |
| 16 | `UNITRPPRICE`<span class="ty">float?</span> | Raporlama dövizi cinsinden birim fiyat<span class="en">Unit price in reporting currency</span> |
| 17 | `ADDEXPENSE`<span class="ty">float?</span> | Dağıtılan masraf<span class="en">Distributed expense</span> |
| 18 | `ADDRPEXPENSE`<span class="ty">float?</span> | Dağıtılan masraf (raporlama dövizi)<span class="en">Distributed expense (reporting currency)</span> |
| 19 | `ISDISTRIBUTED`<span class="ty">smallint?</span> | Maliyet dağıtılacak<span class="en">Cost to be distributed</span> |
| 20 | `DISTRATE`<span class="ty">float?</span> | Dağıtım oranı<span class="en">Distribution rate</span> |
| 21 | `DISTTOTAL`<span class="ty">float?</span> | Dağıtım tutarı<span class="en">Distribution amount</span> |
| 22 | `STACCREF`<span class="ty">int?</span> | Muhasebe hesabı referansı<span class="en">GL account reference</span> |
| 23 | `STCENTERREF`<span class="ty">int?</span> | Masraf merkezi referansı<span class="en">Cost center reference</span> |
| 24 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 25 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 26 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 27 | `WFSTATUS`<span class="ty">int?</span> | İş akışı durumu<span class="en">Workflow status</span> |
| 28 | `RECVSTTRANSREF`<span class="ty">int?</span> |  |
| 29 | `VARIANTREF`<span class="ty">int?</span> | Varyant referansı<span class="en">Variant reference</span> |
| 30 | `TRCODE`<span class="ty">smallint?</span> |  |
| 31 | `ADDEXPENSEUFRS`<span class="ty">float?</span> | Dağıtılan masraf (UFRS)<span class="en">Distributed expense (IFRS)</span> |
| 32 | `ADDRPEXPENSEUFRS`<span class="ty">float?</span> | Dağıtılan masraf (UFRS, raporlama dövizi)<span class="en">Distributed expense (IFRS, reporting currency)</span> |
| 33 | `DISTTOTALUFRS`<span class="ty">float?</span> | Dağıtım tutarı (UFRS)<span class="en">Distribution amount (IFRS)</span> |
| 34 | `PRDCOSTTRREF`<span class="ty">int?</span> |  |
| 35 | `TRANTYPE`<span class="ty">smallint?</span> |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_COSTDISTPEG_I1 | evet | `LOGICALREF` |
| I021_06_COSTDISTPEG_I2 |  | `COSTDISTFCREF`, `COSTDISTLNREF` |
| I021_06_COSTDISTPEG_I3 |  | `COSTDISTLNREF`, `LINENR` |
| I021_06_COSTDISTPEG_I4 |  | `COSTDISTFCREF` |
| I021_06_COSTDISTPEG_I5 |  | `STTRANSREF` |
