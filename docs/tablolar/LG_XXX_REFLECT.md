---
hide:
  - navigation
---

# REFLECT

<p class="lede">Yansıtma kartları<span class="en">Reflection (allocation) cards</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_REFLECT</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>24</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `CODE`<span class="ty">varchar(9)?</span> | Yansıtma kodu<span class="en">Reflection code</span> |
| 3 | `DEFINITION`<span class="ty">varchar(51)?</span> | Yansıtma açıklaması<span class="en">Reflection description</span> |
| 4 | `EXPACCREF`<span class="ty">int?</span> | Periyot kar/zarar hesabı referansı<span class="en">Period profit / loss account reference</span> |
| 5 | `EXPACCCODE`<span class="ty">varchar(101)?</span> | Periyot kar/zarar hesabı kodu<span class="en">Period profit / loss account code</span> |
| 6 | `BEGDATE`<span class="ty">datetime?</span> | Başlangıç tarihi<span class="en">Begin date</span> |
| 7 | `ENDDATE`<span class="ty">datetime?</span> | Bitiş tarihi<span class="en">End date</span> |
| 8 | `SPECODE`<span class="ty">varchar(11)?</span> | Özel kod<span class="en">Special code</span> |
| 9 | `CYPHCODE`<span class="ty">varchar(11)?</span> | Yetki kodu<span class="en">Authorization code</span> |
| 10 | `MODULENO`<span class="ty">smallint?</span> | Modül numarası<span class="en">Module number</span> |
| 11 | `CAPIBLOCK_CREATEDBY`<span class="ty">smallint?</span> | Kaydı oluşturan kullanıcı<span class="en">User who created the record</span> |
| 12 | `CAPIBLOCK_CREADEDDATE`<span class="ty">datetime?</span> | Oluşturma tarihi<span class="en">Creation date</span> |
| 13 | `CAPIBLOCK_CREATEDHOUR`<span class="ty">smallint?</span> | Oluşturma saati<span class="en">Creation hour</span> |
| 14 | `CAPIBLOCK_CREATEDMIN`<span class="ty">smallint?</span> | Oluşturma dakikası<span class="en">Creation minute</span> |
| 15 | `CAPIBLOCK_CREATEDSEC`<span class="ty">smallint?</span> | Oluşturma saniyesi<span class="en">Creation second</span> |
| 16 | `CAPIBLOCK_MODIFIEDBY`<span class="ty">smallint?</span> | Kaydı son değiştiren kullanıcı<span class="en">User who last modified the record</span> |
| 17 | `CAPIBLOCK_MODIFIEDDATE`<span class="ty">datetime?</span> | Son değişiklik tarihi<span class="en">Last modification date</span> |
| 18 | `CAPIBLOCK_MODIFIEDHOUR`<span class="ty">smallint?</span> | Son değişiklik saati<span class="en">Last modification hour</span> |
| 19 | `CAPIBLOCK_MODIFIEDMIN`<span class="ty">smallint?</span> | Son değişiklik dakikası<span class="en">Last modification minute</span> |
| 20 | `CAPIBLOCK_MODIFIEDSEC`<span class="ty">smallint?</span> | Son değişiklik saniyesi<span class="en">Last modification second</span> |
| 21 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 22 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 23 | `BFIRSTFICHE`<span class="ty">smallint?</span> | Oluşturulan ilk fiş<span class="en">Is first voucher created</span> |
| 24 | `BSECONDFICHE`<span class="ty">smallint?</span> | Oluşturulan ikinci fiş<span class="en">Is second voucher created</span> |

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `EXPACCREF` | [EMUHACC](LG_XXX_EMUHACC.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_REFLECT_I1 | evet | `LOGICALREF` |
| I021_REFLECT_I2 | evet | `CODE` |
