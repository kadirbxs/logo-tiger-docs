---
hide:
  - navigation
---

# TMPACASGN

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_TMPACASGN</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>10</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `DIIBLINEREF`<span class="ty">int?</span> | DİİB satırı referansı<span class="en">Inward processing license line reference</span> |
| 3 | `INVEXIMLINEREF`<span class="ty">int?</span> |  |
| 4 | `CLSDAMOUNT`<span class="ty">float?</span> |  |
| 5 | `CLSDUOMREF`<span class="ty">int?</span> |  |
| 6 | `CLSDUSREF`<span class="ty">int?</span> |  |
| 7 | `CLSDTOTAL`<span class="ty">float?</span> |  |
| 8 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 9 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 10 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_TMPACASGN_I1 | evet | `LOGICALREF` |
