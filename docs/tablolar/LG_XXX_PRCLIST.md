---
hide:
  - navigation
---

# PRCLIST

<p class="lede">Alış/satış fiyatları<span class="en">Purchase/sales prices</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_PRCLIST</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>69</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `CARDREF`<span class="ty">int?</span> | Malzeme ya da hizmet kartı referansı<span class="en">Material or service card reference</span> |
| 3 | `CLIENTCODE`<span class="ty">varchar(17)?</span> | Cari hesap kodu<span class="en">Customer/vendor account code</span> |
| 4 | `CLSPECODE`<span class="ty">varchar(11)?</span> | Cari hesap özel kodu<span class="en">Account special code</span> |
| 5 | `PAYPLANREF`<span class="ty">int?</span> | Ödeme planı referansı<span class="en">Payment plan reference</span> |
| 6 | `PRICE`<span class="ty">float?</span> | Birim fiyat<span class="en">Unit price</span> |
| 7 | `UOMREF`<span class="ty">int?</span> | Birim referansı<span class="en">Unit reference</span> |
| 8 | `INCVAT`<span class="ty">smallint?</span> | KDV dahil / hariç<span class="en">VAT included / excluded</span> |
| 9 | `CURRENCY`<span class="ty">smallint?</span> | Döviz türü<span class="en">Currency type</span> |
| 10 | `PRIORITY`<span class="ty">smallint?</span> | Öncelik<span class="en">Priority</span> |
| 11 | `PTYPE`<span class="ty">smallint?</span> | Fiyat türü<span class="en">Price type</span> |
| 12 | `MTRLTYPE`<span class="ty">smallint?</span> | Kart türü (malzeme ya da hizmet)<span class="en">Card type (material or service)</span> |
| 13 | `LEADTIME`<span class="ty">int?</span> | Temin süresi<span class="en">Lead time</span> |
| 14 | `BEGDATE`<span class="ty">datetime?</span> | Başlangıç tarihi<span class="en">Start date</span> |
| 15 | `ENDDATE`<span class="ty">datetime?</span> | Bitiş tarihi<span class="en">End date</span> |
| 16 | `CONDITION`<span class="ty">varchar(81)?</span> | Koşul<span class="en">Condition</span> |
| 17 | `SHIPTYP`<span class="ty">varchar(11)?</span> | Teslimat şekli<span class="en">Delivery type</span> |
| 18 | `SPECIALIZED`<span class="ty">smallint?</span> | Kullanımda değil<span class="en">Not in use</span> |
| 19 | `CAPIBLOCK_CREATEDBY`<span class="ty">smallint?</span> | Kaydı oluşturan kullanıcı<span class="en">User who created the record</span> |
| 20 | `CAPIBLOCK_CREADEDDATE`<span class="ty">datetime?</span> | Oluşturma tarihi<span class="en">Creation date</span> |
| 21 | `CAPIBLOCK_CREATEDHOUR`<span class="ty">smallint?</span> | Oluşturma saati<span class="en">Creation hour</span> |
| 22 | `CAPIBLOCK_CREATEDMIN`<span class="ty">smallint?</span> | Oluşturma dakikası<span class="en">Creation minute</span> |
| 23 | `CAPIBLOCK_CREATEDSEC`<span class="ty">smallint?</span> | Oluşturma saniyesi<span class="en">Creation second</span> |
| 24 | `CAPIBLOCK_MODIFIEDBY`<span class="ty">smallint?</span> | Kaydı son değiştiren kullanıcı<span class="en">User who last modified the record</span> |
| 25 | `CAPIBLOCK_MODIFIEDDATE`<span class="ty">datetime?</span> | Son değişiklik tarihi<span class="en">Last modification date</span> |
| 26 | `CAPIBLOCK_MODIFIEDHOUR`<span class="ty">smallint?</span> | Son değişiklik saati<span class="en">Last modification hour</span> |
| 27 | `CAPIBLOCK_MODIFIEDMIN`<span class="ty">smallint?</span> | Son değişiklik dakikası<span class="en">Last modification minute</span> |
| 28 | `CAPIBLOCK_MODIFIEDSEC`<span class="ty">smallint?</span> | Son değişiklik saniyesi<span class="en">Last modification second</span> |
| 29 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 30 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 31 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 32 | `WFSTATUS`<span class="ty">int?</span> | İş akışı durumu<span class="en">Workflow status</span> |
| 33 | `UNITCONVERT`<span class="ty">smallint?</span> | Birim çevrimi yapılacak<span class="en">Apply unit conversion</span> |
| 34 | `EXTACCESSFLAGS`<span class="ty">int?</span> | Dış ortam erişim seçenekleri (e-iş, satış noktası)<span class="en">External access options (e-business, point of sale)</span> |
| 35 | `CYPHCODE`<span class="ty">varchar(11)?</span> | Yetki kodu<span class="en">Authorization code</span> |
| 36 | `ORGLOGOID`<span class="ty">varchar(25)?</span> |  |
| 37 | `TRADINGGRP`<span class="ty">varchar(17)?</span> | Ticari işlem grubu<span class="en">Trading group</span> |
| 38 | `BEGTIME`<span class="ty">int?</span> | Başlangıç saati<span class="en">Start time</span> |
| 39 | `ENDTIME`<span class="ty">int?</span> | Bitiş saati<span class="en">End time</span> |
| 40 | `DEFINITION_`<span class="ty">varchar(51)?</span> | Fiyat kartı açıklaması<span class="en">Price card description</span> |
| 41 | `CODE`<span class="ty">varchar(25)?</span> | Fiyat kartı kodu<span class="en">Price card code</span> |
| 42 | `GRPCODE`<span class="ty">varchar(17)?</span> | Grup kodu<span class="en">Group code</span> |
| 43 | `ORDERNR`<span class="ty">smallint?</span> | Sıra numarası<span class="en">Sort order</span> |
| 44 | `GENIUSPAYTYPE`<span class="ty">varchar(3)?</span> | POS ödeme türü<span class="en">POS payment type</span> |
| 45 | `GENIUSSHPNR`<span class="ty">int?</span> |  |
| 46 | `PRCALTERTYP1`<span class="ty">smallint?</span> |  |
| 47 | `PRCALTERLMT1`<span class="ty">float?</span> |  |
| 48 | `PRCALTERTYP2`<span class="ty">smallint?</span> |  |
| 49 | `PRCALTERLMT2`<span class="ty">float?</span> |  |
| 50 | `PRCALTERTYP3`<span class="ty">smallint?</span> |  |
| 51 | `PRCALTERLMT3`<span class="ty">float?</span> |  |
| 52 | `ACTIVE`<span class="ty">smallint?</span> | Kullanım durumu<span class="en">Usage status</span> |
| 53 | `PURCHCONTREF`<span class="ty">int?</span> |  |
| 54 | `BRANCH`<span class="ty">smallint?</span> | İşyeri numarası<span class="en">Division (branch) number</span> |
| 55 | `COSTVAL`<span class="ty">float?</span> |  |
| 56 | `CLTRADINGGRP`<span class="ty">varchar(17)?</span> | Cari hesap ticari işlem grubu<span class="en">Account trading group</span> |
| 57 | `CLCYPHCODE`<span class="ty">varchar(11)?</span> | Cari hesap yetki kodu<span class="en">Account authorization code</span> |
| 58 | `CLSPECODE2`<span class="ty">varchar(11)?</span> | Cari hesap özel kodu 2<span class="en">Account special code 2</span> |
| 59 | `CLSPECODE3`<span class="ty">varchar(11)?</span> | Cari hesap özel kodu 3<span class="en">Account special code 3</span> |
| 60 | `CLSPECODE4`<span class="ty">varchar(11)?</span> | Cari hesap özel kodu 4<span class="en">Account special code 4</span> |
| 61 | `CLSPECODE5`<span class="ty">varchar(11)?</span> | Cari hesap özel kodu 5<span class="en">Account special code 5</span> |
| 62 | `GLOBALID`<span class="ty">varchar(51)?</span> | Global kimlik<span class="en">Global ID</span> |
| 63 | `VARIANTCODE`<span class="ty">varchar(51)?</span> | Varyant kodu<span class="en">Variant code</span> |
| 64 | `WFLOWCRDREF`<span class="ty">int?</span> |  |
| 65 | `GUID`<span class="ty">varchar(37)?</span> | Kaydın genel benzersiz kimliği<span class="en">Globally unique record identifier</span> |
| 66 | `PROJECTREF`<span class="ty">int?</span> | Proje referansı<span class="en">Project reference</span> |
| 67 | `MARKREF`<span class="ty">int?</span> | Marka referansı<span class="en">Brand reference</span> |
| 68 | `TRSPECODE`<span class="ty">varchar(17)?</span> |  |
| 69 | `NOTIFYCRDREF`<span class="ty">int?</span> |  |

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `CARDREF` | [ITEMS](LG_XXX_ITEMS.md) | `LOGICALREF` | MTRLTYPE = 2, 3 |
| `PAYPLANREF` | [PAYPLANS](LG_XXX_PAYPLANS.md) | `LOGICALREF` |  |
| `UOMREF` | [UNITSETL](LG_XXX_UNITSETL.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_PRCLIST_I1 | evet | `LOGICALREF` |
| I021_PRCLIST_I10 |  | `PTYPE`, `ACTIVE`, `DEFINITION_` |
| I021_PRCLIST_I11 |  | `PTYPE`, `DEFINITION_` |
| I021_PRCLIST_I12 |  | `CARDREF`, `BEGDATE`, `ENDDATE` |
| I021_PRCLIST_I13 |  | `BEGDATE`, `ENDDATE` |
| I021_PRCLIST_I14 |  | `GLOBALID` |
| I021_PRCLIST_I2 |  | `PTYPE`, `CARDREF`, `MTRLTYPE`, `CLIENTCODE` |
| I021_PRCLIST_I3 |  | `PTYPE`, `MTRLTYPE`, `ACTIVE`, `CARDREF` |
| I021_PRCLIST_I4 |  | `PTYPE`, `ACTIVE`, `CARDREF`, `BEGDATE`, `ENDDATE` |
| I021_PRCLIST_I5 |  | `UOMREF` |
| I021_PRCLIST_I6 |  | `PTYPE`, `MTRLTYPE`, `CARDREF`, `SPECIALIZED` |
| I021_PRCLIST_I7 | evet | `PTYPE`, `ACTIVE`, `CODE` |
| I021_PRCLIST_I8 |  | `PTYPE`, `CODE` |
| I021_PRCLIST_I9 |  | `CARDREF`, `ACTIVE` |
| IX_CODE |  | `CODE` |
| IX_LG_021_PRCLIST_CARDREF_PRIORITY |  | `CARDREF`, `PRIORITY` · INCLUDE `PRICE`, `CURRENCY` |
| IX_PRIORITY |  | `PRIORITY` · INCLUDE `CARDREF` |
