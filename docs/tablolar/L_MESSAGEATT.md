---
hide:
  - navigation
---

# L_MESSAGEATT

<p class="lede">Kullanıcı mesajı ekleri<span class="en">User message attachments</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>L_MESSAGEATT</dd></div>
<div><dt>Kapsam</dt><dd>Sistem</dd></div>
<div><dt>Alan</dt><dd>6</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `MESSAGEREF`<span class="ty">int?</span> | Mesaj referansı<span class="en">Message reference</span> |
| 3 | `ATTIDX`<span class="ty">smallint?</span> |  |
| 4 | `FILENAME`<span class="ty">varchar(251)?</span> | Dosya adı<span class="en">File name</span> |
| 5 | `FILESIZE`<span class="ty">float?</span> | Dosya boyutu<span class="en">File size</span> |
| 6 | `LDATA`<span class="ty">image?</span> | İkili veri içeriği<span class="en">Binary data content</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| MESSAGEATT_I1 | evet | `LOGICALREF` |
| MESSAGEATT_I2 |  | `MESSAGEREF` |
