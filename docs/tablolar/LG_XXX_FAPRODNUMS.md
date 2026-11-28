---
hide:
  - navigation
---

# FAPRODNUMS

<p class="lede">Sabit kıymet aylık üretim miktarları<span class="en">Fixed asset monthly production quantities</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_FAPRODNUMS</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>8</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `FAREGREF`<span class="ty">int?</span> | Sabit kıymet kaydı referansı<span class="en">Fixed asset record reference</span> |
| 3 | `YEAR_`<span class="ty">smallint?</span> | Yıl<span class="en">Year</span> |
| 4 | `MONTH_`<span class="ty">smallint?</span> | Ay<span class="en">Month</span> |
| 5 | `AMOUNT`<span class="ty">float?</span> |  |
| 6 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 7 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 8 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_FAPRODNUMS_I1 | evet | `LOGICALREF` |
| I021_FAPRODNUMS_I2 | evet | `FAREGREF`, `YEAR_`, `MONTH_` |
