---
hide:
  - navigation
---

# BOMREVSN

<p class="lede">Reçete revizyonları<span class="en">Bill of materials revisions</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_BOMREVSN</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>62</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `CODE`<span class="ty">varchar(25)?</span> | Ürün reçetesi revizyon kodu<span class="en">Bill of material revision code</span> |
| 3 | `NAME`<span class="ty">varchar(51)?</span> | Ürün reçetesi revizyon açıklaması<span class="en">Bill of material revision description</span> |
| 4 | `ACTIVE`<span class="ty">smallint?</span> | Kullanım durumu<span class="en">Usage status</span> |
| 5 | `BOMMASTERREF`<span class="ty">int?</span> | Ürün reçetesi referansı<span class="en">Bill of material reference</span> |
| 6 | `ROUTINGREF`<span class="ty">int?</span> | Üretim rotası referansı<span class="en">Production route reference</span> |
| 7 | `ENGCHGREF`<span class="ty">int?</span> | Mühendislik değişikliği hareketleri referansı<span class="en">Engineering change transaction reference</span> |
| 8 | `REVDATE`<span class="ty">datetime?</span> | Geçerlilik tarihi<span class="en">Validation date</span> |
| 9 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 10 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 11 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 12 | `WFSTATUS`<span class="ty">int?</span> | İş akışı durumu<span class="en">Workflow status</span> |
| 13 | `QTYDEPTTIME`<span class="ty">int?</span> | Kullanımda değil<span class="en">Not in use</span> |
| 14 | `QTYUNDEPTTIME`<span class="ty">int?</span> | Kullanımda değil<span class="en">Not in use</span> |
| 15 | `STDOVHDFORMULA`<span class="ty">varchar(121)?</span> | Standart genel gider maliyet formülü<span class="en">Standard overhead cost formula</span> |
| 16 | `STDOVHDRPFORMULA`<span class="ty">varchar(121)?</span> | Standart genel gider maliyet formülü (raporlama dövizi)<span class="en">Standard overhead cost formula (reporting currency)</span> |
| 17 | `QTYDEPDURATION`<span class="ty">float?</span> | Zamana bağımlı miktar (saat)<span class="en">Quantity related time (hour)</span> |
| 18 | `QTYINDEPDURATION`<span class="ty">float?</span> | Zaman bağımsız miktar (saat)<span class="en">Quantity non related time (hour)</span> |
| 19 | `OVERLAPTYPE`<span class="ty">smallint?</span> | Örtüşme tipi<span class="en">Overlapping type</span> |
| 20 | `OVERLAPAMNT`<span class="ty">float?</span> | Örtüşme miktarı<span class="en">Overlapping amount</span> |
| 21 | `OVERLAPPERC`<span class="ty">float?</span> | Örtüşme oranı<span class="en">Overlapping rate</span> |
| 22 | `STDOVHDFORMULA2`<span class="ty">varchar(121)?</span> | Standart genel gider maliyet formülü 2<span class="en">Standard overhead cost formula 2</span> |
| 23 | `STDOVHDRPFORMULA2`<span class="ty">varchar(121)?</span> | Standart genel gider maliyet formülü 2 (raporlama dövizi)<span class="en">Standard overhead cost formula 2 (reporting currency)</span> |
| 24 | `STDOVHDFORMULA3`<span class="ty">varchar(121)?</span> | Standart genel gider maliyet formülü 3<span class="en">Standard overhead cost formula 3</span> |
| 25 | `STDOVHDRPFORMULA3`<span class="ty">varchar(121)?</span> | Standart genel gider maliyet formülü 3 (raporlama dövizi)<span class="en">Standard overhead cost formula 3 (reporting currency)</span> |
| 26 | `STDOVHDFORMULA4`<span class="ty">varchar(121)?</span> | Standart genel gider maliyet formülü 4<span class="en">Standard overhead cost formula 4</span> |
| 27 | `STDOVHDRPFORMULA4`<span class="ty">varchar(121)?</span> | Standart genel gider maliyet formülü 4 (raporlama dövizi)<span class="en">Standard overhead cost formula 4 (reporting currency)</span> |
| 28 | `STDOVHDFORMULA5`<span class="ty">varchar(121)?</span> | Standart genel gider maliyet formülü 5<span class="en">Standard overhead cost formula 5</span> |
| 29 | `STDOVHDRPFORMULA5`<span class="ty">varchar(121)?</span> | Standart genel gider maliyet formülü 5 (raporlama dövizi)<span class="en">Standard overhead cost formula 5 (reporting currency)</span> |
| 30 | `BOMTYPE`<span class="ty">smallint?</span> | Ürün reçetesi türü<span class="en">Bill of materials type</span> |
| 31 | `CLIENTREF`<span class="ty">int?</span> | Cari hesap referansı<span class="en">Account reference</span> |
| 32 | `WITHOUTROUTING`<span class="ty">smallint?</span> |  |
| 33 | `USEDEPTTIMEFORPRD`<span class="ty">smallint?</span> |  |
| 34 | `PEGTYPE`<span class="ty">smallint?</span> |  |
| 35 | `PEGGUID`<span class="ty">varchar(37)?</span> |  |
| 36 | `LOWLEVELCODES1`<span class="ty">int?</span> |  |
| 37 | `LOWLEVELCODES2`<span class="ty">int?</span> |  |
| 38 | `LOWLEVELCODES3`<span class="ty">int?</span> |  |
| 39 | `LOWLEVELCODES4`<span class="ty">int?</span> |  |
| 40 | `LOWLEVELCODES5`<span class="ty">int?</span> |  |
| 41 | `LOWLEVELCODES6`<span class="ty">int?</span> |  |
| 42 | `LOWLEVELCODES7`<span class="ty">int?</span> |  |
| 43 | `LOWLEVELCODES8`<span class="ty">int?</span> |  |
| 44 | `LOWLEVELCODES9`<span class="ty">int?</span> |  |
| 45 | `LOWLEVELCODES10`<span class="ty">int?</span> |  |
| 46 | `GUID`<span class="ty">varchar(37)?</span> | Kaydın genel benzersiz kimliği<span class="en">Globally unique record identifier</span> |
| 47 | `USEWSFORPRD`<span class="ty">smallint?</span> |  |
| 48 | `WSREF`<span class="ty">int?</span> | İş istasyonu referansı<span class="en">Workstation reference</span> |
| 49 | `OPREQREF`<span class="ty">int?</span> | Operasyon ihtiyacı referansı<span class="en">Operation requirement reference</span> |
| 50 | `PRINTCNT`<span class="ty">smallint?</span> | Yazdırılma sayısı<span class="en">Print count</span> |
| 51 | `PRINTDATE`<span class="ty">datetime?</span> | Yazdırılma tarihi<span class="en">Print date</span> |
| 52 | `WSTYPE`<span class="ty">smallint?</span> |  |
| 53 | `STDOVHDFORMULA6`<span class="ty">varchar(121)?</span> | Standart genel gider maliyet formülü 6<span class="en">Standard overhead cost formula 6</span> |
| 54 | `STDOVHDRPFORMULA6`<span class="ty">varchar(121)?</span> | Standart genel gider maliyet formülü 6 (raporlama dövizi)<span class="en">Standard overhead cost formula 6 (reporting currency)</span> |
| 55 | `STDOVHDFORMULA7`<span class="ty">varchar(121)?</span> | Standart genel gider maliyet formülü 7<span class="en">Standard overhead cost formula 7</span> |
| 56 | `STDOVHDRPFORMULA7`<span class="ty">varchar(121)?</span> | Standart genel gider maliyet formülü 7 (raporlama dövizi)<span class="en">Standard overhead cost formula 7 (reporting currency)</span> |
| 57 | `STDOVHDFORMULA8`<span class="ty">varchar(121)?</span> | Standart genel gider maliyet formülü 8<span class="en">Standard overhead cost formula 8</span> |
| 58 | `STDOVHDRPFORMULA8`<span class="ty">varchar(121)?</span> | Standart genel gider maliyet formülü 8 (raporlama dövizi)<span class="en">Standard overhead cost formula 8 (reporting currency)</span> |
| 59 | `STDOVHDFORMULA9`<span class="ty">varchar(121)?</span> | Standart genel gider maliyet formülü 9<span class="en">Standard overhead cost formula 9</span> |
| 60 | `STDOVHDRPFORMULA9`<span class="ty">varchar(121)?</span> | Standart genel gider maliyet formülü 9 (raporlama dövizi)<span class="en">Standard overhead cost formula 9 (reporting currency)</span> |
| 61 | `STDOVHDFORMULA10`<span class="ty">varchar(121)?</span> | Standart genel gider maliyet formülü 10<span class="en">Standard overhead cost formula 10</span> |
| 62 | `STDOVHDRPFORMULA10`<span class="ty">varchar(121)?</span> | Standart genel gider maliyet formülü 10 (raporlama dövizi)<span class="en">Standard overhead cost formula 10 (reporting currency)</span> |

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `BOMMASTERREF` | [BOMASTER](LG_XXX_BOMASTER.md) | `LOGICALREF` |  |
| `ROUTINGREF` | [ROUTING](LG_XXX_ROUTING.md) | `LOGICALREF` |  |
| `ENGCHGREF` | [ENGCLINE](LG_XXX_ENGCLINE.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_BOMREVSN_I1 | evet | `LOGICALREF` |
| I021_BOMREVSN_I2 | evet | `BOMMASTERREF`, `CODE` |
| I021_BOMREVSN_I3 |  | `NAME` |
| I021_BOMREVSN_I4 |  | `ACTIVE`, `BOMMASTERREF`, `CODE` |
| I021_BOMREVSN_I5 |  | `BOMMASTERREF`, `CODE` |
