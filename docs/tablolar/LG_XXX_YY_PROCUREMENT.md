---
hide:
  - navigation
---

# PROCUREMENT

<p class="lede">Üretim emri malzeme temin kayıtları<span class="en">Production order material procurement records</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_PROCUREMENT</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>43</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `PRODORDREF`<span class="ty">int?</span> | Üretim emri referansı<span class="en">Production order reference</span> |
| 3 | `POLINEREF`<span class="ty">int?</span> | Üretim emri satır referansı<span class="en">Production order line reference</span> |
| 4 | `DISPLINEREF`<span class="ty">int?</span> | İş emri referansı<span class="en">Work order reference</span> |
| 5 | `INVENNR`<span class="ty">smallint?</span> | Hedef ambar numarası (tedarik)<span class="en">Target warehouse number for procurement</span> |
| 6 | `ITEMREF`<span class="ty">int?</span> | Temin edilen malzeme referansı<span class="en">Procured item reference</span> |
| 7 | `UOMREF`<span class="ty">int?</span> | Birim referansı<span class="en">Unit reference</span> |
| 8 | `AMOUNT`<span class="ty">float?</span> | Miktar<span class="en">Quantity</span> |
| 9 | `MAINITEMREF`<span class="ty">int?</span> | Ana malzeme referansı<span class="en">Main item reference</span> |
| 10 | `MAINUOMREF`<span class="ty">int?</span> | Ana birim referansı<span class="en">Main unit reference</span> |
| 11 | `MAINAMOUNT`<span class="ty">float?</span> | Ana miktar<span class="en">Main quantity</span> |
| 12 | `PROCURETYPE`<span class="ty">smallint?</span> | Temin türü<span class="en">Procurement type</span> |
| 13 | `FICHEREF`<span class="ty">int?</span> | Fiş referansı<span class="en">Voucher reference</span> |
| 14 | `FICHELINEREF`<span class="ty">int?</span> | Fiş satırı referansı<span class="en">Voucher line reference</span> |
| 15 | `CLCARDREF`<span class="ty">int?</span> | Cari hesap referansı<span class="en">Account reference</span> |
| 16 | `PLNSTFICHEREF`<span class="ty">int?</span> | Planlanan malzeme fişi referansı<span class="en">Planned item voucher reference</span> |
| 17 | `PLNSTLINEREF`<span class="ty">int?</span> | Planlanan malzeme fişi satırı referansı<span class="en">Planned item voucher line reference</span> |
| 18 | `UINFO1`<span class="ty">float?</span> | Alternatif malzeme birim çevrim katsayısı<span class="en">Alternative item unit conversion factor</span> |
| 19 | `UINFO2`<span class="ty">float?</span> | Alternatif malzeme birim çevrim katsayısı<span class="en">Alternative item unit conversion factor</span> |
| 20 | `UINFO3`<span class="ty">float?</span> | Alternatif malzeme birim boyut katsayısı<span class="en">Alternative item unit dimension factor</span> |
| 21 | `UINFO4`<span class="ty">float?</span> | Alternatif malzeme birim boyut katsayısı<span class="en">Alternative item unit dimension factor</span> |
| 22 | `UINFO5`<span class="ty">float?</span> | Alternatif malzeme birim boyut katsayısı<span class="en">Alternative item unit dimension factor</span> |
| 23 | `UINFO6`<span class="ty">float?</span> | Alternatif malzeme birim boyut katsayısı<span class="en">Alternative item unit dimension factor</span> |
| 24 | `UINFO7`<span class="ty">float?</span> | Alternatif malzeme birim boyut katsayısı<span class="en">Alternative item unit dimension factor</span> |
| 25 | `UINFO8`<span class="ty">float?</span> | Alternatif malzeme birim boyut katsayısı<span class="en">Alternative item unit dimension factor</span> |
| 26 | `ITEMALTER`<span class="ty">smallint?</span> | Alternatif malzemeyle temin<span class="en">Procurement with alternative material</span> |
| 27 | `ITEMTEMP`<span class="ty">smallint?</span> | Konsinye malzemeyle temin<span class="en">Procurement with consignment material</span> |
| 28 | `MAINUINFO1`<span class="ty">float?</span> | Ana malzeme birimi çevrim katsayısı<span class="en">Main item unit conversion factor</span> |
| 29 | `MAINUINFO2`<span class="ty">float?</span> | Ana malzeme birimi çevrim katsayısı<span class="en">Main item unit conversion factor</span> |
| 30 | `MAINUINFO3`<span class="ty">float?</span> | Ana malzeme birimi çevrim katsayısı<span class="en">Main item unit dimension factor</span> |
| 31 | `MAINUINFO4`<span class="ty">float?</span> | Ana malzeme birimi çevrim katsayısı<span class="en">Main item unit dimension factor</span> |
| 32 | `MAINUINFO5`<span class="ty">float?</span> | Ana malzeme birimi çevrim katsayısı<span class="en">Main item unit dimension factor</span> |
| 33 | `MAINUINFO6`<span class="ty">float?</span> | Ana malzeme birimi çevrim katsayısı<span class="en">Main item unit dimension factor</span> |
| 34 | `MAINUINFO7`<span class="ty">float?</span> | Ana malzeme birimi çevrim katsayısı<span class="en">Main item unit dimension factor</span> |
| 35 | `MAINUINFO8`<span class="ty">float?</span> | Ana malzeme birimi çevrim katsayısı<span class="en">Main item unit dimension factor</span> |
| 36 | `GROSSUINFO1`<span class="ty">float?</span> | Bürüt alternatif malzeme birimi çevrim katsayısı 1<span class="en">Gross alternative item unit conversion factor 1</span> |
| 37 | `GROSSUINFO2`<span class="ty">float?</span> | Bürüt alternatif malzeme birimi çevrim katsayısı 2<span class="en">Gross alternative item unit conversion factor 2</span> |
| 38 | `GROSSMAINUINFO1`<span class="ty">float?</span> | Bürüt ana malzeme birimi çevrim katsayısı 1<span class="en">Gross main item unit conversion factor 1</span> |
| 39 | `GROSSMAINUINFO2`<span class="ty">float?</span> | Bürüt ana malzeme birimi çevrim katsayısı 2<span class="en">Gross main item unit conversion factor 2</span> |
| 40 | `CONVERTED`<span class="ty">smallint?</span> | Veri güncelleme<span class="en">Data update</span> |
| 41 | `VARIANTREF`<span class="ty">int?</span> | Varyant referansı<span class="en">Variant reference</span> |
| 42 | `MAINVARIANTREF`<span class="ty">int?</span> | Ana varyant referansı<span class="en">Main variant reference</span> |
| 43 | `PRODORDTYP`<span class="ty">smallint?</span> |  |

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `LOGICALREF` | [ORFLINE](LG_XXX_YY_ORFLINE.md) | `LOGICALREF` |  |
| `PRODORDREF` | [PRODORD](LG_XXX_PRODORD.md) | `LOGICALREF` |  |
| `POLINEREF` | [POLINE](LG_XXX_POLINE.md) | `LOGICALREF` |  |
| `DISPLINEREF` | [DISPLINE](LG_XXX_DISPLINE.md) | `LOGICALREF` |  |
| `ITEMREF` | [ITEMS](LG_XXX_ITEMS.md) | `LOGICALREF` |  |
| `UOMREF` | [UNITSETL](LG_XXX_UNITSETL.md) | `LOGICALREF` |  |
| `MAINITEMREF` | [ITEMS](LG_XXX_ITEMS.md) | `LOGICALREF` |  |
| `MAINUOMREF` | [UNITSETL](LG_XXX_UNITSETL.md) | `LOGICALREF` |  |
| `FICHEREF` | [ORFICHE](LG_XXX_YY_ORFICHE.md) | `LOGICALREF` |  |
| `CLCARDREF` | [CLCARD](LG_XXX_CLCARD.md) | `LOGICALREF` |  |
| `PLNSTFICHEREF` | [STFICHE](LG_XXX_YY_STFICHE.md) | `LOGICALREF` |  |
| `PLNSTLINEREF` | [STLINE](LG_XXX_YY_STLINE.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_PROCUREMENT_I1 | evet | `LOGICALREF` |
| I021_06_PROCUREMENT_I2 |  | `PRODORDREF` |
| I021_06_PROCUREMENT_I3 |  | `POLINEREF` |
| I021_06_PROCUREMENT_I4 |  | `PROCURETYPE`, `FICHEREF` |
| I021_06_PROCUREMENT_I5 |  | `PROCURETYPE`, `FICHELINEREF` |
