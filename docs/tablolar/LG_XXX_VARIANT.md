---
hide:
  - navigation
---

# VARIANT

<p class="lede">Malzeme varyantları<span class="en">Item variants</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_VARIANT</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>41</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `ITEMREF`<span class="ty">int?</span> | Malzeme referansı<span class="en">Item reference</span> |
| 3 | `CARDTYPE`<span class="ty">smallint?</span> |  |
| 4 | `CODE`<span class="ty">varchar(25)?</span> | Kod<span class="en">Code</span> |
| 5 | `NAME`<span class="ty">varchar(51)?</span> | Adı<span class="en">Name</span> |
| 6 | `ACTIVE`<span class="ty">smallint?</span> | Kullanım durumu<span class="en">Usage status</span> |
| 7 | `SPECODE`<span class="ty">varchar(11)?</span> | Özel kod<span class="en">Special code</span> |
| 8 | `CYPHCODE`<span class="ty">varchar(11)?</span> | Yetki kodu<span class="en">Authorization code</span> |
| 9 | `UNITSETREF`<span class="ty">int?</span> | Birim seti referansı<span class="en">Unit set reference</span> |
| 10 | `QCCSETREF`<span class="ty">int?</span> | Kalite kontrol kriter seti referansı<span class="en">Quality control criteria set reference</span> |
| 11 | `TEXTINC`<span class="ty">smallint?</span> | Ek açıklama (metin) var<span class="en">Has attached text</span> |
| 12 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 13 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 14 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 15 | `CAPIBLOCK_CREATEDBY`<span class="ty">smallint?</span> | Kaydı oluşturan kullanıcı<span class="en">User who created the record</span> |
| 16 | `CAPIBLOCK_CREADEDDATE`<span class="ty">datetime?</span> | Oluşturma tarihi<span class="en">Creation date</span> |
| 17 | `CAPIBLOCK_CREATEDHOUR`<span class="ty">smallint?</span> | Oluşturma saati<span class="en">Creation hour</span> |
| 18 | `CAPIBLOCK_CREATEDMIN`<span class="ty">smallint?</span> | Oluşturma dakikası<span class="en">Creation minute</span> |
| 19 | `CAPIBLOCK_CREATEDSEC`<span class="ty">smallint?</span> | Oluşturma saniyesi<span class="en">Creation second</span> |
| 20 | `CAPIBLOCK_MODIFIEDBY`<span class="ty">smallint?</span> | Kaydı son değiştiren kullanıcı<span class="en">User who last modified the record</span> |
| 21 | `CAPIBLOCK_MODIFIEDDATE`<span class="ty">datetime?</span> | Son değişiklik tarihi<span class="en">Last modification date</span> |
| 22 | `CAPIBLOCK_MODIFIEDHOUR`<span class="ty">smallint?</span> | Son değişiklik saati<span class="en">Last modification hour</span> |
| 23 | `CAPIBLOCK_MODIFIEDMIN`<span class="ty">smallint?</span> | Son değişiklik dakikası<span class="en">Last modification minute</span> |
| 24 | `CAPIBLOCK_MODIFIEDSEC`<span class="ty">smallint?</span> | Son değişiklik saniyesi<span class="en">Last modification second</span> |
| 25 | `USEDINPERIODS`<span class="ty">smallint?</span> |  |
| 26 | `ORGLOGOID`<span class="ty">varchar(25)?</span> |  |
| 27 | `CREATEDIN`<span class="ty">smallint?</span> |  |
| 28 | `GUID`<span class="ty">varchar(37)?</span> | Kaydın genel benzersiz kimliği<span class="en">Globally unique record identifier</span> |
| 29 | `NAME2`<span class="ty">varchar(201)?</span> |  |
| 30 | `SPECODE2`<span class="ty">varchar(11)?</span> | Özel kod 2<span class="en">Special code 2</span> |
| 31 | `SPECODE3`<span class="ty">varchar(11)?</span> | Özel kod 3<span class="en">Special code 3</span> |
| 32 | `SPECODE4`<span class="ty">varchar(11)?</span> | Özel kod 4<span class="en">Special code 4</span> |
| 33 | `SPECODE5`<span class="ty">varchar(11)?</span> | Özel kod 5<span class="en">Special code 5</span> |
| 34 | `STGRPCODE`<span class="ty">varchar(25)?</span> | Malzeme grup kodu<span class="en">Item group code</span> |
| 35 | `PRODUCERCODE`<span class="ty">varchar(101)?</span> | Üretici kodu<span class="en">Producer code</span> |
| 36 | `IMAGEINC`<span class="ty">smallint?</span> | Resim var<span class="en">Has image</span> |
| 37 | `GTIPCODE`<span class="ty">varchar(25)?</span> | GTİP kodu<span class="en">Customs tariff (GTIP) code</span> |
| 38 | `PORDAMNTTOLERANCE`<span class="ty">float?</span> |  |
| 39 | `SORDAMNTTOLERANCE`<span class="ty">float?</span> | Satış siparişi miktar toleransı<span class="en">Sales order quantity tolerance</span> |
| 40 | `IMAGE2INC`<span class="ty">smallint?</span> | İkinci resim var<span class="en">Has second image</span> |
| 41 | `PAYERID`<span class="ty">varchar(37)?</span> |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_VARIANT_I1 | evet | `LOGICALREF` |
| I021_VARIANT_I2 | evet | `ITEMREF`, `CODE` |
| I021_VARIANT_I3 |  | `ITEMREF`, `NAME` |
| I021_VARIANT_I4 | evet | `ITEMREF`, `ACTIVE`, `CODE` |
| I021_VARIANT_I5 |  | `ITEMREF`, `ACTIVE`, `NAME` |
| I021_VARIANT_I6 |  | `ACTIVE`, `ITEMREF`, `CODE`, `NAME` |
| I021_VARIANT_I7 |  | `ITEMREF` |
