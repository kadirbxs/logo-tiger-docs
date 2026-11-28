---
hide:
  - navigation
---

# BOMASTER

<p class="lede">Ürün reçeteleri<span class="en">Bills of materials</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_BOMASTER</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>46</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `CODE`<span class="ty">varchar(25)?</span> | Ürün reçetesi kodu<span class="en">Bill of material code</span> |
| 3 | `NAME`<span class="ty">varchar(51)?</span> | Ürün reçetesi açıklaması<span class="en">Bill of material description</span> |
| 4 | `VALIDREVREF`<span class="ty">int?</span> | Geçerli revizyon referansı<span class="en">Valid revision reference</span> |
| 5 | `MAINPRODREF`<span class="ty">int?</span> | Ana ürün referansı<span class="en">Main product reference</span> |
| 6 | `APPROVED`<span class="ty">smallint?</span> | Onay bilgisi<span class="en">Approval info</span> |
| 7 | `ACTIVE`<span class="ty">smallint?</span> | Kullanım durumu<span class="en">Usage status</span> |
| 8 | `DEMONTAJ`<span class="ty">smallint?</span> | Demontaj<span class="en">Demounting</span> |
| 9 | `SPECODE`<span class="ty">varchar(11)?</span> | Özel kod<span class="en">Special code</span> |
| 10 | `CYPHCODE`<span class="ty">varchar(11)?</span> | Yetki kodu<span class="en">Authorization code</span> |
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
| 21 | `TEXTINC`<span class="ty">smallint?</span> | Ek açıklama (metin) var<span class="en">Has attached text</span> |
| 22 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 23 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 24 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 25 | `WFSTATUS`<span class="ty">int?</span> | İş akışı durumu<span class="en">Workflow status</span> |
| 26 | `ROUTINGREF`<span class="ty">int?</span> | Üretim rotası referansı<span class="en">Production route reference</span> |
| 27 | `PRODUCTLINEREF`<span class="ty">int?</span> | Üretim satırı referansı<span class="en">Product line reference</span> |
| 28 | `PRINTCNT`<span class="ty">smallint?</span> | Yazdırılma sayısı<span class="en">Print count</span> |
| 29 | `GUID`<span class="ty">varchar(37)?</span> | Kaydın genel benzersiz kimliği<span class="en">Globally unique record identifier</span> |
| 30 | `VARIABLEDEFS1`<span class="ty">varchar(251)?</span> | Değişken tanımı 1<span class="en">Variable definition 1</span> |
| 31 | `VARIABLEDEFS2`<span class="ty">varchar(251)?</span> | Değişken tanımı 2<span class="en">Variable definition 2</span> |
| 32 | `VARIABLEDEFS3`<span class="ty">varchar(251)?</span> | Değişken tanımı 3<span class="en">Variable definition 3</span> |
| 33 | `VARIABLEDEFS4`<span class="ty">varchar(251)?</span> | Değişken tanımı 4<span class="en">Variable definition 4</span> |
| 34 | `VARIABLEDEFS5`<span class="ty">varchar(251)?</span> | Değişken tanımı 5<span class="en">Variable definition 5</span> |
| 35 | `VARIABLEDEFS6`<span class="ty">varchar(251)?</span> | Değişken tanımı 6<span class="en">Variable definition 6</span> |
| 36 | `VARIABLEDEFS7`<span class="ty">varchar(251)?</span> | Değişken tanımı 7<span class="en">Variable definition 7</span> |
| 37 | `VARIABLEDEFS8`<span class="ty">varchar(251)?</span> | Değişken tanımı 8<span class="en">Variable definition 8</span> |
| 38 | `VARIABLEDEFS9`<span class="ty">varchar(251)?</span> | Değişken tanımı 9<span class="en">Variable definition 9</span> |
| 39 | `VARIABLEDEFS10`<span class="ty">varchar(251)?</span> | Değişken tanımı 10<span class="en">Variable definition 10</span> |
| 40 | `BOMTYPE`<span class="ty">smallint?</span> | Ürün reçetesi türü<span class="en">Bill of materials type</span> |
| 41 | `CLIENTREF`<span class="ty">int?</span> | Cari hesap referansı<span class="en">Account reference</span> |
| 42 | `PRINTDATE`<span class="ty">datetime?</span> | Yazdırılma tarihi<span class="en">Print date</span> |
| 43 | `SPECODE2`<span class="ty">varchar(11)?</span> | Özel kod 2<span class="en">Special code 2</span> |
| 44 | `NAME2`<span class="ty">varchar(201)?</span> |  |
| 45 | `IMAGE2INC`<span class="ty">smallint?</span> | İkinci resim var<span class="en">Has second image</span> |
| 46 | `IMAGEINC`<span class="ty">smallint?</span> | Resim var<span class="en">Has image</span> |

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `VALIDREVREF` | [BOMREVSN](LG_XXX_BOMREVSN.md) | `LOGICALREF` |  |
| `MAINPRODREF` | [ITEMS](LG_XXX_ITEMS.md) | `LOGICALREF` |  |
| `ROUTINGREF` | [ROUTING](LG_XXX_ROUTING.md) | `LOGICALREF` |  |
| `PRODUCTLINEREF` | [PRODUCTLINE](LG_XXX_PRODUCTLINE.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_BOMASTER_I1 | evet | `LOGICALREF` |
| I021_BOMASTER_I2 | evet | `BOMTYPE`, `CODE` |
| I021_BOMASTER_I3 |  | `BOMTYPE`, `NAME` |
| I021_BOMASTER_I4 |  | `MAINPRODREF` |
| I021_BOMASTER_I5 | evet | `ACTIVE`, `BOMTYPE`, `CODE` |
| I021_BOMASTER_I6 |  | `ACTIVE`, `BOMTYPE`, `NAME` |
| I021_BOMASTER_I7 |  | `ACTIVE`, `VALIDREVREF`, `BOMTYPE` |
