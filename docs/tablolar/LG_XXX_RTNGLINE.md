---
hide:
  - navigation
---

# RTNGLINE

<p class="lede">Üretim rotası satırları<span class="en">Production routing lines</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_RTNGLINE</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>13</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `ROUTINGREF`<span class="ty">int?</span> | Üretim rotası referansı<span class="en">Production route reference</span> |
| 3 | `LINENO_`<span class="ty">smallint?</span> | Satır numarası<span class="en">Line number</span> |
| 4 | `OPERATIONREF`<span class="ty">int?</span> | İşlem referansı<span class="en">Operation reference</span> |
| 5 | `SPECODE`<span class="ty">varchar(11)?</span> | Özel kod<span class="en">Special code</span> |
| 6 | `COSTRELATED`<span class="ty">smallint?</span> | Bağlı maliyet<span class="en">Cost related</span> |
| 7 | `PLANRELATED`<span class="ty">smallint?</span> | Planlama (related)<span class="en">Planning related</span> |
| 8 | `OUTITEMREF`<span class="ty">int?</span> | Koşul malzeme (sınıf) referansı<span class="en">Conditioning material (class) reference</span> |
| 9 | `LINEEXP`<span class="ty">varchar(51)?</span> | Satır açıklaması<span class="en">Line description</span> |
| 10 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 11 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 12 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 13 | `WFSTATUS`<span class="ty">int?</span> | İş akışı durumu<span class="en">Workflow status</span> |

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `ROUTINGREF` | [ROUTING](LG_XXX_ROUTING.md) | `LOGICALREF` |  |
| `OPERATIONREF` | [OPERTION](LG_XXX_OPERTION.md) | `LOGICALREF` |  |
| `OUTITEMREF` | [ITEMS](LG_XXX_ITEMS.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_RTNGLINE_I1 | evet | `LOGICALREF` |
| I021_RTNGLINE_I2 |  | `ROUTINGREF`, `LINENO_` |
