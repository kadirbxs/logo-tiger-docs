---
hide:
  - navigation
---

# GERMANYDEF

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_GERMANYDEF</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>12</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `DEFTYPE`<span class="ty">smallint?</span> | Ticaret cinsi<span class="en">Business type</span> |
| 3 | `DEFCODE`<span class="ty">varchar(17)?</span> | Kod<span class="en">Code</span> |
| 4 | `DEFEXP1`<span class="ty">varchar(51)?</span> | Açıklama 1<span class="en">Description 1</span> |
| 5 | `DEFEXP2`<span class="ty">varchar(51)?</span> | Açıklama 2<span class="en">Description 2</span> |
| 6 | `DEFEXP3`<span class="ty">varchar(51)?</span> | Açıklama 3<span class="en">Description 3</span> |
| 7 | `DEFEXP4`<span class="ty">varchar(51)?</span> | Açıklama 4<span class="en">Description 4</span> |
| 8 | `DEFEXP5`<span class="ty">varchar(51)?</span> | Açıklama 5<span class="en">Description 5</span> |
| 9 | `DEFEXP6`<span class="ty">varchar(51)?</span> | Açıklama 6<span class="en">Description 6</span> |
| 10 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 11 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 12 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_GERMANYDEF_I1 | evet | `LOGICALREF` |
| I021_GERMANYDEF_I2 | evet | `DEFTYPE`, `DEFCODE` |
