---
hide:
  - navigation
---

# LEASINGREG

<p class="lede">Kiralama kayıtları<span class="en">Leasing records</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_LEASINGREG</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>40</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `REGNR`<span class="ty">varchar(17)?</span> |  |
| 3 | `DESCRIPTION`<span class="ty">varchar(121)?</span> | Açıklama<span class="en">Description</span> |
| 4 | `BEGDATE`<span class="ty">datetime?</span> | Başlangıç tarihi<span class="en">Start date</span> |
| 5 | `ENDDATE`<span class="ty">datetime?</span> | Bitiş tarihi<span class="en">End date</span> |
| 6 | `SPECODE`<span class="ty">varchar(11)?</span> | Özel kod<span class="en">Special code</span> |
| 7 | `CYPHCODE`<span class="ty">varchar(11)?</span> | Yetki kodu<span class="en">Authorization code</span> |
| 8 | `DOCODE`<span class="ty">varchar(33)?</span> | Belge numarası<span class="en">Document number</span> |
| 9 | `BRANCH`<span class="ty">smallint?</span> | İşyeri numarası<span class="en">Division (branch) number</span> |
| 10 | `DEPARTMENT`<span class="ty">smallint?</span> | Bölüm numarası<span class="en">Department number</span> |
| 11 | `CAPIBLOCK_CREATEDBY`<span class="ty">smallint?</span> | Kaydı oluşturan kullanıcı<span class="en">User who created the record</span> |
| 12 | `CAPIBLOCK_CREADEDDATE`<span class="ty">datetime?</span> | Oluşturma tarihi<span class="en">Creation date</span> |
| 13 | `CAPIBLOCK_CREATEDHOUR`<span class="ty">smallint?</span> | Oluşturma saati<span class="en">Creation hour</span> |
| 14 | `CAPIBLOCK_CREATEDMIN`<span class="ty">smallint?</span> | Oluşturma dakikası<span class="en">Creation minute</span> |
| 15 | `CAPIBLOCK_CREATEDSEC`<span class="ty">smallint?</span> | Oluşturma saniyesi<span class="en">Creation second</span> |
| 16 | `CAPIBLOCK_MODIFIEDBY`<span class="ty">smallint?</span> | Kaydı son değiştiren kullanıcı<span class="en">User who last modified the record</span> |
| 17 | `CAPIBLOCK_MODIFIEDDATE`<span class="ty">datetime?</span> | Son değişiklik tarihi<span class="en">Last modification date</span> |
| 18 | `CAPIBLOCK_MODIFIEDHOUR`<span class="ty">smallint?</span> | Son değişiklik saati<span class="en">Last modification hour</span> |
| 19 | `CAPIBLOCK_MODIFIEDMIN`<span class="ty">smallint?</span> | Son değişiklik dakikası<span class="en">Last modification minute</span> |
| 20 | `CAPIBLOCK_MODIFIEDSEC`<span class="ty">smallint?</span> | Son değişiklik saniyesi<span class="en">Last modification second</span> |
| 21 | `PRINTCNT`<span class="ty">smallint?</span> | Yazdırılma sayısı<span class="en">Print count</span> |
| 22 | `ACCOUNTED`<span class="ty">smallint?</span> | Muhasebeleştirildi<span class="en">Posted to accounting</span> |
| 23 | `ACCFICHEREF`<span class="ty">int?</span> | Muhasebe fişi referansı<span class="en">Accounting voucher reference</span> |
| 24 | `RIGHTSACCREF`<span class="ty">int?</span> |  |
| 25 | `SDEBTCOSTACCREF`<span class="ty">int?</span> | Kısa vadeli kiralama borçlanma maliyetleri muhasebe hesabı referansı<span class="en">Short-term lease borrowing costs GL account reference</span> |
| 26 | `LDEBTCOSTACCREF`<span class="ty">int?</span> |  |
| 27 | `SDEBTACCREF`<span class="ty">int?</span> | Kısa vadeli kiralama borçları muhasebe hesabı referansı<span class="en">Short-term lease liabilities GL account reference</span> |
| 28 | `LDEBTACCREF`<span class="ty">int?</span> |  |
| 29 | `RIGHTSCNTRREF`<span class="ty">int?</span> |  |
| 30 | `SDEBTCOSTCNTRREF`<span class="ty">int?</span> | Kısa vadeli kiralama borçlanma maliyetleri masraf merkezi referansı<span class="en">Short-term lease borrowing costs cost center reference</span> |
| 31 | `LDEBTCOSTCNTRREF`<span class="ty">int?</span> |  |
| 32 | `SDEBTCNTRREF`<span class="ty">int?</span> | Kısa vadeli kiralama borçları masraf merkezi referansı<span class="en">Short-term lease liabilities cost center reference</span> |
| 33 | `LDEBTCNTRREF`<span class="ty">int?</span> |  |
| 34 | `PRINTDATE`<span class="ty">datetime?</span> | Yazdırılma tarihi<span class="en">Print date</span> |
| 35 | `DEPACCREF`<span class="ty">int?</span> |  |
| 36 | `INTCNTRREF`<span class="ty">int?</span> | Faiz masraf merkezi referansı<span class="en">Interest cost center reference</span> |
| 37 | `DEPCNTRREF`<span class="ty">int?</span> |  |
| 38 | `RENTTYPE`<span class="ty">smallint?</span> |  |
| 39 | `CLIENTREF`<span class="ty">int?</span> | Cari hesap referansı<span class="en">Account reference</span> |
| 40 | `INTACCREF`<span class="ty">int?</span> | Faiz muhasebe hesabı referansı<span class="en">Interest GL account reference</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_LEASINGREG_I1 | evet | `LOGICALREF` |
| I021_LEASINGREG_I2 | evet | `REGNR` |
