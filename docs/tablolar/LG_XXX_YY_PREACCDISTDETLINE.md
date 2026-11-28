---
hide:
  - navigation
---

# PREACCDISTDETLINE

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_PREACCDISTDETLINE</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>22</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `FICHEREF`<span class="ty">int?</span> | Fiş referansı<span class="en">Voucher reference</span> |
| 3 | `LINENR`<span class="ty">smallint?</span> | Satır numarası<span class="en">Line number</span> |
| 4 | `PREVLINEREF`<span class="ty">int?</span> |  |
| 5 | `CENTERREF`<span class="ty">int?</span> | Masraf merkezi referansı<span class="en">Cost center reference</span> |
| 6 | `PROJECTREF`<span class="ty">int?</span> | Proje referansı<span class="en">Project reference</span> |
| 7 | `DISTRATE`<span class="ty">float?</span> | Dağıtım oranı<span class="en">Distribution rate</span> |
| 8 | `LINEEXCTYP`<span class="ty">smallint?</span> |  |
| 9 | `DATE_`<span class="ty">datetime?</span> | Tarih<span class="en">Date</span> |
| 10 | `TSIGN`<span class="ty">smallint?</span> | Borç/alacak işareti<span class="en">Debit/credit sign</span> |
| 11 | `CANCELED`<span class="ty">smallint?</span> | İptal edildi<span class="en">Cancelled</span> |
| 12 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 13 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 14 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 15 | `WFSTATUS`<span class="ty">int?</span> | İş akışı durumu<span class="en">Workflow status</span> |
| 16 | `STATUS`<span class="ty">smallint?</span> | Durum<span class="en">Status</span> |
| 17 | `MONTH_`<span class="ty">smallint?</span> | Ay<span class="en">Month</span> |
| 18 | `YEAR_`<span class="ty">smallint?</span> | Yıl<span class="en">Year</span> |
| 19 | `PREVLINETYPE`<span class="ty">smallint?</span> |  |
| 20 | `MODULNR`<span class="ty">smallint?</span> | Modül numarası<span class="en">Module number</span> |
| 21 | `DISTTEMPREF`<span class="ty">int?</span> | Dağıtım şablonu referansı<span class="en">Distribution template reference</span> |
| 22 | `MADDTAXLNREF`<span class="ty">int?</span> |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_PREACCDISTDETLINE_I1 | evet | `LOGICALREF` |
| I021_06_PREACCDISTDETLINE_I2 |  | `FICHEREF`, `PREVLINEREF`, `PREVLINETYPE` |
