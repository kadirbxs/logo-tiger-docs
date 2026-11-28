---
hide:
  - navigation
---

# GUARANTOR

<p class="lede">Kefil bilgileri<span class="en">Guarantor information</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_GUARANTOR</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>24</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `FICHETYPE`<span class="ty">smallint?</span> | Fiş türü<span class="en">Fiche type</span> |
| 3 | `FICHEREF`<span class="ty">int?</span> | Fiş referansı<span class="en">Voucher reference</span> |
| 4 | `GUARANTORNR`<span class="ty">smallint?</span> | Kefil numarası<span class="en">Guarantor number</span> |
| 5 | `GNAMESURNAME`<span class="ty">varchar(201)?</span> | Kefil adı soyadı<span class="en">Guarantor name and surname</span> |
| 6 | `ADDR1`<span class="ty">varchar(201)?</span> | Adres satırı 1<span class="en">Address line 1</span> |
| 7 | `ADDR2`<span class="ty">varchar(201)?</span> | Adres satırı 2<span class="en">Address line 2</span> |
| 8 | `DISTRICT`<span class="ty">varchar(51)?</span> | Semt<span class="en">District</span> |
| 9 | `TOWN`<span class="ty">varchar(51)?</span> | İlçe<span class="en">Town</span> |
| 10 | `CITY`<span class="ty">varchar(21)?</span> | Şehir<span class="en">City</span> |
| 11 | `COUNTRY`<span class="ty">varchar(41)?</span> | Ülke<span class="en">Country</span> |
| 12 | `POSTCODE`<span class="ty">varchar(11)?</span> | Posta kodu<span class="en">Postal code</span> |
| 13 | `TELNRS1`<span class="ty">varchar(51)?</span> | Telefon numarası 1<span class="en">Telephone number 1</span> |
| 14 | `TELNRS2`<span class="ty">varchar(51)?</span> | Telefon numarası 2<span class="en">Telephone number 2</span> |
| 15 | `FAXNR`<span class="ty">varchar(51)?</span> | Faks numarası<span class="en">Fax number</span> |
| 16 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 17 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 18 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 19 | `CLIENTREF`<span class="ty">int?</span> | Cari hesap referansı<span class="en">Account reference</span> |
| 20 | `TAXNR`<span class="ty">varchar(16)?</span> | Vergi numarası<span class="en">Tax number</span> |
| 21 | `TAXOFFICE`<span class="ty">varchar(31)?</span> | Vergi dairesi<span class="en">Tax office</span> |
| 22 | `TAXOFFCODE`<span class="ty">varchar(31)?</span> | Vergi dairesi kodu<span class="en">Tax office code</span> |
| 23 | `BANKBRANCHS`<span class="ty">varchar(17)?</span> | Banka şubesi<span class="en">Bank branch</span> |
| 24 | `BANKACCOUNTS`<span class="ty">varchar(51)?</span> | Banka hesap numarası<span class="en">Bank account number</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_GUARANTOR_I1 | evet | `LOGICALREF` |
| I021_06_GUARANTOR_I2 | evet | `FICHEREF`, `FICHETYPE`, `GUARANTORNR` |
