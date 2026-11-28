---
hide:
  - navigation
---

# ENGCLINE

<p class="lede">Mühendislik değişiklik hareketleri<span class="en">Engineering change transactions</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_ENGCLINE</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>34</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `FICHENO`<span class="ty">varchar(17)?</span> | Fiş numarası<span class="en">Voucher number</span> |
| 3 | `DATE_`<span class="ty">datetime?</span> | Tarih<span class="en">Date</span> |
| 4 | `SPECODE`<span class="ty">varchar(11)?</span> | Özel kod<span class="en">Special code</span> |
| 5 | `CYPHCODE`<span class="ty">varchar(11)?</span> | Yetki kodu<span class="en">Authorization code</span> |
| 6 | `APPSTATUS`<span class="ty">smallint?</span> | Durumu<span class="en">Status</span> |
| 7 | `REASON`<span class="ty">varchar(51)?</span> | Sebep<span class="en">Reason</span> |
| 8 | `BOMMASTERREF`<span class="ty">int?</span> | Ürün reçetesi referansı<span class="en">Bill of material reference</span> |
| 9 | `OLDREVREF`<span class="ty">int?</span> | Eski reçete revizyonu referansı<span class="en">Old bill of material revision reference</span> |
| 10 | `NEWREVREF`<span class="ty">int?</span> | Yeni ürün reçetesi revizyonu referansı<span class="en">New bill of materials revision reference</span> |
| 11 | `METHOD`<span class="ty">smallint?</span> | Metod<span class="en">Method</span> |
| 12 | `DATEFROM`<span class="ty">datetime?</span> | Geçerlilik tarihi<span class="en">Validation date</span> |
| 13 | `SERILOTFROM`<span class="ty">varchar(101)?</span> | Lot / seri numarası<span class="en">Lot / serial number</span> |
| 14 | `BOMLINEREF`<span class="ty">int?</span> | Ürün reçetesi satırı referansı<span class="en">Bill of material line reference</span> |
| 15 | `ITEMREF`<span class="ty">int?</span> | Malzeme kartı referansı<span class="en">Item card reference</span> |
| 16 | `VALIDDATE`<span class="ty">datetime?</span> | Geçerlilik tarihi<span class="en">Validation date</span> |
| 17 | `VALIDSTATUS`<span class="ty">smallint?</span> | Geçerlilik durumu<span class="en">Validation status</span> |
| 18 | `APPROVED`<span class="ty">smallint?</span> | Onay bilgisi<span class="en">Approval info</span> |
| 19 | `ACTIVE`<span class="ty">smallint?</span> | Kullanım durumu<span class="en">Usage status</span> |
| 20 | `CAPIBLOCK_CREATEDBY`<span class="ty">smallint?</span> | Kaydı oluşturan kullanıcı<span class="en">User who created the record</span> |
| 21 | `CAPIBLOCK_CREADEDDATE`<span class="ty">datetime?</span> | Oluşturma tarihi<span class="en">Creation date</span> |
| 22 | `CAPIBLOCK_CREATEDHOUR`<span class="ty">smallint?</span> | Oluşturma saati<span class="en">Creation hour</span> |
| 23 | `CAPIBLOCK_CREATEDMIN`<span class="ty">smallint?</span> | Oluşturma dakikası<span class="en">Creation minute</span> |
| 24 | `CAPIBLOCK_CREATEDSEC`<span class="ty">smallint?</span> | Oluşturma saniyesi<span class="en">Creation second</span> |
| 25 | `CAPIBLOCK_MODIFIEDBY`<span class="ty">smallint?</span> | Kaydı son değiştiren kullanıcı<span class="en">User who last modified the record</span> |
| 26 | `CAPIBLOCK_MODIFIEDDATE`<span class="ty">datetime?</span> | Son değişiklik tarihi<span class="en">Last modification date</span> |
| 27 | `CAPIBLOCK_MODIFIEDHOUR`<span class="ty">smallint?</span> | Son değişiklik saati<span class="en">Last modification hour</span> |
| 28 | `CAPIBLOCK_MODIFIEDMIN`<span class="ty">smallint?</span> | Son değişiklik dakikası<span class="en">Last modification minute</span> |
| 29 | `CAPIBLOCK_MODIFIEDSEC`<span class="ty">smallint?</span> | Son değişiklik saniyesi<span class="en">Last modification second</span> |
| 30 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 31 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 32 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 33 | `GUID`<span class="ty">varchar(37)?</span> | Kaydın genel benzersiz kimliği<span class="en">Globally unique record identifier</span> |
| 34 | `CLIENTREF`<span class="ty">int?</span> | Cari hesap referansı<span class="en">Account reference</span> |

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `BOMMASTERREF` | [BOMASTER](LG_XXX_BOMASTER.md) | `LOGICALREF` |  |
| `OLDREVREF` | [BOMREVSN](LG_XXX_BOMREVSN.md) | `LOGICALREF` |  |
| `NEWREVREF` | [BOMREVSN](LG_XXX_BOMREVSN.md) | `LOGICALREF` |  |
| `BOMLINEREF` | [BOMLINE](LG_XXX_BOMLINE.md) | `LOGICALREF` |  |
| `ITEMREF` | [ITEMS](LG_XXX_ITEMS.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_ENGCLINE_I1 | evet | `LOGICALREF` |
| I021_ENGCLINE_I2 | evet | `FICHENO` |
| I021_ENGCLINE_I3 | evet | `DATE_`, `FICHENO` |
| I021_ENGCLINE_I4 | evet | `VALIDDATE`, `FICHENO`, `DATE_` |
| I021_ENGCLINE_I5 |  | `OLDREVREF` |
