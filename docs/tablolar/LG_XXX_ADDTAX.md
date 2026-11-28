---
hide:
  - navigation
---

# ADDTAX

<p class="lede">Ek vergiler<span class="en">Additional taxes</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_ADDTAX</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>25</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `TAXGROUPID`<span class="ty">varchar(31)?</span> | Ek vergi grubu ID<span class="en">Additional tax group ID</span> |
| 3 | `TAXCODE`<span class="ty">varchar(31)?</span> | Ek vergi kodu<span class="en">Additional tax code</span> |
| 4 | `TAXDEF`<span class="ty">varchar(61)?</span> | Ek vergi açıklaması<span class="en">Additional tax description</span> |
| 5 | `ADDTOCOST`<span class="ty">smallint?</span> | Maliyete eklenir<span class="en">Added to cost</span> |
| 6 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 7 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 8 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 9 | `CAPIBLOCK_CREATEDBY`<span class="ty">smallint?</span> | Kaydı oluşturan kullanıcı<span class="en">User who created the record</span> |
| 10 | `CAPIBLOCK_CREADEDDATE`<span class="ty">datetime?</span> | Oluşturma tarihi<span class="en">Creation date</span> |
| 11 | `CAPIBLOCK_CREATEDHOUR`<span class="ty">smallint?</span> | Oluşturma saati<span class="en">Creation hour</span> |
| 12 | `CAPIBLOCK_CREATEDMIN`<span class="ty">smallint?</span> | Oluşturma dakikası<span class="en">Creation minute</span> |
| 13 | `CAPIBLOCK_CREATEDSEC`<span class="ty">smallint?</span> | Oluşturma saniyesi<span class="en">Creation second</span> |
| 14 | `CAPIBLOCK_MODIFIEDBY`<span class="ty">smallint?</span> | Kaydı son değiştiren kullanıcı<span class="en">User who last modified the record</span> |
| 15 | `CAPIBLOCK_MODIFIEDDATE`<span class="ty">datetime?</span> | Son değişiklik tarihi<span class="en">Last modification date</span> |
| 16 | `CAPIBLOCK_MODIFIEDHOUR`<span class="ty">smallint?</span> | Son değişiklik saati<span class="en">Last modification hour</span> |
| 17 | `CAPIBLOCK_MODIFIEDMIN`<span class="ty">smallint?</span> | Son değişiklik dakikası<span class="en">Last modification minute</span> |
| 18 | `CAPIBLOCK_MODIFIEDSEC`<span class="ty">smallint?</span> | Son değişiklik saniyesi<span class="en">Last modification second</span> |
| 19 | `EFFECTKDV`<span class="ty">smallint?</span> | KDV matrahını etkiler<span class="en">Affects VAT base</span> |
| 20 | `INLINENET`<span class="ty">smallint?</span> |  |
| 21 | `GLOBALCODE`<span class="ty">varchar(11)?</span> | Global kod<span class="en">Global code</span> |
| 22 | `CANTEFFECTCOST`<span class="ty">smallint?</span> |  |
| 23 | `MULTIPLEADDTAX`<span class="ty">smallint?</span> | Çoklu ek vergi<span class="en">Multiple additional taxes</span> |
| 24 | `MULTIPLEORDERNO`<span class="ty">smallint?</span> |  |
| 25 | `EFFECTTAXVAL`<span class="ty">smallint?</span> |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_ADDTAX_I1 | evet | `LOGICALREF` |
| I021_ADDTAX_I2 | evet | `TAXCODE` |
| I021_ADDTAX_I3 |  | `TAXDEF` |
