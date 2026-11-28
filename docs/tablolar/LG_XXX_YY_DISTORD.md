---
hide:
  - navigation
---

# DISTORD

<p class="lede">Dağıtım emirleri<span class="en">Distribution orders</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_DISTORD</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>36</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `FICHENO`<span class="ty">varchar(17)?</span> | Dağıtım emri numarası<span class="en">Distribution order number</span> |
| 3 | `DATE_`<span class="ty">datetime?</span> | Dağıtım emri tarihi<span class="en">Distribution order date</span> |
| 4 | `SPECODE`<span class="ty">varchar(11)?</span> | Özel kod<span class="en">Special code</span> |
| 5 | `CYPHCODE`<span class="ty">varchar(11)?</span> | Yetki kodu<span class="en">Authorization code</span> |
| 6 | `VEHICLEREF`<span class="ty">int?</span> | Araç referansı<span class="en">Vehicle reference</span> |
| 7 | `ROUTREF`<span class="ty">int?</span> | Dağıtım rotası referansı<span class="en">Distribution route reference</span> |
| 8 | `STATUS`<span class="ty">smallint?</span> | Durum<span class="en">Status</span> |
| 9 | `MAXCLIENTLIMIT`<span class="ty">smallint?</span> | Azami cari hesap sayısı<span class="en">Maximum number of customers</span> |
| 10 | `LOADRATE`<span class="ty">float?</span> | Yükleme oranı<span class="en">Load rate</span> |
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
| 23 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 24 | `WFSTATUS`<span class="ty">int?</span> | İş akışı durumu<span class="en">Workflow status</span> |
| 25 | `SALESMANREF`<span class="ty">int?</span> | Satış elemanı referansı<span class="en">Salesperson reference</span> |
| 26 | `GODATE`<span class="ty">datetime?</span> | Çıkış tarihi<span class="en">Departure date</span> |
| 27 | `RETURNDATE`<span class="ty">datetime?</span> | Dönüş tarihi<span class="en">Return date</span> |
| 28 | `ORDFCWITHPAY`<span class="ty">smallint?</span> |  |
| 29 | `AFFECTCOLLATRL`<span class="ty">smallint?</span> | Teminat riskini etkiler<span class="en">Affects collateral risk</span> |
| 30 | `AFFECTRISK`<span class="ty">smallint?</span> | Riski etkiler<span class="en">Affects risk</span> |
| 31 | `BRANCH`<span class="ty">smallint?</span> | İşyeri numarası<span class="en">Division (branch) number</span> |
| 32 | `DEPARTMENT`<span class="ty">smallint?</span> | Bölüm numarası<span class="en">Department number</span> |
| 33 | `FACTORY`<span class="ty">smallint?</span> | Fabrika numarası<span class="en">Factory number</span> |
| 34 | `PRINTCNT`<span class="ty">smallint?</span> | Yazdırılma sayısı<span class="en">Print count</span> |
| 35 | `GUID`<span class="ty">varchar(37)?</span> | Kaydın genel benzersiz kimliği<span class="en">Globally unique record identifier</span> |
| 36 | `PRINTDATE`<span class="ty">datetime?</span> | Yazdırılma tarihi<span class="en">Print date</span> |

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `VEHICLEREF` | [DISTVEHICLE](LG_XXX_DISTVEHICLE.md) | `LOGICALREF` |  |
| `ROUTREF` | [DISTROUTING](LG_XXX_DISTROUTING.md) | `LOGICALREF` |  |
| `SALESMANREF` | L_SLSMAN | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_DISTORD_I1 | evet | `LOGICALREF` |
| I021_06_DISTORD_I2 | evet | `FICHENO` |
| I021_06_DISTORD_I3 |  | `DATE_` |
