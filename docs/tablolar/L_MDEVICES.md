---
hide:
  - navigation
---

# L_MDEVICES

<dl class="facts">
<div><dt>Tam ad</dt><dd>L_MDEVICES</dd></div>
<div><dt>Kapsam</dt><dd>Sistem</dd></div>
<div><dt>Alan</dt><dd>7</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `IDMUSERID`<span class="ty">varchar(251)?</span> |  |
| 3 | `DEVICEID`<span class="ty">varchar(251)?</span> | Cihaz kimliği<span class="en">Device ID</span> |
| 4 | `MODEL`<span class="ty">varchar(251)?</span> | Cihaz modeli<span class="en">Device model</span> |
| 5 | `VERSION`<span class="ty">varchar(51)?</span> | Sürüm<span class="en">Version</span> |
| 6 | `OSTYPE`<span class="ty">varchar(51)?</span> | İşletim sistemi türü<span class="en">Operating system type</span> |
| 7 | `TOKEN`<span class="ty">varchar(251)?</span> | Cihaz belirteci (token)<span class="en">Device token</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| MDEVICES_I1 | evet | `LOGICALREF` |
| MDEVICES_I2 |  | `IDMUSERID` |
