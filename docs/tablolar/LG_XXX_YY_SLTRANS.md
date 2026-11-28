---
hide:
  - navigation
---

# SLTRANS

<p class="lede">Seri/lot hareketleri<span class="en">Serial/lot transactions</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_SLTRANS</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>81</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `STFICHEREF`<span class="ty">int?</span> | Malzeme fişi referansı<span class="en">Material voucher reference</span> |
| 3 | `STTRANSREF`<span class="ty">int?</span> | Malzeme hareketi (satır) referansı<span class="en">Material transaction (line) reference</span> |
| 4 | `INTRANSREF`<span class="ty">int?</span> | Giriş malzeme hareket referansı<span class="en">Input item transaction reference</span> |
| 5 | `INSLTRANSREF`<span class="ty">int?</span> | Giriş lot / seri / stok yeri hareket referansı<span class="en">Input lot / serial / location transaction reference</span> |
| 6 | `INSLAMOUNT`<span class="ty">float?</span> | Miktar (giriş hareketi birimi)<span class="en">Quantity in the input transaction unit</span> |
| 7 | `LINENR`<span class="ty">smallint?</span> | Satır numarası<span class="en">Line number</span> |
| 8 | `ITEMREF`<span class="ty">int?</span> | Malzeme referansı<span class="en">Material reference</span> |
| 9 | `DATE_`<span class="ty">datetime?</span> | Tarih<span class="en">Date</span> |
| 10 | `IOCODE`<span class="ty">smallint?</span> | Girdi / çıktı kodu<span class="en">Input / output code</span> |
| 11 | `INVENNO`<span class="ty">smallint?</span> | Ambar numarası<span class="en">Warehouse number</span> |
| 12 | `FICHETYPE`<span class="ty">smallint?</span> | Bağlı fiş türü<span class="en">Linked slip type</span> |
| 13 | `SLTYPE`<span class="ty">smallint?</span> | Lot / seri türü<span class="en">Lot / serial type</span> |
| 14 | `SLREF`<span class="ty">int?</span> | Lot / seri kayıt referansı<span class="en">Lot / serial record reference</span> |
| 15 | `LOCREF`<span class="ty">int?</span> | Stok yeri kaydı referansı<span class="en">Location record reference</span> |
| 16 | `MAINAMOUNT`<span class="ty">float?</span> | Miktar (ana birim)<span class="en">Quantity in main unit</span> |
| 17 | `UOMREF`<span class="ty">int?</span> | Birim referansı<span class="en">Unit reference</span> |
| 18 | `AMOUNT`<span class="ty">float?</span> | Miktar (satır birimi)<span class="en">Quantity in line unit</span> |
| 19 | `REMAMOUNT`<span class="ty">float?</span> | Ana birim kalan miktar<span class="en">Remaining quantity in main unit</span> |
| 20 | `REMLNUNITAMNT`<span class="ty">float?</span> | Satır birimi kalan miktar<span class="en">Remaining quantity in line unit</span> |
| 21 | `UINFO1`<span class="ty">float?</span> | Birim çevrim katsayısı 1<span class="en">Unit conversion factor 1</span> |
| 22 | `UINFO2`<span class="ty">float?</span> | Birim çevrim katsayısı 2<span class="en">Unit conversion factor 2</span> |
| 23 | `UINFO3`<span class="ty">float?</span> | Boyut katsayısı<span class="en">Dimension factor</span> |
| 24 | `UINFO4`<span class="ty">float?</span> | Boyut katsayısı<span class="en">Dimension factor</span> |
| 25 | `UINFO5`<span class="ty">float?</span> | Boyut katsayısı<span class="en">Dimension factor</span> |
| 26 | `UINFO6`<span class="ty">float?</span> | Boyut katsayısı<span class="en">Dimension factor</span> |
| 27 | `UINFO7`<span class="ty">float?</span> | Boyut katsayısı<span class="en">Dimension factor</span> |
| 28 | `UINFO8`<span class="ty">float?</span> | Boyut katsayısı<span class="en">Dimension factor</span> |
| 29 | `EXPDATE`<span class="ty">datetime?</span> | Son kullanma tarihi<span class="en">Expiry date</span> |
| 30 | `RATESCORE`<span class="ty">smallint?</span> |  |
| 31 | `CANCELLED`<span class="ty">smallint?</span> | İptal edildi<span class="en">Cancelled</span> |
| 32 | `OUTCOST`<span class="ty">float?</span> | Çıkış maliyeti<span class="en">Outgoing cost</span> |
| 33 | `OUTCOSTCURR`<span class="ty">float?</span> | Çıkış maliyeti (raporlama dövizi)<span class="en">Outgoing cost (reporting currency)</span> |
| 34 | `DIFFPRCOST`<span class="ty">float?</span> | Fiyat farkı maliyeti<span class="en">Price difference cost</span> |
| 35 | `DIFFPRCOSTCURR`<span class="ty">float?</span> | Fiyat farkı maliyeti (raporlama dövizi)<span class="en">Price difference cost (reporting currency)</span> |
| 36 | `SERIQCOK`<span class="ty">smallint?</span> | Kalite kontrol uygunluğu<span class="en">Quality control conformity</span> |
| 37 | `LPRODSTAT`<span class="ty">smallint?</span> | Durumu<span class="en">Status</span> |
| 38 | `SOURCETYPE`<span class="ty">smallint?</span> | Kaynak türü<span class="en">Resource type</span> |
| 39 | `SOURCEWSREF`<span class="ty">int?</span> | Kaynak iş istasyonu referansı<span class="en">Resource workstation reference</span> |
| 40 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 41 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 42 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 43 | `WFSTATUS`<span class="ty">int?</span> | İş akışı durumu<span class="en">Workflow status</span> |
| 44 | `DISTORDREF`<span class="ty">int?</span> | Dağıtım emri referansı<span class="en">Distribution order reference</span> |
| 45 | `DISTORDLNREF`<span class="ty">int?</span> | Dağıtım emri satırı referansı<span class="en">Distribution order line reference</span> |
| 46 | `INDORDSLTRNREF`<span class="ty">int?</span> | Dağıtımda lot / seri hareketi referansı<span class="en">Lot / serial transaction reference in distribution</span> |
| 47 | `GROSSUINFO1`<span class="ty">float?</span> | Brüt çevrim katsayısı 1<span class="en">Gross conversion factor 1</span> |
| 48 | `GROSSUINFO2`<span class="ty">float?</span> | Brüt çevrim katsayısı 2<span class="en">Gross conversion factor 2</span> |
| 49 | `ATAXPRCOST`<span class="ty">float?</span> | Ek vergi maliyeti<span class="en">Additional tax cost</span> |
| 50 | `ATAXPRCOSTCURR`<span class="ty">float?</span> | Ek vergi maliyeti (raporlama dövizi)<span class="en">Additional tax cost (reporting currency)</span> |
| 51 | `INFIDX`<span class="ty">float?</span> | Enflasyon endeksi<span class="en">Inflation index</span> |
| 52 | `ORGLOGOID`<span class="ty">varchar(25)?</span> |  |
| 53 | `LINEEXP`<span class="ty">varchar(31)?</span> | Satır açıklaması<span class="en">Line description</span> |
| 54 | `EXIMFCTYPE`<span class="ty">smallint?</span> | İthalat / ihracat fiş türü<span class="en">Import / export slip type</span> |
| 55 | `EXIMFILEREF`<span class="ty">int?</span> | İthalat/ihracat dosyası referansı<span class="en">Import/export file reference</span> |
| 56 | `EXIMPROCNR`<span class="ty">smallint?</span> | İthalat / ihracat hareket emri<span class="en">Foreign trade transaction order</span> |
| 57 | `MAINSLLNREF`<span class="ty">int?</span> | Ana lot / seri hareketi referansı<span class="en">Main lot / serial transaction reference</span> |
| 58 | `MADEOFSHRED`<span class="ty">smallint?</span> | Parçalama yoluyla oluşmuş<span class="en">Generated by splitting</span> |
| 59 | `STATUS`<span class="ty">smallint?</span> | Durum<span class="en">Status</span> |
| 60 | `VARIANTREF`<span class="ty">int?</span> | Varyant referansı<span class="en">Variant reference</span> |
| 61 | `GRPBEGCODE`<span class="ty">varchar(101)?</span> | Grup başlangıç kodu<span class="en">Group start code</span> |
| 62 | `GRPENDCODE`<span class="ty">varchar(101)?</span> | Grup bitiş kodu<span class="en">Group end code</span> |
| 63 | `OUTCOSTUFRS`<span class="ty">float?</span> | Çıkış maliyeti (UFRS)<span class="en">Output cost (IFRS)</span> |
| 64 | `OUTCOSTCURRUFRS`<span class="ty">float?</span> | Çıkış maliyeti (raporlama dövizi, UFRS)<span class="en">Outgoing cost (reporting currency, IFRS)</span> |
| 65 | `DIFFPRCOSTUFRS`<span class="ty">float?</span> | Fiyat farkı maliyeti (UFRS)<span class="en">Price difference cost (IFRS)</span> |
| 66 | `DIFFPRCOSTCURRUFRS`<span class="ty">float?</span> | Fiyat farkı maliyeti (raporlama dövizi, UFRS)<span class="en">Price difference cost (reporting currency, IFRS)</span> |
| 67 | `INFIDXUFRS`<span class="ty">float?</span> | UFRS enflasyon endeksi<span class="en">IFRS inflation index</span> |
| 68 | `ADJPRCOSTUFRS`<span class="ty">float?</span> |  |
| 69 | `ADJPRCOSTCURRUFRS`<span class="ty">float?</span> |  |
| 70 | `GUID`<span class="ty">varchar(37)?</span> | Kaydın genel benzersiz kimliği<span class="en">Globally unique record identifier</span> |
| 71 | `PRDORDREF`<span class="ty">int?</span> | Üretim emri referansı<span class="en">Production order reference</span> |
| 72 | `PRDORDSLPLNRESERVE`<span class="ty">smallint?</span> |  |
| 73 | `INPLNSLTRANSREF`<span class="ty">int?</span> |  |
| 74 | `NOTSHIPPED`<span class="ty">smallint?</span> | Sevk edilmedi<span class="en">Not shipped</span> |
| 75 | `QCTRANSFERREF`<span class="ty">int?</span> |  |
| 76 | `QCTRANSFERAMNT`<span class="ty">float?</span> |  |
| 77 | `SPECODE`<span class="ty">varchar(17)?</span> | Özel kod<span class="en">Special code</span> |
| 78 | `SPECODE2`<span class="ty">varchar(41)?</span> | Özel kod 2<span class="en">Special code 2</span> |
| 79 | `QCTRANSFERREF2`<span class="ty">int?</span> |  |
| 80 | `QCTRANSFERAMNT2`<span class="ty">float?</span> |  |
| 81 | `TIBBICIHAZURTDATE`<span class="ty">datetime?</span> | Tıbbi cihaz üretim tarihi<span class="en">Medical device production date</span> |

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `STFICHEREF` | [STFICHE](LG_XXX_YY_STFICHE.md) | `LOGICALREF` |  |
| `STTRANSREF` | [STLINE](LG_XXX_YY_STLINE.md) | `LOGICALREF` |  |
| `INTRANSREF` | [STLINE](LG_XXX_YY_STLINE.md) | `LOGICALREF` |  |
| `INSLTRANSREF` | [SLTRANS](LG_XXX_YY_SLTRANS.md) | `LOGICALREF` |  |
| `ITEMREF` | [ITEMS](LG_XXX_ITEMS.md) | `LOGICALREF` |  |
| `SLREF` | [SERILOTN](LG_XXX_YY_SERILOTN.md) | `LOGICALREF` |  |
| `LOCREF` | [LOCATION](LG_XXX_LOCATION.md) | `LOGICALREF` |  |
| `UOMREF` | [UNITSETL](LG_XXX_UNITSETL.md) | `LOGICALREF` |  |
| `SOURCEWSREF` | [WORKSTAT](LG_XXX_WORKSTAT.md) | `LOGICALREF` |  |
| `DISTORDREF` | [DISTORD](LG_XXX_YY_DISTORD.md) | `LOGICALREF` |  |
| `DISTORDLNREF` | [DISTORDLINE](LG_XXX_YY_DISTORDLINE.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_SLTRANS_I1 | evet | `LOGICALREF` |
| I021_06_SLTRANS_I10 |  | `INTRANSREF` |
| I021_06_SLTRANS_I2 |  | `STTRANSREF`, `LINENR` |
| I021_06_SLTRANS_I3 |  | `SLREF` |
| I021_06_SLTRANS_I4 |  | `ITEMREF`, `VARIANTREF`, `INVENNO`, `IOCODE`, `DATE_` |
| I021_06_SLTRANS_I5 |  | `INSLTRANSREF` |
| I021_06_SLTRANS_I6 |  | `DISTORDLNREF`, `LINENR` |
| I021_06_SLTRANS_I7 | evet | `SITEID`, `ORGLOGICREF`, `LOGICALREF` |
| I021_06_SLTRANS_I8 |  | `STFICHEREF` |
| I021_06_SLTRANS_I9 |  | `GUID` |
