---
hide:
  - navigation
---

# SUPPEVALTRANS

<p class="lede">Tedarikçi değerlendirme hareketleri<span class="en">Supplier evaluation transactions</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_SUPPEVALTRANS</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>18</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `SPEVALFICHEREF`<span class="ty">int?</span> | Tedarikçi değerlendirme fişi referansı<span class="en">Supplier evaluation slip reference</span> |
| 3 | `FICHENO`<span class="ty">varchar(17)?</span> | Fiş numarası<span class="en">Voucher number</span> |
| 4 | `DATE_`<span class="ty">datetime?</span> | Tarih<span class="en">Date</span> |
| 5 | `TIME_`<span class="ty">int?</span> | Zaman<span class="en">Time</span> |
| 6 | `BEGDATE`<span class="ty">datetime?</span> | Başlangıç tarihi<span class="en">Start date</span> |
| 7 | `ENDDATE`<span class="ty">datetime?</span> | Bitiş tarihi<span class="en">End date</span> |
| 8 | `CLIENTREF`<span class="ty">int?</span> | Cari hesap referansı<span class="en">Account reference</span> |
| 9 | `ITEMREF`<span class="ty">int?</span> | Malzeme referansı<span class="en">Item reference</span> |
| 10 | `VARIANTREF`<span class="ty">int?</span> | Varyant referansı<span class="en">Variant reference</span> |
| 11 | `SPEVALCRSETREF`<span class="ty">int?</span> | Tedarikçi değerlendirme kriter seti referansı<span class="en">Supplier evaluation criteria set reference</span> |
| 12 | `SCORE`<span class="ty">float?</span> | Puan<span class="en">Score</span> |
| 13 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 14 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 15 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 16 | `WFSTATUS`<span class="ty">int?</span> | İş akışı durumu<span class="en">Workflow status</span> |
| 17 | `TEXTINC`<span class="ty">smallint?</span> | Ek açıklama (metin) var<span class="en">Has attached text</span> |
| 18 | `GUID`<span class="ty">varchar(37)?</span> | Kaydın genel benzersiz kimliği<span class="en">Globally unique record identifier</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_SUPPEVALTRANS_I1 | evet | `LOGICALREF` |
| I021_SUPPEVALTRANS_I2 | evet | `FICHENO` |
