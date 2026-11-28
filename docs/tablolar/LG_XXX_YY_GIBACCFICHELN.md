---
hide:
  - navigation
---

# GIBACCFICHELN

<p class="lede">İşletme defteri fişi satırları<span class="en">Business ledger slip lines</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_GIBACCFICHELN</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>41</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `FICHEREF`<span class="ty">int?</span> | Fiş referansı<span class="en">Voucher reference</span> |
| 3 | `ACCREF`<span class="ty">int?</span> | Muhasebe hesabı referansı<span class="en">GL account reference</span> |
| 4 | `VATACCREF`<span class="ty">int?</span> | KDV muhasebe hesabı referansı<span class="en">VAT GL account reference</span> |
| 5 | `TRCODE`<span class="ty">smallint?</span> | Fiş türü<span class="en">Voucher type</span> |
| 6 | `VATINCLUDE`<span class="ty">smallint?</span> |  |
| 7 | `LINENR`<span class="ty">smallint?</span> | Satır numarası<span class="en">Line number</span> |
| 8 | `SIGN`<span class="ty">smallint?</span> | Borç/alacak işareti<span class="en">Debit/credit sign</span> |
| 9 | `TOTAL`<span class="ty">float?</span> | Toplam<span class="en">Total</span> |
| 10 | `LINENET`<span class="ty">float?</span> | Net satır toplamı<span class="en">Net line total</span> |
| 11 | `VATRATE`<span class="ty">float?</span> | KDV oranı<span class="en">VAT rate</span> |
| 12 | `VATTOTAL`<span class="ty">float?</span> | KDV toplamı<span class="en">VAT total</span> |
| 13 | `LINEEXP`<span class="ty">varchar(251)?</span> | Satır açıklaması<span class="en">Line description</span> |
| 14 | `VATCALCDIFF`<span class="ty">float?</span> |  |
| 15 | `GIBLINETYPREF`<span class="ty">int?</span> | GİB satır türü referansı<span class="en">GIB line type reference</span> |
| 16 | `GIBRECTYPREF`<span class="ty">int?</span> | GİB kayıt türü referansı<span class="en">GIB record type reference</span> |
| 17 | `GIBSUBRECTYPREF`<span class="ty">int?</span> | GİB alt kayıt türü referansı<span class="en">GIB sub-record type reference</span> |
| 18 | `GIBINCMTAXREF`<span class="ty">int?</span> |  |
| 19 | `GIBINCMTAXRATE`<span class="ty">float?</span> | Gelir vergisi oranı<span class="en">Income tax rate</span> |
| 20 | `GIBINCMTAXTOTAL`<span class="ty">float?</span> | Gelir vergisi tutarı<span class="en">Income tax amount</span> |
| 21 | `GIBEXPSALESREF`<span class="ty">int?</span> |  |
| 22 | `GIBPARTDEDUCTREF`<span class="ty">int?</span> |  |
| 23 | `GIBPARTDEDUCTRATE`<span class="ty">float?</span> | Kısmi tevkifat oranı<span class="en">Partial withholding rate</span> |
| 24 | `GIBPARTDEDUCTTOTAL`<span class="ty">float?</span> | Kısmi tevkifat tutarı<span class="en">Partial withholding amount</span> |
| 25 | `GIBOTHEROPRREF`<span class="ty">int?</span> |  |
| 26 | `GIBPARTEXCEPTREF`<span class="ty">int?</span> |  |
| 27 | `GIBFULLEXCEPTREF`<span class="ty">int?</span> |  |
| 28 | `NOVAT`<span class="ty">smallint?</span> |  |
| 29 | `GIBPAYMENTTYPREF`<span class="ty">int?</span> |  |
| 30 | `GIBCUSTVATMATRAH`<span class="ty">float?</span> |  |
| 31 | `GIBCUSTSTOCKTOTAL`<span class="ty">float?</span> |  |
| 32 | `GIBCUSTEXTPAYMENT`<span class="ty">float?</span> |  |
| 33 | `GIBID`<span class="ty">varchar(31)?</span> |  |
| 34 | `FAREGREF`<span class="ty">int?</span> | Sabit kıymet kaydı referansı<span class="en">Fixed asset record reference</span> |
| 35 | `GIBFAREGEXPTYPREF`<span class="ty">int?</span> |  |
| 36 | `GIBCOSTID`<span class="ty">varchar(31)?</span> |  |
| 37 | `GIBSALESQUANTITY`<span class="ty">float?</span> | Satış miktarı<span class="en">Sales quantity</span> |
| 38 | `GIBFAREGSALESREF`<span class="ty">int?</span> |  |
| 39 | `PERIODICITY`<span class="ty">smallint?</span> |  |
| 40 | `PARENTPERCTYGIBID`<span class="ty">varchar(31)?</span> |  |
| 41 | `GIBTRANTYPEREF`<span class="ty">int?</span> |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_GIBACCFICHELN_I1 | evet | `LOGICALREF` |
