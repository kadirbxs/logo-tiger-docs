---
hide:
  - navigation
---

# GIBACCFICHE

<p class="lede">İşletme defteri fişleri<span class="en">Business ledger slips</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_GIBACCFICHE</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>27</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `FICHENO`<span class="ty">varchar(17)?</span> | Fiş numarası<span class="en">Voucher number</span> |
| 3 | `DATE_`<span class="ty">datetime?</span> | Tarih<span class="en">Date</span> |
| 4 | `DOCDATE`<span class="ty">datetime?</span> | Belge tarihi<span class="en">Document date</span> |
| 5 | `SPECODE`<span class="ty">varchar(11)?</span> | Özel kod<span class="en">Special code</span> |
| 6 | `DOCODE`<span class="ty">varchar(33)?</span> | Belge numarası<span class="en">Document number</span> |
| 7 | `TRCODE`<span class="ty">smallint?</span> | Fiş türü<span class="en">Voucher type</span> |
| 8 | `VATTOTAL`<span class="ty">float?</span> | KDV toplamı<span class="en">VAT total</span> |
| 9 | `GROSSTOTAL`<span class="ty">float?</span> | Brüt toplam<span class="en">Gross total</span> |
| 10 | `NETTOTAL`<span class="ty">float?</span> | Net toplam<span class="en">Net total</span> |
| 11 | `GENEXP`<span class="ty">varchar(251)?</span> | Genel açıklama<span class="en">General explanation</span> |
| 12 | `TOTALACTIVE`<span class="ty">float?</span> | Toplam aktif<span class="en">Total active</span> |
| 13 | `TOTALPASSIVE`<span class="ty">float?</span> | Toplam pasif<span class="en">Total passive</span> |
| 14 | `GIBDOCTYPREF`<span class="ty">int?</span> | GİB belge türü referansı<span class="en">GIB document type reference</span> |
| 15 | `GIBDOCSERIALNO`<span class="ty">varchar(17)?</span> | Belge seri numarası<span class="en">Document serial number</span> |
| 16 | `GIBDOCROWNO`<span class="ty">varchar(17)?</span> | Belge sıra numarası<span class="en">Document sequence number</span> |
| 17 | `GIBCLCARDTYPE`<span class="ty">smallint?</span> |  |
| 18 | `GIBCLCARDREF`<span class="ty">int?</span> | Cari hesap referansı<span class="en">Account reference</span> |
| 19 | `GIBCLCARDNAME`<span class="ty">varchar(256)?</span> | Cari hesap adı<span class="en">Account name</span> |
| 20 | `GIBCLCARDSURNAME`<span class="ty">varchar(256)?</span> | Cari hesap soyadı<span class="en">Account surname</span> |
| 21 | `GIBCREDITCARDTOTAL`<span class="ty">float?</span> | Kredi kartı toplamı<span class="en">Credit card total</span> |
| 22 | `GIBCOUNTRYREF`<span class="ty">int?</span> |  |
| 23 | `GIBID`<span class="ty">varchar(31)?</span> |  |
| 24 | `GIBSTATUS`<span class="ty">smallint?</span> |  |
| 25 | `SOURCEFICHEREF`<span class="ty">int?</span> | Kaynak fiş referansı<span class="en">Source slip reference</span> |
| 26 | `SOURCEFICHETYPE`<span class="ty">smallint?</span> | Kaynak fiş türü<span class="en">Source slip type</span> |
| 27 | `PERIODICITYDOCREF`<span class="ty">int?</span> |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_GIBACCFICHE_I1 | evet | `LOGICALREF` |
