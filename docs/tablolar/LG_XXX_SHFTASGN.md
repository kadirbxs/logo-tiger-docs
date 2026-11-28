---
hide:
  - navigation
---

# SHFTASGN

<p class="lede">Vardiya atamaları<span class="en">Shift assignments</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_SHFTASGN</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>10</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `SOURCETYPE`<span class="ty">smallint?</span> | Kaynak tipi<span class="en">Resource type</span> |
| 3 | `SOURCEREF`<span class="ty">int?</span> | Kaynak referansı<span class="en">Resource reference</span> |
| 4 | `SHIFTREF`<span class="ty">int?</span> | Vardiya referansı<span class="en">Shift reference</span> |
| 5 | `BEGDATE`<span class="ty">datetime?</span> | Başlangıç günü<span class="en">Beginning day</span> |
| 6 | `LINENR`<span class="ty">smallint?</span> | Satır numarası<span class="en">Line number</span> |
| 7 | `SHIFTTREF`<span class="ty">int?</span> | Vardiya zamanı referansı<span class="en">Shift time reference</span> |
| 8 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 9 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 10 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `SOURCEREF` | [EMPLOYEE](LG_XXX_EMPLOYEE.md) | `LOGICALREF` | SOURCETYPE = 0 |
| `SOURCEREF` | [EMPGROUP](LG_XXX_EMPGROUP.md) | `LOGICALREF` | SOURCETYPE = 1 |
| `SOURCEREF` | [WORKSTAT](LG_XXX_WORKSTAT.md) | `LOGICALREF` | SOURCETYPE = 2 |
| `SOURCEREF` | [WSGRPF](LG_XXX_WSGRPF.md) | `LOGICALREF` | SOURCETYPE = 3 |
| `SHIFTREF` | [SHIFT](LG_XXX_SHIFT.md) | `LOGICALREF` |  |
| `SHIFTTREF` | [SHFTTIME](LG_XXX_SHFTTIME.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_SHFTASGN_I1 | evet | `LOGICALREF` |
| I021_SHFTASGN_I2 |  | `SOURCEREF`, `SHIFTREF`, `SHIFTTREF`, `SOURCETYPE` |
| I021_SHFTASGN_I3 |  | `SHIFTREF`, `SOURCEREF`, `SHIFTTREF`, `SOURCETYPE` |
| I021_SHFTASGN_I4 |  | `SOURCEREF`, `LINENR` |
| I021_SHFTASGN_I5 |  | `SOURCETYPE`, `SOURCEREF`, `SHIFTREF` |
| I021_SHFTASGN_I6 |  | `SOURCETYPE`, `SHIFTREF`, `SOURCEREF` |
| I021_SHFTASGN_I7 |  | `SOURCETYPE`, `SOURCEREF`, `LINENR` |
| I021_SHFTASGN_I8 |  | `SOURCEREF`, `SHIFTREF`, `SOURCETYPE`, `BEGDATE` |
