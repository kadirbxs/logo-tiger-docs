---
hide:
  - navigation
---

# BOMLINE

<p class="lede">Reçete satırları<span class="en">Bill of materials lines</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_BOMLINE</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>59</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `BOMREVREF`<span class="ty">int?</span> | Ürün reçetesi revizyonu referansı<span class="en">Bill of materials revision reference</span> |
| 3 | `LINETYPE`<span class="ty">smallint?</span> | Satır tipi<span class="en">Line type</span> |
| 4 | `LINENO_`<span class="ty">smallint?</span> | Satır numarası<span class="en">Line number</span> |
| 5 | `OUTITEMREF`<span class="ty">int?</span> | Koşul malzeme (sınıf) referansı<span class="en">Conditioning material (class) reference</span> |
| 6 | `ITEMREF`<span class="ty">int?</span> | Malzeme kartı referansı<span class="en">Item card reference</span> |
| 7 | `UOMREF`<span class="ty">int?</span> | Birim referansı<span class="en">Unit reference</span> |
| 8 | `USREF`<span class="ty">int?</span> | Birim seti referansı<span class="en">Unit set reference</span> |
| 9 | `UINFO1`<span class="ty">float?</span> | Çevrim katsayısı<span class="en">Conversion factor</span> |
| 10 | `UINFO2`<span class="ty">float?</span> | Çevrim katsayısı<span class="en">Conversion factor</span> |
| 11 | `UINFO3`<span class="ty">float?</span> | Boyut katsayısı<span class="en">Dimension factor</span> |
| 12 | `UINFO4`<span class="ty">float?</span> | Boyut katsayısı<span class="en">Dimension factor</span> |
| 13 | `UINFO5`<span class="ty">float?</span> | Boyut katsayısı<span class="en">Dimension factor</span> |
| 14 | `UINFO6`<span class="ty">float?</span> | Boyut katsayısı<span class="en">Dimension factor</span> |
| 15 | `UINFO7`<span class="ty">float?</span> | Boyut katsayısı<span class="en">Dimension factor</span> |
| 16 | `UINFO8`<span class="ty">float?</span> | Boyut katsayısı<span class="en">Dimension factor</span> |
| 17 | `AMOUNT`<span class="ty">float?</span> | Miktar<span class="en">Quantity</span> |
| 18 | `SCRAPFACT`<span class="ty">float?</span> | Fire faktörü<span class="en">Scrap rate</span> |
| 19 | `SCRAPCALC`<span class="ty">smallint?</span> | Fire hesaplama yöntemi<span class="en">Scrap calculate method</span> |
| 20 | `SCALABLE`<span class="ty">smallint?</span> | Ölçeklenebilir<span class="en">Scalable</span> |
| 21 | `ALTITEMUSE`<span class="ty">smallint?</span> | Alternatif malzeme kullanımı<span class="en">Using alternative material</span> |
| 22 | `TEMPINUSE`<span class="ty">smallint?</span> | Konsinye kullanımı<span class="en">Using consignment</span> |
| 23 | `NEXTLEVELBOMREF`<span class="ty">int?</span> | Ürün reçetesi referansı<span class="en">Bill of material reference</span> |
| 24 | `SPECODE`<span class="ty">varchar(11)?</span> | Özel kod<span class="en">Special code</span> |
| 25 | `BOMLINEEXP`<span class="ty">varchar(51)?</span> | Ürün reçetesi satır açıklaması<span class="en">Bill of material line description</span> |
| 26 | `INVENNO`<span class="ty">smallint?</span> | Ambar numarası<span class="en">Warehouse number</span> |
| 27 | `ENGINEERING`<span class="ty">smallint?</span> | Mühendislik<span class="en">Engineering</span> |
| 28 | `PRODUCTION`<span class="ty">smallint?</span> | Üretim<span class="en">Production</span> |
| 29 | `COST`<span class="ty">smallint?</span> | Maliyet<span class="en">Cost</span> |
| 30 | `COSTRATE`<span class="ty">float?</span> | Maliyet oranı<span class="en">Cost rate</span> |
| 31 | `FORMULA`<span class="ty">varchar(251)?</span> | Formül<span class="en">Formula</span> |
| 32 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 33 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 34 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 35 | `WFSTATUS`<span class="ty">int?</span> | İş akışı durumu<span class="en">Workflow status</span> |
| 36 | `BOMMASTERREF`<span class="ty">int?</span> | Ürün reçetesi referansı<span class="en">Bill of material reference</span> |
| 37 | `LINECLSTYPE`<span class="ty">smallint?</span> | Satır türü<span class="en">Line type</span> |
| 38 | `DETLINE`<span class="ty">smallint?</span> | Detay satırı<span class="en">Detail line</span> |
| 39 | `PREVLINEREF`<span class="ty">int?</span> | Üst malzeme satır referansı<span class="en">Parent item line reference</span> |
| 40 | `ROUTLINEREF`<span class="ty">int?</span> | Üretim rota satırı referansı<span class="en">Production route line reference</span> |
| 41 | `OPERATIONREF`<span class="ty">int?</span> | İşlem referansı<span class="en">Operation reference</span> |
| 42 | `FORMULAITEMREF`<span class="ty">int?</span> | Malzeme formül referansı<span class="en">Item in formula reference</span> |
| 43 | `NEXTLEVREVREF`<span class="ty">int?</span> | Sonraki seviye ürün reçetesi revizyonu referansı<span class="en">Next-level bill of materials revision reference</span> |
| 44 | `EFFECTOPTIME`<span class="ty">smallint?</span> | Operasyon süresini etkiler<span class="en">Effects operation time</span> |
| 45 | `DREF`<span class="ty">int?</span> | Dağıtım şablonu referansı<span class="en">Distribution template reference</span> |
| 46 | `BYDEFAULTEXISTS`<span class="ty">smallint?</span> |  |
| 47 | `GROSSUINFO1`<span class="ty">float?</span> | Bürüt çevrim katsayısı 1<span class="en">Gross conversion factor 1</span> |
| 48 | `GROSSUINFO2`<span class="ty">float?</span> | Bürüt çevrim katsayısı 2<span class="en">Gross conversion factor 2</span> |
| 49 | `USESTDCOST`<span class="ty">smallint?</span> | Standart maliyet kullanımı<span class="en">Standard cost usage</span> |
| 50 | `OVERLAPWITH`<span class="ty">smallint?</span> |  |
| 51 | `OVERLAPMETHOD`<span class="ty">smallint?</span> |  |
| 52 | `OVERLAPTYPE`<span class="ty">smallint?</span> | Örtüşme tipi<span class="en">Overlapping type</span> |
| 53 | `OVERLAPVALUE`<span class="ty">float?</span> | Örtüşme değeri<span class="en">Overlapping value</span> |
| 54 | `OVERLAPUNIT`<span class="ty">smallint?</span> | Örtüşme birimi<span class="en">Overlapping unit</span> |
| 55 | `BOMTYPE`<span class="ty">smallint?</span> | Ürün reçetesi türü<span class="en">Bill of materials type</span> |
| 56 | `NEXTLEVBOMTYPE`<span class="ty">smallint?</span> |  |
| 57 | `VARIANTREF`<span class="ty">int?</span> | Varyant referansı<span class="en">Variant reference</span> |
| 58 | `OPTIONAL`<span class="ty">smallint?</span> | Opsiyonel<span class="en">Optional</span> |
| 59 | `DEFCOSTTYPE`<span class="ty">smallint?</span> |  |

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `BOMREVREF` | [BOMREVSN](LG_XXX_BOMREVSN.md) | `LOGICALREF` |  |
| `OUTITEMREF` | [ITEMS](LG_XXX_ITEMS.md) | `LOGICALREF` |  |
| `ITEMREF` | [ITEMS](LG_XXX_ITEMS.md) | `LOGICALREF` |  |
| `UOMREF` | [UNITSETL](LG_XXX_UNITSETL.md) | `LOGICALREF` |  |
| `USREF` | [UNITSETF](LG_XXX_UNITSETF.md) | `LOGICALREF` |  |
| `NEXTLEVELBOMREF` | [BOMASTER](LG_XXX_BOMASTER.md) | `LOGICALREF` |  |
| `BOMMASTERREF` | [BOMASTER](LG_XXX_BOMASTER.md) | `LOGICALREF` |  |
| `PREVLINEREF` | [BOMLINE](LG_XXX_BOMLINE.md) | `LOGICALREF` |  |
| `ROUTLINEREF` | [RTNGLINE](LG_XXX_RTNGLINE.md) | `LOGICALREF` |  |
| `OPERATIONREF` | [OPERTION](LG_XXX_OPERTION.md) | `LOGICALREF` |  |
| `FORMULAITEMREF` | [ITEMS](LG_XXX_ITEMS.md) | `LOGICALREF` |  |
| `NEXTLEVREVREF` | [BOMREVSN](LG_XXX_BOMREVSN.md) | `LOGICALREF` |  |
| `DREF` | [DISTTEMP](LG_XXX_DISTTEMP.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_BOMLINE_I1 | evet | `LOGICALREF` |
| I021_BOMLINE_I2 |  | `BOMREVREF`, `LINENO_` |
| I021_BOMLINE_I3 |  | `BOMREVREF`, `PREVLINEREF` |
| I021_BOMLINE_I4 |  | `ITEMREF` |
| I021_BOMLINE_I5 |  | `PRODUCTION` |
| I021_BOMLINE_I6 |  | `NEXTLEVREVREF` |
| I021_BOMLINE_I7 |  | `OUTITEMREF` |
