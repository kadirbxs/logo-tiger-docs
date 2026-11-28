---
hide:
  - navigation
---

# CLTOTFIL

<p class="lede">Cari hesap aylık toplamları<span class="en">Monthly account totals</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_CLTOTFIL</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>9</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `CARDREF`<span class="ty">int?</span> | Cari hesap referansı<span class="en">Account reference</span> |
| 3 | `TOTTYP`<span class="ty">smallint?</span> | Cari hesap toplam türü<span class="en">AR/AP total type</span> |
| 4 | `MONTH_`<span class="ty">smallint?</span> | Ay<span class="en">Month</span> |
| 5 | `DEBIT`<span class="ty">float?</span> | Borç<span class="en">Debit</span> |
| 6 | `CREDIT`<span class="ty">float?</span> | Alacak<span class="en">Credit</span> |
| 7 | `YEAR_`<span class="ty">smallint?</span> | Yıl<span class="en">Year</span> |
| 8 | `BRANCH`<span class="ty">smallint?</span> | İşyeri numarası<span class="en">Division (branch) number</span> |
| 9 | `DEPARTMENT`<span class="ty">smallint?</span> | Bölüm numarası<span class="en">Department number</span> |

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `CARDREF` | [CLCARD](LG_XXX_CLCARD.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_CLTOTFIL_I1 | evet | `LOGICALREF` |
| I021_06_CLTOTFIL_I2 | evet | `CARDREF`, `TOTTYP`, `MONTH_`, `YEAR_`, `BRANCH`, `DEPARTMENT` |
