---
hide:
  - navigation
---

# L_LNGEXCLS

<p class="lede">Sistem kayıt alanlarının dil karşılıkları<span class="en">System field translations per language</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>L_LNGEXCLS</dd></div>
<div><dt>Kapsam</dt><dd>Sistem</dd></div>
<div><dt>Alan</dt><dd>9</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `DOCID`<span class="ty">int?</span> |  |
| 3 | `DOCREF`<span class="ty">int?</span> | Belge referansı<span class="en">Document reference</span> |
| 4 | `FIELDID`<span class="ty">int?</span> | Alan numarası<span class="en">Field ID</span> |
| 5 | `LANGID`<span class="ty">smallint?</span> | Dil<span class="en">Language</span> |
| 6 | `FIELDCONT`<span class="ty">varchar(256)?</span> | Alanın çevrilmiş içeriği<span class="en">Translated field content</span> |
| 7 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 8 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 9 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| LNGEXCLS_I1 | evet | `LOGICALREF` |
| LNGEXCLS_I2 | evet | `DOCID`, `DOCREF`, `FIELDID`, `LANGID` |
