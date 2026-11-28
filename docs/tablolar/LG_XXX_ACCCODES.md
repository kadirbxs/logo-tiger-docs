---
hide:
  - navigation
---

# ACCCODES

<p class="lede">Muhasebe bağlantı kodları<span class="en">Accounting integration (GL connection) codes</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_ACCCODES</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>32</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `MODNR`<span class="ty">smallint?</span> | Modül numarası<span class="en">Module number</span> |
| 3 | `GRPFILTER`<span class="ty">image?</span> | Grup filtresi<span class="en">Group filter</span> |
| 4 | `VATRATE`<span class="ty">float?</span> | KDV oranı<span class="en">VAT rate</span> |
| 5 | `ACCOUNTREF`<span class="ty">int?</span> | Muhasebe hesabı referansı<span class="en">GL account reference</span> |
| 6 | `CENTERREF`<span class="ty">int?</span> | Masraf merkezi referansı<span class="en">Cost center reference</span> |
| 7 | `LINEEXP`<span class="ty">varchar(101)?</span> | Satır açıklaması<span class="en">Line description</span> |
| 8 | `CALCFORMULA`<span class="ty">varchar(251)?</span> | Hesaplanan formül<span class="en">Calculation formula</span> |
| 9 | `INDEXCODE`<span class="ty">varchar(25)?</span> | İndeks kodu<span class="en">Index code</span> |
| 10 | `CAPIBLOCK_CREATEDBY`<span class="ty">smallint?</span> | Kaydı oluşturan kullanıcı<span class="en">User who created the record</span> |
| 11 | `CAPIBLOCK_CREADEDDATE`<span class="ty">datetime?</span> | Oluşturma tarihi<span class="en">Creation date</span> |
| 12 | `CAPIBLOCK_CREATEDHOUR`<span class="ty">smallint?</span> | Oluşturma saati<span class="en">Creation hour</span> |
| 13 | `CAPIBLOCK_CREATEDMIN`<span class="ty">smallint?</span> | Oluşturma dakikası<span class="en">Creation minute</span> |
| 14 | `CAPIBLOCK_CREATEDSEC`<span class="ty">smallint?</span> | Oluşturma saniyesi<span class="en">Creation second</span> |
| 15 | `CAPIBLOCK_MODIFIEDBY`<span class="ty">smallint?</span> | Kaydı son değiştiren kullanıcı<span class="en">User who last modified the record</span> |
| 16 | `CAPIBLOCK_MODIFIEDDATE`<span class="ty">datetime?</span> | Son değişiklik tarihi<span class="en">Last modification date</span> |
| 17 | `CAPIBLOCK_MODIFIEDHOUR`<span class="ty">smallint?</span> | Son değişiklik saati<span class="en">Last modification hour</span> |
| 18 | `CAPIBLOCK_MODIFIEDMIN`<span class="ty">smallint?</span> | Son değişiklik dakikası<span class="en">Last modification minute</span> |
| 19 | `CAPIBLOCK_MODIFIEDSEC`<span class="ty">smallint?</span> | Son değişiklik saniyesi<span class="en">Last modification second</span> |
| 20 | `PREVALUE`<span class="ty">smallint?</span> | Öndeğer olarak kullanılacak<span class="en">Will be used as default</span> |
| 21 | `PRDIFF`<span class="ty">smallint?</span> | Fiyatlar<span class="en">Prices</span> |
| 22 | `PROJECTREF`<span class="ty">int?</span> | Proje referansı<span class="en">Project reference</span> |
| 23 | `BRANCHNR`<span class="ty">smallint?</span> | İşyeri numarası<span class="en">Division (branch) number</span> |
| 24 | `EFFECTIVECOST`<span class="ty">smallint?</span> |  |
| 25 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 26 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 27 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 28 | `SPECODE`<span class="ty">varchar(25)?</span> | Özel kod<span class="en">Special code</span> |
| 29 | `PRIORITY`<span class="ty">smallint?</span> | Öncelik<span class="en">Priority</span> |
| 30 | `MONTH_`<span class="ty">smallint?</span> | Ay<span class="en">Month</span> |
| 31 | `YEAR_`<span class="ty">smallint?</span> | Yıl<span class="en">Year</span> |
| 32 | `EXPTYPE`<span class="ty">smallint?</span> |  |

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `ACCOUNTREF` | [EMUHACC](LG_XXX_EMUHACC.md) | `LOGICALREF` |  |
| `CENTERREF` | [EMCENTER](LG_XXX_EMCENTER.md) | `LOGICALREF` |  |
| `PROJECTREF` | [PROJECT](LG_XXX_PROJECT.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_ACCCODES_I1 | evet | `LOGICALREF` |
| I021_ACCCODES_I2 |  | `MODNR` |
| I021_ACCCODES_I3 |  | `MODNR`, `INDEXCODE` |
| I021_ACCCODES_I4 |  | `MODNR`, `PREVALUE` |
| I021_ACCCODES_I5 |  | `MODNR`, `BRANCHNR` |
