---
hide:
  - navigation
---

# INVEXIMLINES

<p class="lede">Fatura satırı dış ticaret bilgileri<span class="en">Invoice line import/export information</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_INVEXIMLINES</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>31</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `INVOICEREF`<span class="ty">int?</span> | Fatura referansı<span class="en">Invoices reference</span> |
| 3 | `STTRANSREF`<span class="ty">int?</span> | Malzeme hareketleri referansı<span class="en">Item transactions reference</span> |
| 4 | `DIIBLINEREF`<span class="ty">int?</span> | DİİB satırı referansı<span class="en">Inward processing license line reference</span> |
| 5 | `EXIMCREDITREF`<span class="ty">int?</span> | İhracat kredisi referansı<span class="en">Export credit reference</span> |
| 6 | `PRODCLREF`<span class="ty">int?</span> | Cari hesap referansı<span class="en">Accounts receivable / payable reference</span> |
| 7 | `CUSTOMREF`<span class="ty">int?</span> | Gümrük idaresi referansı<span class="en">Customs office reference</span> |
| 8 | `CUSTDOCNO`<span class="ty">varchar(25)?</span> | GGB formu numarası<span class="en">Customs declaration form (import) number</span> |
| 9 | `CUSTDOCDATE`<span class="ty">datetime?</span> | GGB formu tarihi<span class="en">Customs declaration form (import) date</span> |
| 10 | `EXIMCREPAR`<span class="ty">float?</span> | Eximbank paritesi<span class="en">Eximbank parity</span> |
| 11 | `DIIBPAR`<span class="ty">float?</span> | DİİB paritesi<span class="en">IPL parity</span> |
| 12 | `COUNTRYTYPE`<span class="ty">smallint?</span> | Varış ülke tipi<span class="en">Destination country type</span> |
| 13 | `COUNTRYREF`<span class="ty">int?</span> | Ülke referansı<span class="en">Country reference</span> |
| 14 | `PRESTATDOCNO`<span class="ty">varchar(25)?</span> | Ön statü belge no<span class="en">Pre-status document number</span> |
| 15 | `FZONEOUTDOCNO`<span class="ty">varchar(25)?</span> | Serbest bölge belge kodu<span class="en">Free zone origin document code</span> |
| 16 | `ORIGINCNTRREF`<span class="ty">int?</span> | Menşe ülke referansı<span class="en">Country of origin reference</span> |
| 17 | `CIFTOTAL`<span class="ty">float?</span> | CIF tutar<span class="en">CIF amount</span> |
| 18 | `TMPALINEREF`<span class="ty">int?</span> | DİİB satırı referansı<span class="en">DIIB line reference</span> |
| 19 | `TMPAPAR`<span class="ty">float?</span> | Geçici kabul paritesi<span class="en">Temporary acceptance parity</span> |
| 20 | `TMPAREF`<span class="ty">int?</span> |  |
| 21 | `LINEFREIGHT`<span class="ty">float?</span> | Satır navlun tutarı<span class="en">Line freight amount</span> |
| 22 | `LINEINSURANCE`<span class="ty">float?</span> | Satır sigorta tutarı<span class="en">Line insurance amount</span> |
| 23 | `TAXRATE1`<span class="ty">float?</span> | Vergi oranı 1<span class="en">Tax rate 1</span> |
| 24 | `TAXRATE2`<span class="ty">float?</span> | Vergi oranı 2<span class="en">Tax rate 2</span> |
| 25 | `TAXRATE3`<span class="ty">float?</span> | Vergi oranı 3<span class="en">Tax rate 3</span> |
| 26 | `TAXRATE4`<span class="ty">float?</span> | Vergi oranı 4<span class="en">Tax rate 4</span> |
| 27 | `TAXRATE5`<span class="ty">float?</span> | Vergi oranı 5<span class="en">Tax rate 5</span> |
| 28 | `TRACKNR`<span class="ty">varchar(65)?</span> | Paket/koli numarası<span class="en">Parcel number</span> |
| 29 | `PCKCODESREF`<span class="ty">int?</span> | Kap cinsi referansı<span class="en">Package type reference</span> |
| 30 | `CAPEUNIT`<span class="ty">float?</span> |  |
| 31 | `GTIPCODE`<span class="ty">varchar(25)?</span> | GTİP kodu<span class="en">Customs tariff (GTIP) code</span> |

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `TMPALINEREF` | [DIIBLINE](LG_XXX_YY_DIIBLINE.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_INVEXIMLINES_I1 | evet | `LOGICALREF` |
| I021_06_INVEXIMLINES_I2 | evet | `INVOICEREF`, `STTRANSREF` |
| I021_06_INVEXIMLINES_I4 |  | `STTRANSREF` |
