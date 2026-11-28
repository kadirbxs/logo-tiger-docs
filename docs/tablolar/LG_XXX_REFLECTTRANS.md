---
hide:
  - navigation
---

# REFLECTTRANS

<p class="lede">Yansıtma hareketleri<span class="en">Reflection transactions</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_REFLECTTRANS</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>30</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `FICHEREF`<span class="ty">int?</span> | Yansıtma referansı<span class="en">Reflection reference</span> |
| 3 | `LINENR`<span class="ty">smallint?</span> | Satır numarası<span class="en">Line number</span> |
| 4 | `PERLINENR`<span class="ty">smallint?</span> | Üst satır numarası<span class="en">Parent line number</span> |
| 5 | `LINEREF`<span class="ty">int?</span> | Üst satır referansı<span class="en">Parent line reference</span> |
| 6 | `EXBEGACCREF`<span class="ty">int?</span> |  |
| 7 | `EXBEGACCCODE`<span class="ty">varchar(101)?</span> |  |
| 8 | `EXENDACCREF`<span class="ty">int?</span> |  |
| 9 | `EXENDACCCODE`<span class="ty">varchar(101)?</span> |  |
| 10 | `EXRATIO`<span class="ty">float?</span> | Çıkış hesabı oranı<span class="en">Outgoing account rate</span> |
| 11 | `YHACCREF`<span class="ty">int?</span> | Çıkış yansıtma hesabı referansı<span class="en">Outgoing reflection account reference</span> |
| 12 | `YHACCCODE`<span class="ty">varchar(101)?</span> | Çıkış yansıtma hesabı kodu<span class="en">Outgoing reflection account code</span> |
| 13 | `YHRATIO`<span class="ty">float?</span> | Çıkış yansıtma hesabı oranı<span class="en">Outgoing reflection account rate</span> |
| 14 | `INACCREF`<span class="ty">int?</span> | Yansıtma hesabı referansı<span class="en">Income reflection account reference</span> |
| 15 | `INACCCODE`<span class="ty">varchar(101)?</span> | Yansıtma hesabı kodu<span class="en">Income reflection account code</span> |
| 16 | `INRATIO`<span class="ty">float?</span> | Yansıtma hesabı oranı<span class="en">Income reflection account rate</span> |
| 17 | `CAPIBLOCK_CREATEDBY`<span class="ty">smallint?</span> | Kaydı oluşturan kullanıcı<span class="en">User who created the record</span> |
| 18 | `CAPIBLOCK_CREADEDDATE`<span class="ty">datetime?</span> | Oluşturma tarihi<span class="en">Creation date</span> |
| 19 | `CAPIBLOCK_CREATEDHOUR`<span class="ty">smallint?</span> | Oluşturma saati<span class="en">Creation hour</span> |
| 20 | `CAPIBLOCK_CREATEDMIN`<span class="ty">smallint?</span> | Oluşturma dakikası<span class="en">Creation minute</span> |
| 21 | `CAPIBLOCK_CREATEDSEC`<span class="ty">smallint?</span> | Oluşturma saniyesi<span class="en">Creation second</span> |
| 22 | `CAPIBLOCK_MODIFIEDBY`<span class="ty">smallint?</span> | Kaydı son değiştiren kullanıcı<span class="en">User who last modified the record</span> |
| 23 | `CAPIBLOCK_MODIFIEDDATE`<span class="ty">datetime?</span> | Son değişiklik tarihi<span class="en">Last modification date</span> |
| 24 | `CAPIBLOCK_MODIFIEDHOUR`<span class="ty">smallint?</span> | Son değişiklik saati<span class="en">Last modification hour</span> |
| 25 | `CAPIBLOCK_MODIFIEDMIN`<span class="ty">smallint?</span> | Son değişiklik dakikası<span class="en">Last modification minute</span> |
| 26 | `CAPIBLOCK_MODIFIEDSEC`<span class="ty">smallint?</span> | Son değişiklik saniyesi<span class="en">Last modification second</span> |
| 27 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 28 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 29 | `PROJECTREF`<span class="ty">int?</span> | Proje referansı<span class="en">Project reference</span> |
| 30 | `CENTERREF`<span class="ty">int?</span> | Masraf merkezi referansı<span class="en">Cost center reference</span> |

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `FICHEREF` | [REFLECT](LG_XXX_REFLECT.md) | `LOGICALREF` |  |
| `LINEREF` | [REFLECTTRANS](LG_XXX_REFLECTTRANS.md) | `LOGICALREF` |  |
| `EXBEGACCREF` | [EMUHACC](LG_XXX_EMUHACC.md) | `LOGICALREF` |  |
| `EXENDACCREF` | [EMUHACC](LG_XXX_EMUHACC.md) | `LOGICALREF` |  |
| `YHACCREF` | [EMUHACC](LG_XXX_EMUHACC.md) | `LOGICALREF` |  |
| `INACCREF` | [EMUHACC](LG_XXX_EMUHACC.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_REFLECTTRANS_I1 | evet | `LOGICALREF` |
| I021_REFLECTTRANS_I2 |  | `FICHEREF` |
| I021_REFLECTTRANS_I3 |  | `LINEREF` |
