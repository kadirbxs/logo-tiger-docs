---
hide:
  - navigation
---

# L_MESSAGES

<p class="lede">Kullanıcı mesajları<span class="en">User messages</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>L_MESSAGES</dd></div>
<div><dt>Kapsam</dt><dd>Sistem</dd></div>
<div><dt>Alan</dt><dd>19</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `PRIORITY`<span class="ty">smallint?</span> | Öncelik<span class="en">Priority</span> |
| 3 | `READFLAG`<span class="ty">smallint?</span> | Okundu<span class="en">Read</span> |
| 4 | `SENDEDCOPY`<span class="ty">smallint?</span> |  |
| 5 | `DATE_`<span class="ty">datetime?</span> | Tarih<span class="en">Date</span> |
| 6 | `FROMUSERNR`<span class="ty">smallint?</span> | Gönderen kullanıcı numarası<span class="en">Sender user number</span> |
| 7 | `FROMUSER`<span class="ty">varchar(201)?</span> | Gönderen kullanıcı<span class="en">Sender user</span> |
| 8 | `TOUSERNR`<span class="ty">smallint?</span> | Alıcı kullanıcı numarası<span class="en">Recipient user number</span> |
| 9 | `TOUSER`<span class="ty">varchar(201)?</span> | Alıcı kullanıcı<span class="en">Recipient user</span> |
| 10 | `SUBJECT`<span class="ty">varchar(201)?</span> | Konu<span class="en">Subject</span> |
| 11 | `TIME_`<span class="ty">int?</span> | Zaman<span class="en">Time</span> |
| 12 | `LDATA`<span class="ty">image?</span> | İkili veri içeriği<span class="en">Binary data content</span> |
| 13 | `RELATEDNO`<span class="ty">varchar(33)?</span> | İlgili belge numarası<span class="en">Related document number</span> |
| 14 | `FIRMNR`<span class="ty">smallint?</span> | Firma numarası<span class="en">Firm number</span> |
| 15 | `RELATEDTYP`<span class="ty">smallint?</span> | İlgili kayıt türü<span class="en">Related record type</span> |
| 16 | `CARDTYPE`<span class="ty">smallint?</span> |  |
| 17 | `RELATEDREF`<span class="ty">int?</span> | İlgili kayıt referansı<span class="en">Related record reference</span> |
| 18 | `OPERATIONMSG`<span class="ty">varchar(201)?</span> |  |
| 19 | `OPERATIONTYP`<span class="ty">smallint?</span> |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| MESSAGES_I1 | evet | `LOGICALREF` |
| MESSAGES_I2 |  | `FROMUSERNR` |
| MESSAGES_I3 |  | `TOUSERNR` |
| MESSAGES_I4 |  | `DATE_`, `TIME_`, `PRIORITY` |
