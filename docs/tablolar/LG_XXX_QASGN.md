---
hide:
  - navigation
---

# QASGN

<p class="lede">Kalite kontrol atamaları<span class="en">Quality control assignments</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_QASGN</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>29</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `SETREF`<span class="ty">int?</span> | Kalite kontrol seti referansı<span class="en">Inspection set reference</span> |
| 3 | `LINEREF`<span class="ty">int?</span> | Kalite kontrol satırı referansı<span class="en">Inspection line reference</span> |
| 4 | `IMPORTANCE`<span class="ty">varchar(11)?</span> | Öncelik derecesi<span class="en">Priority degree</span> |
| 5 | `FREQUENCY`<span class="ty">float?</span> | Kalite kontrol periyodu<span class="en">Inspection frequency</span> |
| 6 | `COUNTER`<span class="ty">float?</span> | Kontrol sayısı<span class="en">Inspection count</span> |
| 7 | `SAMPLESIZE`<span class="ty">float?</span> | Numune miktarı<span class="en">Sample quantity</span> |
| 8 | `NOMVAL`<span class="ty">float?</span> | Nominal değer<span class="en">Nominal value</span> |
| 9 | `MINVAL`<span class="ty">float?</span> | Asgari değer<span class="en">Minimum value</span> |
| 10 | `MINTOL`<span class="ty">float?</span> | (-) tolerans<span class="en">(-) tolerance</span> |
| 11 | `MAXVAL`<span class="ty">float?</span> | Azami değer<span class="en">Maximum value</span> |
| 12 | `PLUSTOL`<span class="ty">float?</span> | (+) tolerans<span class="en">(+) tolerance</span> |
| 13 | `INSPPOINT`<span class="ty">smallint?</span> | Kontrol noktası<span class="en">Inspection point</span> |
| 14 | `INSPFICHES1`<span class="ty">smallint?</span> | Malzeme yönetimi fişleri<span class="en">Material management vouchers</span> |
| 15 | `INSPFICHES2`<span class="ty">smallint?</span> | Satınalma irsaliyeleri<span class="en">Purchase receipts</span> |
| 16 | `INSPFICHES3`<span class="ty">smallint?</span> | Satış dağıtım irsaliyeleri<span class="en">Sales &amp; distribution dispatches</span> |
| 17 | `ASGNREF`<span class="ty">int?</span> | Atama referansı<span class="en">Assignment reference</span> |
| 18 | `OPITEMREF`<span class="ty">int?</span> | Ek malzeme referansı<span class="en">Optional item reference</span> |
| 19 | `ASGNTYPE`<span class="ty">smallint?</span> | Atama türü<span class="en">Assignment type</span> |
| 20 | `VALREF`<span class="ty">int?</span> | Kalite kontrol değeri referansı<span class="en">Inspection value reference</span> |
| 21 | `LINENO_`<span class="ty">smallint?</span> | Satır numarası<span class="en">Line number</span> |
| 22 | `REVISIONNO`<span class="ty">int?</span> | Revizyon numarası<span class="en">Revision number</span> |
| 23 | `CONFORMRATE`<span class="ty">smallint?</span> | Uygunsuzluk kabul oranı (%)<span class="en">Nonconformity acceptance rate (%)</span> |
| 24 | `TOOLCODE`<span class="ty">varchar(25)?</span> | Araç kodu<span class="en">Tool code</span> |
| 25 | `CONTROLLER`<span class="ty">smallint?</span> | Kontrol sorumlusu<span class="en">Inspector</span> |
| 26 | `TOOLREF`<span class="ty">int?</span> | Araç referansı<span class="en">Tool reference</span> |
| 27 | `ORGREVNO`<span class="ty">int?</span> |  |
| 28 | `REVSITEID`<span class="ty">smallint?</span> |  |
| 29 | `IMPORTANCEVAL`<span class="ty">float?</span> |  |

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `SETREF` | [QCSET](LG_XXX_QCSET.md) | `LOGICALREF` |  |
| `LINEREF` | [QCSLINE](LG_XXX_QCSLINE.md) | `LOGICALREF` |  |
| `ASGNREF` | [ITEMS](LG_XXX_ITEMS.md) | `LOGICALREF` | ASGNTYPE=0 |
| `ASGNREF` | [OPERTION](LG_XXX_OPERTION.md) | `LOGICALREF` | ASGNTYPE=2 |
| `OPITEMREF` | [ITEMS](LG_XXX_ITEMS.md) | `LOGICALREF` |  |
| `VALREF` | [QCLVAL](LG_XXX_QCLVAL.md) | `LOGICALREF` |  |
| `TOOLREF` | [ITEMS](LG_XXX_ITEMS.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_QASGN_I1 | evet | `LOGICALREF` |
| I021_QASGN_I2 |  | `ASGNREF`, `SETREF`, `ASGNTYPE`, `LINENO_` |
| I021_QASGN_I3 |  | `ASGNREF`, `SETREF`, `LINEREF`, `VALREF`, `ASGNTYPE`, `LINENO_` |
| I021_QASGN_I4 |  | `ASGNREF`, `SETREF`, `LINEREF`, `VALREF`, `ASGNTYPE` |
| I021_QASGN_I5 |  | `SETREF`, `LINEREF`, `VALREF` |
| I021_QASGN_I6 |  | `ASGNREF`, `ASGNTYPE`, `SETREF` |
| I021_QASGN_I7 |  | `ASGNREF`, `SETREF`, `LINEREF`, `VALREF`, `REVISIONNO`, `ASGNTYPE` |
| I021_QASGN_I8 |  | `ASGNREF`, `REVISIONNO`, `ASGNTYPE` |
| I021_QASGN_I9 |  | `ASGNREF`, `SETREF`, `REVISIONNO`, `ASGNTYPE` |
