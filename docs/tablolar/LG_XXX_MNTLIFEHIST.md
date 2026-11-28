---
hide:
  - navigation
---

# MNTLIFEHIST

<p class="lede">Bakım ömür geçmişi<span class="en">Maintenance life history</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_MNTLIFEHIST</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>15</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `ITEMREF`<span class="ty">int?</span> | Malzeme referansı<span class="en">Item reference</span> |
| 3 | `FAREGREF`<span class="ty">int?</span> | Sabit kıymet kaydı referansı<span class="en">Fixed asset record reference</span> |
| 4 | `WSREF`<span class="ty">int?</span> | İş istasyonu referansı<span class="en">Workstation reference</span> |
| 5 | `ORDERFICHEREF`<span class="ty">int?</span> | Bakım iş emri referansı<span class="en">Maintenance order reference</span> |
| 6 | `DATE_`<span class="ty">datetime?</span> | Tarih<span class="en">Date</span> |
| 7 | `LIFETRACKTYPE`<span class="ty">smallint?</span> |  |
| 8 | `LIFETYPE`<span class="ty">smallint?</span> |  |
| 9 | `LIFEVALUE`<span class="ty">float?</span> |  |
| 10 | `OLDUSAGELIFE`<span class="ty">float?</span> | Eski kullanım ömrü<span class="en">Old usage life</span> |
| 11 | `NEWUSAGELIFE`<span class="ty">float?</span> | Yeni kullanım ömrü<span class="en">New usage life</span> |
| 12 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 13 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 14 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 15 | `GUID`<span class="ty">varchar(37)?</span> | Kaydın genel benzersiz kimliği<span class="en">Globally unique record identifier</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_MNTLIFEHIST_I1 | evet | `LOGICALREF` |
