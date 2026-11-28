---
hide:
  - navigation
---

# RETTAXPEGG

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_RETTAXPEGG</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>34</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `TAXDECLREF`<span class="ty">int?</span> | Beyanname referansı<span class="en">Tax declaration reference</span> |
| 3 | `LINENR`<span class="ty">smallint?</span> | Satır numarası<span class="en">Line number</span> |
| 4 | `RETTYPE`<span class="ty">smallint?</span> |  |
| 5 | `PINVREF`<span class="ty">int?</span> |  |
| 6 | `PLINEREF`<span class="ty">int?</span> |  |
| 7 | `SINVREF`<span class="ty">int?</span> |  |
| 8 | `SLINEREF`<span class="ty">int?</span> |  |
| 9 | `ITEMREF`<span class="ty">int?</span> | Malzeme referansı<span class="en">Item reference</span> |
| 10 | `AMOUNT`<span class="ty">float?</span> |  |
| 11 | `TOTAL`<span class="ty">float?</span> | Toplam<span class="en">Total</span> |
| 12 | `TOTALVAT`<span class="ty">float?</span> | Toplam KDV<span class="en">Total VAT</span> |
| 13 | `PINVDATE`<span class="ty">datetime?</span> |  |
| 14 | `PINVDOCODE`<span class="ty">varchar(33)?</span> |  |
| 15 | `PINVFICHENO`<span class="ty">varchar(17)?</span> |  |
| 16 | `PPERIODNR`<span class="ty">int?</span> |  |
| 17 | `SPERIODNR`<span class="ty">int?</span> |  |
| 18 | `EXPORTVATAMNT`<span class="ty">float?</span> |  |
| 19 | `CUSTDOCNO`<span class="ty">varchar(25)?</span> | Gümrük beyannamesi numarası<span class="en">Customs declaration number</span> |
| 20 | `RETTRANSCODE`<span class="ty">varchar(11)?</span> |  |
| 21 | `UOMREF`<span class="ty">int?</span> | Birim referansı<span class="en">Unit reference</span> |
| 22 | `CLIENTREF`<span class="ty">int?</span> | Cari hesap referansı<span class="en">Account reference</span> |
| 23 | `PEXIMFCTYPE`<span class="ty">smallint?</span> |  |
| 24 | `SEXIMFCTYPE`<span class="ty">smallint?</span> |  |
| 25 | `PLINETYPE`<span class="ty">smallint?</span> |  |
| 26 | `UPLOADTYPE`<span class="ty">varchar(11)?</span> |  |
| 27 | `DOCDISPER`<span class="ty">int?</span> |  |
| 28 | `DOCUPLPER`<span class="ty">int?</span> |  |
| 29 | `SMAINAMNT`<span class="ty">float?</span> |  |
| 30 | `VIDENNUMBER`<span class="ty">varchar(51)?</span> |  |
| 31 | `VREGNUMBER`<span class="ty">varchar(51)?</span> |  |
| 32 | `PAMOUNT`<span class="ty">float?</span> |  |
| 33 | `TOTALVATBASEDSLP`<span class="ty">float?</span> |  |
| 34 | `TOTALBASEDSLP`<span class="ty">float?</span> |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_RETTAXPEGG_I1 | evet | `LOGICALREF` |
