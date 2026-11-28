---
hide:
  - navigation
---

# LABORREQ

<p class="lede">Operasyon çalışan gereksinimleri<span class="en">Operation employee requirements</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_LABORREQ</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>6</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `OPREQREF`<span class="ty">int?</span> | Operasyon ihtiyacı referansı<span class="en">Operation requirement reference</span> |
| 3 | `LINENO_`<span class="ty">int?</span> | Satır numarası<span class="en">Line number</span> |
| 4 | `GROUP_`<span class="ty">smallint?</span> | Çalışan grubu<span class="en">Employee group</span> |
| 5 | `EMPREF`<span class="ty">int?</span> | Çalışan kartı referansı<span class="en">Employee card reference</span> |
| 6 | `AMOUNT`<span class="ty">float?</span> | Çalışan sayısı<span class="en">Number of employees</span> |

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `OPREQREF` | [OPRTREQ](LG_XXX_OPRTREQ.md) | `LOGICALREF` |  |
| `EMPREF` | [EMPLOYEE](LG_XXX_EMPLOYEE.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_LABORREQ_I1 | evet | `LOGICALREF` |
| I021_LABORREQ_I2 | evet | `OPREQREF`, `LINENO_`, `GROUP_`, `EMPREF` |
| I021_LABORREQ_I3 | evet | `OPREQREF`, `LINENO_` |
