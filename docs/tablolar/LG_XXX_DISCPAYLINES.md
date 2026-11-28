---
hide:
  - navigation
---

# DISCPAYLINES

<p class="lede">Ödeme planı satırı indirim oranları<span class="en">Payment plan line discount rates</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_DISCPAYLINES</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>9</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `PAYPLANREF`<span class="ty">int?</span> | Ödeme planı referansı<span class="en">Payment plan reference</span> |
| 3 | `PAYLINEREF`<span class="ty">int?</span> | Ödeme satırı referansı<span class="en">Payment line reference</span> |
| 4 | `DAY_`<span class="ty">varchar(8)?</span> | Gün<span class="en">Day</span> |
| 5 | `DISCRATE`<span class="ty">float?</span> | İndirim oranı<span class="en">Discount rate</span> |
| 6 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 7 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 8 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 9 | `WFSTATUS`<span class="ty">int?</span> | İş akışı durumu<span class="en">Workflow status</span> |

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `PAYPLANREF` | [PAYPLANS](LG_XXX_PAYPLANS.md) | `LOGICALREF` |  |
| `PAYLINEREF` | [PAYLINES](LG_XXX_PAYLINES.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_DISCPAYLINES_I1 | evet | `LOGICALREF` |
| I021_DISCPAYLINES_I2 | evet | `PAYLINEREF`, `DAY_` |
