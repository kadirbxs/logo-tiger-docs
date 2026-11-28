---
hide:
  - navigation
---

# L_USERCOM

<dl class="facts">
<div><dt>Tam ad</dt><dd>L_USERCOM</dd></div>
<div><dt>Kapsam</dt><dd>Sistem</dd></div>
<div><dt>Alan</dt><dd>9</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `SENDERUSERNR`<span class="ty">smallint?</span> | Gönderen kullanıcı numarası<span class="en">Sender user number</span> |
| 3 | `RECEIVERUSERNR`<span class="ty">smallint?</span> | Alıcı kullanıcı numarası<span class="en">Recipient user number</span> |
| 4 | `COMTYPE`<span class="ty">smallint?</span> |  |
| 5 | `STATUS`<span class="ty">smallint?</span> | Durum<span class="en">Status</span> |
| 6 | `REQUESTDATE`<span class="ty">varchar(21)?</span> |  |
| 7 | `STARTDATE`<span class="ty">varchar(51)?</span> | Başlangıç tarihi<span class="en">Start date</span> |
| 8 | `CONFIRMDATE`<span class="ty">varchar(21)?</span> |  |
| 9 | `INFO`<span class="ty">varchar(51)?</span> |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| USERCOM_I1 | evet | `LOGICALREF` |
