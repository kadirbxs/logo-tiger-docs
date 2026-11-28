---
hide:
  - navigation
---

# ADDTAXLINE

<p class="lede">Ek vergi oran satırları<span class="en">Additional tax rate lines</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_ADDTAXLINE</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>20</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `ADDTAXREF`<span class="ty">int?</span> | Ek vergi referansı<span class="en">Additional tax reference</span> |
| 3 | `BEGDATE`<span class="ty">datetime?</span> | Başlangıç tarihi<span class="en">Begin date</span> |
| 4 | `TAXTYPE`<span class="ty">smallint?</span> | Vergi türü<span class="en">Tax type</span> |
| 5 | `RATE`<span class="ty">float?</span> | Oran<span class="en">Rate</span> |
| 6 | `AMOUNT`<span class="ty">float?</span> | Tutar<span class="en">Amount</span> |
| 7 | `UNITTYPE`<span class="ty">smallint?</span> | Birim türü<span class="en">Unit type</span> |
| 8 | `UNITSETREF`<span class="ty">int?</span> | Birim seti referansı<span class="en">Unit set reference</span> |
| 9 | `UNITREF`<span class="ty">int?</span> | Birim referansı<span class="en">Unit reference</span> |
| 10 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 11 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 12 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 13 | `DISCAMOUNT`<span class="ty">float?</span> | İndirim tutarı<span class="en">Discount amount</span> |
| 14 | `EXCEPTRATE`<span class="ty">float?</span> | İstisna oranı<span class="en">Exemption rate</span> |
| 15 | `EXCEPTAMOUNT`<span class="ty">float?</span> | İstisna tutarı<span class="en">Exemption amount</span> |
| 16 | `COLLECTRATE`<span class="ty">float?</span> |  |
| 17 | `COLLECTAMOUNT`<span class="ty">float?</span> |  |
| 18 | `FCSPECODE`<span class="ty">varchar(11)?</span> |  |
| 19 | `TRSPECODE`<span class="ty">varchar(17)?</span> |  |
| 20 | `TRSPECODE2`<span class="ty">varchar(41)?</span> |  |

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `ADDTAXREF` | [ADDTAX](LG_XXX_ADDTAX.md) | `LOGICALREF` |  |
| `UNITSETREF` | [UNITSETF](LG_XXX_UNITSETF.md) | `LOGICALREF` |  |
| `UNITREF` | [UNITSETL](LG_XXX_UNITSETL.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_ADDTAXLINE_I1 | evet | `LOGICALREF` |
| I021_ADDTAXLINE_I2 |  | `ADDTAXREF` |
