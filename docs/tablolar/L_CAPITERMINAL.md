---
hide:
  - navigation
---

# L_CAPITERMINAL

<dl class="facts">
<div><dt>Tam ad</dt><dd>L_CAPITERMINAL</dd></div>
<div><dt>Kapsam</dt><dd>Sistem</dd></div>
<div><dt>Alan</dt><dd>22</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `NR`<span class="ty">smallint?</span> | Numara<span class="en">Number</span> |
| 3 | `CODE`<span class="ty">varchar(18)?</span> | Kod<span class="en">Code</span> |
| 4 | `TATTRIB`<span class="ty">int?</span> |  |
| 5 | `USERNR`<span class="ty">smallint?</span> | Kullanıcı numarası<span class="en">User number</span> |
| 6 | `PRNNR1`<span class="ty">smallint?</span> |  |
| 7 | `PRNNR2`<span class="ty">smallint?</span> |  |
| 8 | `PRNFILES1`<span class="ty">varchar(13)?</span> |  |
| 9 | `PRNFILES2`<span class="ty">varchar(13)?</span> |  |
| 10 | `PRNFILES3`<span class="ty">varchar(13)?</span> |  |
| 11 | `PRNFILES4`<span class="ty">varchar(13)?</span> |  |
| 12 | `PRNFILES5`<span class="ty">varchar(13)?</span> |  |
| 13 | `NAME`<span class="ty">varchar(21)?</span> | Adı<span class="en">Name</span> |
| 14 | `USEREXT`<span class="ty">int?</span> |  |
| 15 | `TASKCODE`<span class="ty">smallint?</span> |  |
| 16 | `GATEWAYADDR`<span class="ty">varchar(81)?</span> | Ağ geçidi adresi<span class="en">Gateway address</span> |
| 17 | `KEY_`<span class="ty">varchar(32)?</span> |  |
| 18 | `PROGID`<span class="ty">smallint?</span> |  |
| 19 | `SERIAL`<span class="ty">int?</span> |  |
| 20 | `LICENCESTR`<span class="ty">varchar(21)?</span> |  |
| 21 | `TERMINFO`<span class="ty">varchar(255)?</span> | Terminal bilgisi<span class="en">Terminal information</span> |
| 22 | `TERMTYPE`<span class="ty">smallint?</span> |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| CAPITERMINAL_I1 | evet | `LOGICALREF` |
| CAPITERMINAL_I2 | evet | `NR` |
| CAPITERMINAL_I3 | evet | `CODE` |
