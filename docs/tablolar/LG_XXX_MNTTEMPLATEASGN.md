---
hide:
  - navigation
---

# MNTTEMPLATEASGN

<p class="lede">Bakım şablonu atamaları<span class="en">Maintenance template assignments</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_MNTTEMPLATEASGN</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>16</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `ITEMREF`<span class="ty">int?</span> | Malzeme referansı<span class="en">Item reference</span> |
| 3 | `FAREGREF`<span class="ty">int?</span> | Sabit kıymet kaydı referansı<span class="en">Fixed asset record reference</span> |
| 4 | `TEMPLATEREF`<span class="ty">int?</span> | Şablon referansı<span class="en">Template reference</span> |
| 5 | `BEGDATE`<span class="ty">datetime?</span> | Başlangıç tarihi<span class="en">Start date</span> |
| 6 | `ENDDATE`<span class="ty">datetime?</span> | Bitiş tarihi<span class="en">End date</span> |
| 7 | `MNTPREVENTIVE`<span class="ty">smallint?</span> | Önleyici bakım<span class="en">Preventive maintenance</span> |
| 8 | `MNTINCIDENTAL`<span class="ty">smallint?</span> | Arızi bakım<span class="en">Incidental maintenance</span> |
| 9 | `MNTPERIODICAL`<span class="ty">smallint?</span> | Periyodik bakım<span class="en">Periodical maintenance</span> |
| 10 | `FACTORYNR`<span class="ty">smallint?</span> | Fabrika numarası<span class="en">Factory number</span> |
| 11 | `PRIORITY`<span class="ty">smallint?</span> | Öncelik<span class="en">Priority</span> |
| 12 | `LINENR`<span class="ty">smallint?</span> | Satır numarası<span class="en">Line number</span> |
| 13 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 14 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 15 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 16 | `GUID`<span class="ty">varchar(37)?</span> | Kaydın genel benzersiz kimliği<span class="en">Globally unique record identifier</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_MNTTEMPLATEASGN_I1 | evet | `LOGICALREF` |
