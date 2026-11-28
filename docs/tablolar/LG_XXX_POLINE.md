---
hide:
  - navigation
---

# POLINE

<p class="lede">Üretim emri satırları<span class="en">Production order lines</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_POLINE</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>69</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `PRODORDREF`<span class="ty">int?</span> | Üretim emirleri referansı<span class="en">Production orders reference</span> |
| 3 | `DISPLINEREF`<span class="ty">int?</span> | İş emirleri referansı<span class="en">Work orders reference</span> |
| 4 | `BOMMASTERREF`<span class="ty">int?</span> | Ürün reçetesi referansı<span class="en">Bill of materials reference</span> |
| 5 | `BOMREVREF`<span class="ty">int?</span> | Ürün reçetesi revizyonu referansı<span class="en">Bill of materials revision reference</span> |
| 6 | `LINETYPE`<span class="ty">smallint?</span> | Satır tipi<span class="en">Line type</span> |
| 7 | `LINECLSTYPE`<span class="ty">smallint?</span> | Satır türü<span class="en">Line type</span> |
| 8 | `LINENO_`<span class="ty">smallint?</span> | Satır numarası<span class="en">Line number</span> |
| 9 | `OUTITEMREF`<span class="ty">int?</span> | Malzeme kartları referansı<span class="en">Item cards reference</span> |
| 10 | `ITEMREF`<span class="ty">int?</span> | Malzeme kartları referansı<span class="en">Item cards reference</span> |
| 11 | `UOMREF`<span class="ty">int?</span> | Birim referansı<span class="en">Unit reference</span> |
| 12 | `USREF`<span class="ty">int?</span> | Birim seti referansı<span class="en">Unit set reference</span> |
| 13 | `UINFO1`<span class="ty">float?</span> | Çevrim katsayısı<span class="en">Conversion factor</span> |
| 14 | `UINFO2`<span class="ty">float?</span> | Çevrim katsayısı<span class="en">Conversion factor</span> |
| 15 | `UINFO3`<span class="ty">float?</span> | Boyut katsayısı<span class="en">Dimension factor</span> |
| 16 | `UINFO4`<span class="ty">float?</span> | Boyut katsayısı<span class="en">Dimension factor</span> |
| 17 | `UINFO5`<span class="ty">float?</span> | Boyut katsayısı<span class="en">Dimension factor</span> |
| 18 | `UINFO6`<span class="ty">float?</span> | Boyut katsayısı<span class="en">Dimension factor</span> |
| 19 | `UINFO7`<span class="ty">float?</span> | Boyut katsayısı<span class="en">Dimension factor</span> |
| 20 | `UINFO8`<span class="ty">float?</span> | Boyut katsayısı<span class="en">Dimension factor</span> |
| 21 | `AMOUNT`<span class="ty">float?</span> | Miktar<span class="en">Quantity</span> |
| 22 | `FORMULA`<span class="ty">varchar(251)?</span> | Formül<span class="en">Formula</span> |
| 23 | `FORMULAITEMREF`<span class="ty">int?</span> | Malzeme kartları referansı<span class="en">Item cards reference</span> |
| 24 | `SCRAPFACT`<span class="ty">float?</span> | Fire faktörü (%)<span class="en">Scrap rate (%)</span> |
| 25 | `SCRAPCALC`<span class="ty">smallint?</span> | Fire hesaplama<span class="en">Scrap calculate</span> |
| 26 | `SCALABLE`<span class="ty">smallint?</span> | Ölçeklenebilir<span class="en">Scalable</span> |
| 27 | `ALTITEMUSE`<span class="ty">smallint?</span> | Alternatif malzeme kullanımı<span class="en">Alternative material usage</span> |
| 28 | `TEMPINUSE`<span class="ty">smallint?</span> | Konsinye kullanımı<span class="en">Consignment usage</span> |
| 29 | `NEXTLEVBOMREF`<span class="ty">int?</span> | Ürün reçetesi referansı<span class="en">Bill of materials reference</span> |
| 30 | `SPECODE`<span class="ty">varchar(11)?</span> | Özel kod<span class="en">Special code</span> |
| 31 | `LINEEXP`<span class="ty">varchar(51)?</span> | Satır açıklaması<span class="en">Line description</span> |
| 32 | `INVENNO`<span class="ty">smallint?</span> | Ambar numarası<span class="en">Warehouse number</span> |
| 33 | `ENGINEERING`<span class="ty">smallint?</span> | Mühendislik<span class="en">Engineering</span> |
| 34 | `PRODUCTION`<span class="ty">smallint?</span> | Üretim<span class="en">Production</span> |
| 35 | `COST`<span class="ty">smallint?</span> | Maliyetlendirme<span class="en">Costing</span> |
| 36 | `COSTRATE`<span class="ty">float?</span> | Maliyet katsayısı<span class="en">Cost factor</span> |
| 37 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 38 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 39 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 40 | `WFSTATUS`<span class="ty">int?</span> | İş akışı durumu<span class="en">Workflow status</span> |
| 41 | `ROUTLINEREF`<span class="ty">int?</span> | Üretim rota satırı referansı<span class="en">Production route lines reference</span> |
| 42 | `OPERATIONREF`<span class="ty">int?</span> | İşlem referansı<span class="en">Operation reference</span> |
| 43 | `DETLINE`<span class="ty">smallint?</span> | Detay satırı<span class="en">Detail line</span> |
| 44 | `PREVLINEREF`<span class="ty">int?</span> | Üretim emri satırları referansı<span class="en">Production order lines reference</span> |
| 45 | `EFFECTOPTIME`<span class="ty">smallint?</span> | Operasyon süresini etkiler<span class="en">Effects operation time</span> |
| 46 | `NEXTLEVREVREF`<span class="ty">int?</span> | Sonraki seviye ürün reçetesi revizyonu referansı<span class="en">Next-level bill of materials revision reference</span> |
| 47 | `PARENTID`<span class="ty">int?</span> | Ana bağlantı<span class="en">Parent connection</span> |
| 48 | `CURRENTID`<span class="ty">int?</span> | Bağlantı numarası<span class="en">Connection number</span> |
| 49 | `GROSSUINFO1`<span class="ty">float?</span> | Bürüt birim çevrim katsayısı 1<span class="en">Gross unit conversion factor 1</span> |
| 50 | `GROSSUINFO2`<span class="ty">float?</span> | Bürüt birim çevrim katsayısı 2<span class="en">Gross unit conversion factor 2</span> |
| 51 | `USESTDCOST`<span class="ty">smallint?</span> | Standart maliyet kullanımı<span class="en">Standard cost usage</span> |
| 52 | `PROJECTREF`<span class="ty">int?</span> | Proje referansı<span class="en">Project reference</span> |
| 53 | `VARIANTREF`<span class="ty">int?</span> | Varyant referansı<span class="en">Variant reference</span> |
| 54 | `FORMULAVRNTREFS1`<span class="ty">int?</span> |  |
| 55 | `FORMULAVRNTREFS2`<span class="ty">int?</span> |  |
| 56 | `FORMULAVRNTREFS3`<span class="ty">int?</span> |  |
| 57 | `FORMULAVRNTREFS4`<span class="ty">int?</span> |  |
| 58 | `FORMULAVRNTREFS5`<span class="ty">int?</span> |  |
| 59 | `FORMULAVRNTREFS6`<span class="ty">int?</span> |  |
| 60 | `FORMULAVRNTREFS7`<span class="ty">int?</span> |  |
| 61 | `FORMULAVRNTREFS8`<span class="ty">int?</span> |  |
| 62 | `FORMULAVRNTREFS9`<span class="ty">int?</span> |  |
| 63 | `FORMULAVRNTREFS10`<span class="ty">int?</span> |  |
| 64 | `MEETTYPE`<span class="ty">smallint?</span> |  |
| 65 | `INVUSEPARAM`<span class="ty">smallint?</span> | Kontrol edilecek ambarlar<span class="en">Warehouses to be checked</span> |
| 66 | `FACTORYNR`<span class="ty">smallint?</span> | Fabrika numarası<span class="en">Factory number</span> |
| 67 | `PRODORDTYP`<span class="ty">smallint?</span> |  |
| 68 | `BOMTYPE`<span class="ty">smallint?</span> | Ürün reçetesi türü<span class="en">Bill of materials type</span> |
| 69 | `NEXTLEVBOMTYPE`<span class="ty">smallint?</span> |  |

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `PRODORDREF` | [PRODORD](LG_XXX_PRODORD.md) | `LOGICALREF` |  |
| `DISPLINEREF` | [DISPLINE](LG_XXX_DISPLINE.md) | `LOGICALREF` |  |
| `BOMMASTERREF` | [BOMASTER](LG_XXX_BOMASTER.md) | `LOGICALREF` |  |
| `BOMREVREF` | [BOMREVSN](LG_XXX_BOMREVSN.md) | `LOGICALREF` |  |
| `OUTITEMREF` | [ITEMS](LG_XXX_ITEMS.md) | `LOGICALREF` |  |
| `ITEMREF` | [ITEMS](LG_XXX_ITEMS.md) | `LOGICALREF` |  |
| `UOMREF` | [UNITSETL](LG_XXX_UNITSETL.md) | `LOGICALREF` |  |
| `USREF` | [UNITSETF](LG_XXX_UNITSETF.md) | `LOGICALREF` |  |
| `FORMULAITEMREF` | [ITEMS](LG_XXX_ITEMS.md) | `LOGICALREF` |  |
| `NEXTLEVBOMREF` | [BOMASTER](LG_XXX_BOMASTER.md) | `LOGICALREF` |  |
| `ROUTLINEREF` | [RTNGLINE](LG_XXX_RTNGLINE.md) | `LOGICALREF` |  |
| `OPERATIONREF` | [OPERTION](LG_XXX_OPERTION.md) | `LOGICALREF` |  |
| `PREVLINEREF` | [POLINE](LG_XXX_POLINE.md) | `LOGICALREF` |  |
| `NEXTLEVREVREF` | [BOMREVSN](LG_XXX_BOMREVSN.md) | `LOGICALREF` |  |
| `PROJECTREF` | [PROJECT](LG_XXX_PROJECT.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_POLINE_I1 | evet | `LOGICALREF` |
| I021_POLINE_I2 |  | `DISPLINEREF`, `LINENO_` |
| I021_POLINE_I3 |  | `PRODORDREF` |
| I021_POLINE_I4 |  | `NEXTLEVREVREF` |
