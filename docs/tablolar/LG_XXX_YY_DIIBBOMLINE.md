---
hide:
  - navigation
---

# DIIBBOMLINE

<p class="lede">Dahilde işleme izin belgesi ihraç-ithal eşleşme satırları<span class="en">Inward processing permit export-import matching lines</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_DIIBBOMLINE</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>10</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `DIIBFICHEREF`<span class="ty">int?</span> | Dahilde işleme izin belgesi referansı<span class="en">Inward processing license reference</span> |
| 3 | `EXPLINEREF`<span class="ty">int?</span> | DİİB satırı referansı<span class="en">DIIB line reference</span> |
| 4 | `IMPLINEREF`<span class="ty">int?</span> | DİİB satırı referansı<span class="en">DIIB line reference</span> |
| 5 | `LINENO_`<span class="ty">smallint?</span> | Satır numarası<span class="en">Line number</span> |
| 6 | `AMOUNT`<span class="ty">float?</span> | Kullanım miktarı<span class="en">Usage quantity</span> |
| 7 | `SCRAPPER`<span class="ty">float?</span> | Fire faktörü<span class="en">Scrap rate</span> |
| 8 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 9 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 10 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_DIIBBOMLINE_I1 | evet | `LOGICALREF` |
| I021_06_DIIBBOMLINE_I2 | evet | `DIIBFICHEREF`, `EXPLINEREF`, `IMPLINEREF` |
| I021_06_DIIBBOMLINE_I3 | evet | `DIIBFICHEREF`, `EXPLINEREF`, `LINENO_` |
