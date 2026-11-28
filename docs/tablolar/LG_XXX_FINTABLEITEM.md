---
hide:
  - navigation
---

# FINTABLEITEM

<p class="lede">Mali tablo satırları<span class="en">Financial statement lines</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_FINTABLEITEM</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>28</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `LINENO_`<span class="ty">smallint?</span> | Satır numarası<span class="en">Line number</span> |
| 3 | `SIDE`<span class="ty">smallint?</span> |  |
| 4 | `ITEMLEVEL`<span class="ty">smallint?</span> | Hesabın hangi seviyesi<span class="en">Which level of account</span> |
| 5 | `CALCTYPE`<span class="ty">smallint?</span> | Hareket türü<span class="en">Transaction type</span> |
| 6 | `REMTYPE`<span class="ty">smallint?</span> | Ters bakiye<span class="en">Inverse balance</span> |
| 7 | `LINETYPE`<span class="ty">smallint?</span> | Satır tipi<span class="en">Line type</span> |
| 8 | `ITEMTYPE`<span class="ty">smallint?</span> |  |
| 9 | `TOTTYPE`<span class="ty">smallint?</span> | Hesap türü<span class="en">Account type</span> |
| 10 | `ACCTYPE`<span class="ty">smallint?</span> | Hesap türü<span class="en">Account characteristic</span> |
| 11 | `PRINTINREPORT`<span class="ty">smallint?</span> | Rapor basımı<span class="en">Print in report</span> |
| 12 | `CURRTYPE`<span class="ty">smallint?</span> | Döviz türü<span class="en">F. currency type</span> |
| 13 | `TOTALTL`<span class="ty">float?</span> | Toplam TL<span class="en">Total TL</span> |
| 14 | `TOTALCURR`<span class="ty">float?</span> | Toplam döviz<span class="en">Total currency</span> |
| 15 | `ITEMNAME`<span class="ty">varchar(201)?</span> | Kalem adı<span class="en">Line item name</span> |
| 16 | `ITEMCODE`<span class="ty">varchar(25)?</span> | Hesap kodu<span class="en">Account code</span> |
| 17 | `BEGCODE`<span class="ty">varchar(101)?</span> | Hesap aralığı başlangıç kodu<span class="en">Start code of account range</span> |
| 18 | `ENDCODE`<span class="ty">varchar(101)?</span> | Hesap aralığı bitiş kodu<span class="en">End code of account range</span> |
| 19 | `FORMULA`<span class="ty">varchar(201)?</span> | Formül<span class="en">Formula</span> |
| 20 | `RATES1`<span class="ty">varchar(25)?</span> | (Bayi kullanımı için)<span class="en">Internal usage</span> |
| 21 | `RATES2`<span class="ty">varchar(25)?</span> | (Bayi kullanımı için)<span class="en">Internal usage</span> |
| 22 | `RATES3`<span class="ty">varchar(25)?</span> | (Bayi kullanımı için)<span class="en">Internal usage</span> |
| 23 | `RATES4`<span class="ty">varchar(25)?</span> | (Bayi kullanımı için)<span class="en">Internal usage</span> |
| 24 | `TABLEREF`<span class="ty">int?</span> | Finans tablosu referansı<span class="en">Financial table reference</span> |
| 25 | `TAXDECLLNREF`<span class="ty">int?</span> | Beyanname satırı referansı<span class="en">Tax declaration line reference</span> |
| 26 | `FIELDNR`<span class="ty">smallint?</span> | Alan numarası<span class="en">Field number</span> |
| 27 | `TAXDECLTYP`<span class="ty">smallint?</span> |  |
| 28 | `KDV1TXT`<span class="ty">varchar(201)?</span> |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_FINTABLEITEM_I1 | evet | `LOGICALREF` |
