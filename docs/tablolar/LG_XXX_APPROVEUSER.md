---
hide:
  - navigation
---

# APPROVEUSER

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_APPROVEUSER</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>8</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `RECORDREF`<span class="ty">int?</span> | İlgili kayıt referansı<span class="en">Related record reference</span> |
| 3 | `RECORDTYPE`<span class="ty">smallint?</span> | İlgili kayıt türü<span class="en">Related record type</span> |
| 4 | `USERNR`<span class="ty">smallint?</span> | Kullanıcı numarası<span class="en">User number</span> |
| 5 | `STATUS`<span class="ty">smallint?</span> | Durum<span class="en">Status</span> |
| 6 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 7 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 8 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_APPROVEUSER_I1 | evet | `LOGICALREF` |
