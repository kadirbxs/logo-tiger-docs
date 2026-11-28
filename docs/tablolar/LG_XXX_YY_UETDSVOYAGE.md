---
hide:
  - navigation
---

# UETDSVOYAGE

<p class="lede">U-ETDS sefer bilgileri<span class="en">U-ETDS voyage information</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_UETDSVOYAGE</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>23</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `PLATENR1`<span class="ty">varchar(16)?</span> | Plaka 1<span class="en">Plate number 1</span> |
| 3 | `DRIVERTCNO1`<span class="ty">varchar(12)?</span> | Sürücü T.C. kimlik numarası 1<span class="en">Driver turkish ID number 1</span> |
| 4 | `PLATENR2`<span class="ty">varchar(16)?</span> | Plaka 2<span class="en">Plate number 2</span> |
| 5 | `DRIVERTCNO2`<span class="ty">varchar(12)?</span> | Sürücü T.C. kimlik numarası 2<span class="en">Driver turkish ID number 2</span> |
| 6 | `VOYAGEBEGDATE`<span class="ty">datetime?</span> | Sefer başlangıç tarihi<span class="en">Voyage start date</span> |
| 7 | `VOYAGEBEGTIME`<span class="ty">int?</span> | Sefer başlangıç saati<span class="en">Voyage start time</span> |
| 8 | `VOYAGEENDDATE`<span class="ty">datetime?</span> | Sefer bitiş tarihi<span class="en">Voyage end date</span> |
| 9 | `VOYAGEENDTIME`<span class="ty">int?</span> | Sefer bitiş saati<span class="en">Voyage end time</span> |
| 10 | `FIRMVOYAGENO`<span class="ty">varchar(31)?</span> | Firma sefer numarası<span class="en">Company voyage number</span> |
| 11 | `VOYAGEID`<span class="ty">varchar(31)?</span> | U-ETDS sefer numarası<span class="en">U-ETDS voyage ID</span> |
| 12 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 13 | `GENEXP`<span class="ty">varchar(256)?</span> | Genel açıklama<span class="en">General explanation</span> |
| 14 | `CAPIBLOCK_CREATEDBY`<span class="ty">smallint?</span> | Kaydı oluşturan kullanıcı<span class="en">User who created the record</span> |
| 15 | `CAPIBLOCK_CREADEDDATE`<span class="ty">datetime?</span> | Oluşturma tarihi<span class="en">Creation date</span> |
| 16 | `CAPIBLOCK_CREATEDHOUR`<span class="ty">smallint?</span> | Oluşturma saati<span class="en">Creation hour</span> |
| 17 | `CAPIBLOCK_CREATEDMIN`<span class="ty">smallint?</span> | Oluşturma dakikası<span class="en">Creation minute</span> |
| 18 | `CAPIBLOCK_CREATEDSEC`<span class="ty">smallint?</span> | Oluşturma saniyesi<span class="en">Creation second</span> |
| 19 | `CAPIBLOCK_MODIFIEDBY`<span class="ty">smallint?</span> | Kaydı son değiştiren kullanıcı<span class="en">User who last modified the record</span> |
| 20 | `CAPIBLOCK_MODIFIEDDATE`<span class="ty">datetime?</span> | Son değişiklik tarihi<span class="en">Last modification date</span> |
| 21 | `CAPIBLOCK_MODIFIEDHOUR`<span class="ty">smallint?</span> | Son değişiklik saati<span class="en">Last modification hour</span> |
| 22 | `CAPIBLOCK_MODIFIEDMIN`<span class="ty">smallint?</span> | Son değişiklik dakikası<span class="en">Last modification minute</span> |
| 23 | `CAPIBLOCK_MODIFIEDSEC`<span class="ty">smallint?</span> | Son değişiklik saniyesi<span class="en">Last modification second</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_UETDSVOYAGE_I1 | evet | `LOGICALREF` |
