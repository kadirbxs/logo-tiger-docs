---
hide:
  - navigation
---

# EMUHACC

<p class="lede">Muhasebe hesapları<span class="en">General ledger accounts</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_EMUHACC</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>89</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `ACTIVE`<span class="ty">smallint?</span> | Kullanım durumu<span class="en">Usage status</span> |
| 3 | `CODE`<span class="ty">varchar(101)?</span> | Muhasebe hesap kodu<span class="en">GL account code</span> |
| 4 | `DEFINITION_`<span class="ty">varchar(101)?</span> | Hesap adı<span class="en">Account name</span> |
| 5 | `EXTNAME`<span class="ty">varchar(101)?</span> | İkinci açıklama<span class="en">Second description</span> |
| 6 | `SPECODE`<span class="ty">varchar(11)?</span> | Özel kod<span class="en">Special code</span> |
| 7 | `CYPHCODE`<span class="ty">varchar(11)?</span> | Yetki kodu<span class="en">Authorization code</span> |
| 8 | `UNITS`<span class="ty">varchar(5)?</span> | Birim<span class="en">Unit</span> |
| 9 | `ADDINFOPTR`<span class="ty">int?</span> | Ek bilgi referansı<span class="en">Data extension file reference</span> |
| 10 | `CENTERREF`<span class="ty">int?</span> | Masraf merkezi referansı<span class="en">Cost center reference</span> |
| 11 | `CURRDIFREF`<span class="ty">int?</span> | Kur farkı hesabı referansı<span class="en">Exchange rate difference account reference</span> |
| 12 | `SUBACCOUNTS`<span class="ty">int?</span> | Alt hesap sayısı<span class="en">Number of sub-accounts</span> |
| 13 | `LEVEL_`<span class="ty">smallint?</span> | Hesap seviyesi<span class="en">Account level</span> |
| 14 | `GROUPCODE`<span class="ty">smallint?</span> | Grup kodu<span class="en">Group code</span> |
| 15 | `ACCTYPE`<span class="ty">smallint?</span> | Hesap türü<span class="en">Account type</span> |
| 16 | `QUANCTRL`<span class="ty">smallint?</span> | Miktar kontrolü<span class="en">Quantity control</span> |
| 17 | `CENTERCTRL`<span class="ty">smallint?</span> | Masraf merkezi kontrolü<span class="en">Cost center control</span> |
| 18 | `EXTENREF`<span class="ty">int?</span> |  |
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
| 31 | `ORGLOGICALREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 32 | `WFSTATUS`<span class="ty">int?</span> | İş akışı durumu<span class="en">Workflow status</span> |
| 33 | `POSTINGONLY`<span class="ty">smallint?</span> | Kullanımda değil<span class="en">Not in use</span> |
| 34 | `CATEGORY`<span class="ty">int?</span> | Kullanımda değil<span class="en">Not in use</span> |
| 35 | `FTFLAGS`<span class="ty">varchar(51)?</span> | Kullanımda değil<span class="en">Not in use</span> |
| 36 | `MONETARY`<span class="ty">smallint?</span> | Parasal / parasal olmayan<span class="en">Monetary item / nonmonetary item</span> |
| 37 | `PROJECTCTRL`<span class="ty">smallint?</span> | Proje kontrol<span class="en">Project control</span> |
| 38 | `NOTINFLATED`<span class="ty">smallint?</span> | Enflasyon hesaplama işareti<span class="en">Inflation calculation flag</span> |
| 39 | `CURRDIFFDEBTREF`<span class="ty">int?</span> | Kur farkı borç hesabı referansı<span class="en">Exchange difference debit account reference</span> |
| 40 | `INFDIFFACCREF`<span class="ty">int?</span> | Enflasyon fark hesabı referansı<span class="en">Inflation difference account reference</span> |
| 41 | `ISANBDGTLINE`<span class="ty">smallint?</span> |  |
| 42 | `BDGTACCREF`<span class="ty">int?</span> |  |
| 43 | `BDREFLACCREF`<span class="ty">int?</span> |  |
| 44 | `BDGTPAYAREF`<span class="ty">int?</span> |  |
| 45 | `BDPAYREFLAREF`<span class="ty">int?</span> |  |
| 46 | `CRBDGTACCLN`<span class="ty">smallint?</span> |  |
| 47 | `CRBDGTPAYALN`<span class="ty">smallint?</span> |  |
| 48 | `CORPCODE1`<span class="ty">varchar(3)?</span> |  |
| 49 | `CORPCODE2`<span class="ty">varchar(3)?</span> |  |
| 50 | `CORPCODE3`<span class="ty">varchar(3)?</span> |  |
| 51 | `CORPCODE4`<span class="ty">varchar(3)?</span> |  |
| 52 | `FUNCCODE1`<span class="ty">varchar(3)?</span> |  |
| 53 | `FUNCCODE2`<span class="ty">varchar(3)?</span> |  |
| 54 | `FUNCCODE3`<span class="ty">varchar(3)?</span> |  |
| 55 | `FUNCCODE4`<span class="ty">varchar(3)?</span> |  |
| 56 | `FINCODE`<span class="ty">varchar(3)?</span> |  |
| 57 | `ECOCODE1`<span class="ty">varchar(3)?</span> |  |
| 58 | `ECOCODE2`<span class="ty">varchar(3)?</span> |  |
| 59 | `ECOCODE3`<span class="ty">varchar(3)?</span> |  |
| 60 | `ECOCODE4`<span class="ty">varchar(3)?</span> |  |
| 61 | `VATREFLAREF`<span class="ty">int?</span> |  |
| 62 | `VATREFLOTHAREF`<span class="ty">int?</span> |  |
| 63 | `CCURRENCY`<span class="ty">smallint?</span> | Döviz türü<span class="en">Currency type</span> |
| 64 | `CURRATETYPE`<span class="ty">smallint?</span> | Kur türü<span class="en">Exchange rate type</span> |
| 65 | `FIXEDCURRTYPE`<span class="ty">smallint?</span> |  |
| 66 | `CLDEF`<span class="ty">varchar(201)?</span> |  |
| 67 | `TAXNR`<span class="ty">varchar(12)?</span> | Vergi numarası<span class="en">Tax number</span> |
| 68 | `FORTAXDECL`<span class="ty">smallint?</span> |  |
| 69 | `VATACC`<span class="ty">smallint?</span> |  |
| 70 | `GRPTRANSACCREF`<span class="ty">int?</span> |  |
| 71 | `SPECODE2`<span class="ty">varchar(11)?</span> | Özel kod 2<span class="en">Special code 2</span> |
| 72 | `SPECODE3`<span class="ty">varchar(11)?</span> | Özel kod 3<span class="en">Special code 3</span> |
| 73 | `SPECODE4`<span class="ty">varchar(11)?</span> | Özel kod 4<span class="en">Special code 4</span> |
| 74 | `SPECODE5`<span class="ty">varchar(11)?</span> | Özel kod 5<span class="en">Special code 5</span> |
| 75 | `TCKNO`<span class="ty">varchar(16)?</span> | T.C. kimlik numarası<span class="en">Turkish ID number</span> |
| 76 | `ISPERSCOMP`<span class="ty">smallint?</span> | Şahıs şirketi<span class="en">Sole proprietorship</span> |
| 77 | `ISCASH`<span class="ty">smallint?</span> |  |
| 78 | `TEXTINC`<span class="ty">smallint?</span> | Ek açıklama (metin) var<span class="en">Has attached text</span> |
| 79 | `TEXTINCENG`<span class="ty">smallint?</span> | İngilizce ek açıklama (metin) var<span class="en">Has attached english text</span> |
| 80 | `INFCORRACCREF`<span class="ty">int?</span> |  |
| 81 | `REFLECTOUTCACCREF`<span class="ty">int?</span> |  |
| 82 | `NEGDIFFACCREF`<span class="ty">int?</span> |  |
| 83 | `POSDIFFACCREF`<span class="ty">int?</span> |  |
| 84 | `ACCRELCONTROL`<span class="ty">smallint?</span> |  |
| 85 | `GUID`<span class="ty">varchar(37)?</span> | Kaydın genel benzersiz kimliği<span class="en">Globally unique record identifier</span> |
| 86 | `REFLECTINCACCREF`<span class="ty">int?</span> |  |
| 87 | `OPEX`<span class="ty">smallint?</span> |  |
| 88 | `PINDEXCALCTYP`<span class="ty">smallint?</span> |  |
| 89 | `INVBOOK`<span class="ty">smallint?</span> |  |

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `CENTERREF` | [EMCENTER](LG_XXX_EMCENTER.md) | `LOGICALREF` |  |
| `CURRDIFREF` | [EMUHACC](LG_XXX_EMUHACC.md) | `LOGICALREF` |  |
| `CURRDIFFDEBTREF` | [EMUHACC](LG_XXX_EMUHACC.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_EMUHACC_I1 | evet | `LOGICALREF` |
| I021_EMUHACC_I2 | evet | `CODE` |
| I021_EMUHACC_I3 |  | `DEFINITION_` |
| I021_EMUHACC_I4 | evet | `ACTIVE`, `CODE` |
| I021_EMUHACC_I5 |  | `ACTIVE`, `DEFINITION_` |
| I021_EMUHACC_I6 |  | `EXTNAME` |
| I021_EMUHACC_I7 |  | `ACTIVE` |
| I021_EMUHACC_I8 |  | `SUBACCOUNTS` |
| I021_EMUHACC_I99 |  | `LOGICALREF`, `CODE` · INCLUDE `CYPHCODE`, `DEFINITION_`, `EXTNAME`, `LEVEL_` |
