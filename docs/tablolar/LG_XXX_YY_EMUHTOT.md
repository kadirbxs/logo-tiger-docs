---
hide:
  - navigation
---

# EMUHTOT

<p class="lede">Muhasebe hesapları aylık toplamları<span class="en">Monthly general ledger totals</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_EMUHTOT</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>17</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `ACCOUNTREF`<span class="ty">int?</span> | Muhasebe hesabı referansı<span class="en">GL account reference</span> |
| 3 | `TRANCOUNT`<span class="ty">int?</span> | Hareket sayısı<span class="en">Transaction count</span> |
| 4 | `TOTTYPE`<span class="ty">smallint?</span> | Hesap özeti toplam türü<span class="en">Account summary total type</span> |
| 5 | `MONTH_`<span class="ty">smallint?</span> | Ay<span class="en">Month</span> |
| 6 | `DEBIT`<span class="ty">float?</span> | Borç<span class="en">Debit</span> |
| 7 | `CREDIT`<span class="ty">float?</span> | Alacak<span class="en">Credit</span> |
| 8 | `DEBITREM`<span class="ty">float?</span> | Kullanımda değil<span class="en">Not in use</span> |
| 9 | `CREDITREM`<span class="ty">float?</span> | Kullanımda değil<span class="en">Not in use</span> |
| 10 | `DEBITINFL`<span class="ty">float?</span> | Enflasyon borç toplamı<span class="en">Inflation debit total</span> |
| 11 | `CREDITINFL`<span class="ty">float?</span> | Enflasyon alacak toplamı<span class="en">Inflation credit total</span> |
| 12 | `YEAR_`<span class="ty">smallint?</span> | Yıl<span class="en">Year</span> |
| 13 | `BRANCH`<span class="ty">smallint?</span> | İşyeri numarası<span class="en">Division (branch) number</span> |
| 14 | `DEPARTMENT`<span class="ty">smallint?</span> | Bölüm numarası<span class="en">Department number</span> |
| 15 | `DEBITRESRV`<span class="ty">float?</span> |  |
| 16 | `CREDITRESRV`<span class="ty">float?</span> |  |
| 17 | `CURRTYP`<span class="ty">smallint?</span> | Döviz türü<span class="en">Currency type</span> |

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `ACCOUNTREF` | [EMUHACC](LG_XXX_EMUHACC.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_EMUHTOT_I1 | evet | `LOGICALREF` |
| I021_06_EMUHTOT_I2 | evet | `ACCOUNTREF`, `TOTTYPE`, `YEAR_`, `MONTH_`, `BRANCH`, `DEPARTMENT`, `CURRTYP` |
| I021_06_EMUHTOT_I3 | evet | `ACCOUNTREF`, `TOTTYPE`, `DEPARTMENT`, `BRANCH`, `CURRTYP`, `YEAR_`, `MONTH_` |
