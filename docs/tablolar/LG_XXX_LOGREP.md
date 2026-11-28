---
hide:
  - navigation
---

# LOGREP

<p class="lede">Log kayıtları<span class="en">Log records</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_LOGREP</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>9</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `LOGTYPE`<span class="ty">smallint?</span> | İzleme türü<span class="en">Kept log type</span> |
| 3 | `LINENR`<span class="ty">int?</span> | Satır numarası<span class="en">Line number</span> |
| 4 | `LINETYPE`<span class="ty">smallint?</span> | Log satır türü<span class="en">Log line type</span> |
| 5 | `LINEEXP`<span class="ty">varchar(201)?</span> | Satır açıklaması<span class="en">Line description</span> |
| 6 | `MSGNUM1`<span class="ty">int?</span> | Mesaj numarası 1<span class="en">Message number 1</span> |
| 7 | `MSGNUM2`<span class="ty">int?</span> | Mesaj numarası 2<span class="en">Message number 2</span> |
| 8 | `SESSIONCODE`<span class="ty">varchar(61)?</span> | Oturum kodu<span class="en">Session code</span> |
| 9 | `LINEEXPLAIN2`<span class="ty">varchar(201)?</span> | Satır açıklaması 2<span class="en">Line description 2</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_LOGREP_I1 | evet | `LOGICALREF` |
| I021_LOGREP_I2 |  | `LOGTYPE`, `SESSIONCODE`, `LINENR` |
