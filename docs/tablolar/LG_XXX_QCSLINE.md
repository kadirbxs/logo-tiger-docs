---
hide:
  - navigation
---

# QCSLINE

<p class="lede">Kalite kontrol seti satırları<span class="en">Quality control set lines</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_QCSLINE</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>26</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `CODE`<span class="ty">varchar(25)?</span> | Kalite kontrol satır kodu<span class="en">Inspection line code</span> |
| 3 | `NAME`<span class="ty">varchar(101)?</span> | Kalite kontrol satırı açıklaması<span class="en">Inspection line description</span> |
| 4 | `SETREF`<span class="ty">int?</span> | Kalite kontrol seti referansı<span class="en">Inspection set reference</span> |
| 5 | `QTYPE`<span class="ty">smallint?</span> | Kalite kontrol tipi<span class="en">Inspection type</span> |
| 6 | `QUNIT`<span class="ty">varchar(11)?</span> | Kalite kontrol birimi<span class="en">Quality control unit</span> |
| 7 | `TOOLCODE`<span class="ty">varchar(25)?</span> | Kalite kontrol aracı<span class="en">Inspection tool</span> |
| 8 | `CONTROLLER`<span class="ty">smallint?</span> | Kontrol sorumlusu<span class="en">Inspector</span> |
| 9 | `INSPPOINT`<span class="ty">smallint?</span> | Kontrol noktası<span class="en">Inspection point</span> |
| 10 | `INSPFICHES1`<span class="ty">smallint?</span> | Malzeme yönetimi fişleri<span class="en">Material management vouchers</span> |
| 11 | `INSPFICHES2`<span class="ty">smallint?</span> | Satınalma irsaliyeleri<span class="en">Purchase receipts</span> |
| 12 | `INSPFICHES3`<span class="ty">smallint?</span> | Satış dağıtım irsaliyeleri<span class="en">Sales &amp; distribution dispatches</span> |
| 13 | `IMPORTANCE`<span class="ty">varchar(11)?</span> | Öncelik derecesi<span class="en">Priority degree</span> |
| 14 | `FREQUENCY`<span class="ty">float?</span> | Kalite kontrol periyodu<span class="en">Inspection frequency</span> |
| 15 | `COUNTER`<span class="ty">float?</span> | Kontrol sayısı<span class="en">Inspection count</span> |
| 16 | `SAMPLESIZE`<span class="ty">float?</span> | Numune miktarı<span class="en">Sample quantity</span> |
| 17 | `NOMVAL`<span class="ty">float?</span> | Nominal değer<span class="en">Nominal value</span> |
| 18 | `MINVAL`<span class="ty">float?</span> | Asgari değer<span class="en">Minimum value</span> |
| 19 | `MAXVAL`<span class="ty">float?</span> | Azami değer<span class="en">Maximum value</span> |
| 20 | `MINTOL`<span class="ty">float?</span> | (-) tolerans<span class="en">(-)Tolerance</span> |
| 21 | `MAXTOL`<span class="ty">float?</span> | (+) tolerans<span class="en">(+)Tolerance</span> |
| 22 | `EXPLINE`<span class="ty">varchar(251)?</span> | Açıklama satırı<span class="en">Description line</span> |
| 23 | `CONFORMRATE`<span class="ty">smallint?</span> | Kabul oranı (%)<span class="en">Nonconf.Accept.(%)</span> |
| 24 | `LINENO_`<span class="ty">smallint?</span> | Satır numarası<span class="en">Line number</span> |
| 25 | `TOOLREF`<span class="ty">int?</span> | Araç referansı<span class="en">Tool reference</span> |
| 26 | `IMPORTANCEVAL`<span class="ty">float?</span> |  |

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `SETREF` | [QCSET](LG_XXX_QCSET.md) | `LOGICALREF` |  |
| `TOOLREF` | [ITEMS](LG_XXX_ITEMS.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_QCSLINE_I1 | evet | `LOGICALREF` |
| I021_QCSLINE_I2 |  | `CODE` |
| I021_QCSLINE_I3 |  | `NAME` |
| I021_QCSLINE_I4 |  | `SETREF`, `LINENO_` |
| I021_QCSLINE_I5 | evet | `SETREF`, `CODE` |
