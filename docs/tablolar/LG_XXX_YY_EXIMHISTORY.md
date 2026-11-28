---
hide:
  - navigation
---

# EXIMHISTORY

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_EXIMHISTORY</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>9</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `EXIMINFOREF`<span class="ty">int?</span> | İthalat/ihracat dosyası referansı<span class="en">Import/export file reference</span> |
| 3 | `SOURCETYPE`<span class="ty">smallint?</span> | Kaynak fiş türü<span class="en">Source slip type</span> |
| 4 | `SOURCEREF`<span class="ty">int?</span> | Kaynak türü referansı<span class="en">Sourcetype reference</span> |
| 5 | `PROCESSNR`<span class="ty">smallint?</span> | İşlem sırası<span class="en">Transaction order</span> |
| 6 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 7 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 8 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 9 | `WFSTATUS`<span class="ty">int?</span> | İş akışı durumu<span class="en">Workflow status</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_EXIMHISTORY_I1 | evet | `LOGICALREF` |
| I021_06_EXIMHISTORY_I2 | evet | `EXIMINFOREF`, `PROCESSNR` |
