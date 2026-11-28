---
hide:
  - navigation
---

# L_NET

<p class="lede">Ağ kilit kayıtları<span class="en">Network lock records</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>L_NET</dd></div>
<div><dt>Kapsam</dt><dd>Sistem</dd></div>
<div><dt>Alan</dt><dd>5</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `LOCKSTR`<span class="ty">varchar(41)?</span> |  |
| 3 | `COUNTER`<span class="ty">int?</span> |  |
| 4 | `SESSIONCODE`<span class="ty">varchar(25)?</span> | Oturum kodu<span class="en">Session code</span> |
| 5 | `PROGRAMNAME`<span class="ty">varchar(129)?</span> | Program adı<span class="en">Program name</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| NET_I1 | evet | `LOGICALREF` |
| NET_I2 | evet | `LOCKSTR` |
