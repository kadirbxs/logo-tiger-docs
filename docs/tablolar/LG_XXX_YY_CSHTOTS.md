---
hide:
  - navigation
---

# CSHTOTS

<p class="lede">Kasa toplamları<span class="en">Cash register totals</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_CSHTOTS</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>8</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `CARDREF`<span class="ty">int?</span> | Kasa referansı<span class="en">Cash register reference</span> |
| 3 | `TOTTYPE`<span class="ty">smallint?</span> | Nakit toplam türü<span class="en">Cash total type</span> |
| 4 | `DAY_`<span class="ty">smallint?</span> | Gün<span class="en">Day</span> |
| 5 | `DEBIT`<span class="ty">float?</span> | Borç<span class="en">Debit</span> |
| 6 | `CREDIT`<span class="ty">float?</span> | Alacak<span class="en">Credit</span> |
| 7 | `DATE_`<span class="ty">datetime?</span> | Tarih<span class="en">Date</span> |
| 8 | `CURRTYP`<span class="ty">smallint?</span> | Döviz türü<span class="en">Currency type</span> |

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `CARDREF` | [KSCARD](LG_XXX_KSCARD.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_CSHTOTS_I1 | evet | `LOGICALREF` |
| I021_06_CSHTOTS_I2 | evet | `CARDREF`, `TOTTYPE`, `DAY_`, `DATE_`, `CURRTYP` |
