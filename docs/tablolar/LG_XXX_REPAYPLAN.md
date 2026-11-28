---
hide:
  - navigation
---

# REPAYPLAN

<p class="lede">LG_REPAYPLAN</p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_REPAYPLAN</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>13</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `PRIORITY`<span class="ty">smallint?</span> | Öncelik<span class="en">Priority</span> |
| 3 | `DEALINGTYPE`<span class="ty">smallint?</span> | Ödeme türü<span class="en">Dealing type</span> |
| 4 | `BEGDATE`<span class="ty">datetime?</span> | Başlangıç tarihi<span class="en">Start date</span> |
| 5 | `ENDDATE`<span class="ty">datetime?</span> | Bitiş tarihi<span class="en">End date</span> |
| 6 | `FIRSTPAYTERM`<span class="ty">varchar(8)?</span> | Erken ödeme vadesi<span class="en">Prepayment due date</span> |
| 7 | `REMPAYTERM`<span class="ty">varchar(8)?</span> | Diğer ödeme vadesi<span class="en">Other payment due date</span> |
| 8 | `BANKACCREF`<span class="ty">int?</span> | Banka hesabı referansı<span class="en">Bank account reference</span> |
| 9 | `POSCOMSN`<span class="ty">float?</span> | Hizmet komisyonu<span class="en">Service commission</span> |
| 10 | `POINTCOMSN`<span class="ty">float?</span> | Komisyon puanı<span class="en">Point commission</span> |
| 11 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 12 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 13 | `ORGLOGICALREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_REPAYPLAN_I1 | evet | `LOGICALREF` |
| I021_REPAYPLAN_I2 |  | `REMPAYTERM` |
