---
hide:
  - navigation
---

# L_LOG

<p class="lede">Sistem log kayıtları<span class="en">System log records</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>L_LOG</dd></div>
<div><dt>Kapsam</dt><dd>Sistem</dd></div>
<div><dt>Alan</dt><dd>8</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `LOGTYPE`<span class="ty">smallint?</span> |  |
| 3 | `LINENR`<span class="ty">int?</span> | Satır numarası<span class="en">Line number</span> |
| 4 | `LINETYPE`<span class="ty">smallint?</span> | Satır türü<span class="en">Line type</span> |
| 5 | `LINEEXP`<span class="ty">varchar(121)?</span> | Satır açıklaması<span class="en">Line description</span> |
| 6 | `MSGNUM1`<span class="ty">int?</span> | Mesaj numarası 1<span class="en">Message number 1</span> |
| 7 | `MSGNUM2`<span class="ty">int?</span> | Mesaj numarası 2<span class="en">Message number 2</span> |
| 8 | `SESSIONCODE`<span class="ty">varchar(61)?</span> | Oturum kodu<span class="en">Session code</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| LOG_I1 | evet | `LOGICALREF` |
| LOG_I2 |  | `LOGTYPE`, `SESSIONCODE`, `LINENR` |
