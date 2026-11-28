---
hide:
  - navigation
---

# SRVCARD

<p class="lede">Hizmet kartları<span class="en">Service cards</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_SRVCARD</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>68</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `ACTIVE`<span class="ty">smallint?</span> | Hizmet kartı durumu<span class="en">Service card status</span> |
| 3 | [`CARDTYPE`](#cardtype)<span class="ty">smallint?</span> | Hizmet kartı türü<span class="en">Service card type</span> |
| 4 | `CODE`<span class="ty">varchar(25)?</span> | Hizmet kartı kodu<span class="en">Service card code</span> |
| 5 | `DEFINITION_`<span class="ty">varchar(51)?</span> | Hizmet kartı açıklaması<span class="en">Service card description</span> |
| 6 | `SPECODE`<span class="ty">varchar(11)?</span> | Özel kod<span class="en">Special code</span> |
| 7 | `CYPHCODE`<span class="ty">varchar(11)?</span> | Yetki kodu<span class="en">Authorization code</span> |
| 8 | `VAT`<span class="ty">float?</span> | KDV oranı<span class="en">VAT rate</span> |
| 9 | `EXTENREF`<span class="ty">int?</span> |  |
| 10 | `PAYMENTREF`<span class="ty">int?</span> | Ödeme planı referansı<span class="en">Payment plan reference</span> |
| 11 | `UNITSETREF`<span class="ty">int?</span> | Birim seti referansı<span class="en">Unit set reference</span> |
| 12 | `CAPIBLOCK_CREATEDBY`<span class="ty">smallint?</span> | Kaydı oluşturan kullanıcı<span class="en">User who created the record</span> |
| 13 | `CAPIBLOCK_CREADEDDATE`<span class="ty">datetime?</span> | Oluşturma tarihi<span class="en">Creation date</span> |
| 14 | `CAPIBLOCK_CREATEDHOUR`<span class="ty">smallint?</span> | Oluşturma saati<span class="en">Creation hour</span> |
| 15 | `CAPIBLOCK_CREATEDMIN`<span class="ty">smallint?</span> | Oluşturma dakikası<span class="en">Creation minute</span> |
| 16 | `CAPIBLOCK_CREATEDSEC`<span class="ty">smallint?</span> | Oluşturma saniyesi<span class="en">Creation second</span> |
| 17 | `CAPIBLOCK_MODIFIEDBY`<span class="ty">smallint?</span> | Kaydı son değiştiren kullanıcı<span class="en">User who last modified the record</span> |
| 18 | `CAPIBLOCK_MODIFIEDDATE`<span class="ty">datetime?</span> | Son değişiklik tarihi<span class="en">Last modification date</span> |
| 19 | `CAPIBLOCK_MODIFIEDHOUR`<span class="ty">smallint?</span> | Son değişiklik saati<span class="en">Last modification hour</span> |
| 20 | `CAPIBLOCK_MODIFIEDMIN`<span class="ty">smallint?</span> | Son değişiklik dakikası<span class="en">Last modification minute</span> |
| 21 | `CAPIBLOCK_MODIFIEDSEC`<span class="ty">smallint?</span> | Son değişiklik saniyesi<span class="en">Last modification second</span> |
| 22 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 23 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 24 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 25 | `WFSTATUS`<span class="ty">int?</span> | İş akışı durumu<span class="en">Workflow status</span> |
| 26 | `RETURNVAT`<span class="ty">float?</span> | İade KDV oranı<span class="en">Return VAT rate</span> |
| 27 | `IMPORTEXPNS`<span class="ty">smallint?</span> | İthalat masrafı<span class="en">Import expense</span> |
| 28 | `AFFECTCOST`<span class="ty">smallint?</span> | Maliyeti etkiler<span class="en">Affects cost</span> |
| 29 | `ADDTAXREF`<span class="ty">int?</span> | Ek vergi referansı<span class="en">Additional tax reference</span> |
| 30 | `DISTTYPE`<span class="ty">smallint?</span> | Dağıtım türü<span class="en">Distribution type</span> |
| 31 | `EXTACCESSFLAGS`<span class="ty">int?</span> | Dış ortam erişim seçenekleri (e-iş, satış noktası)<span class="en">External access options (e-business, point of sale)</span> |
| 32 | `USEDINPERIODS`<span class="ty">smallint?</span> |  |
| 33 | `CANDEDUCT`<span class="ty">smallint?</span> | Tevkifat uygulanabilir<span class="en">Withholding applicable</span> |
| 34 | `DEDUCTIONPART1`<span class="ty">smallint?</span> | Tevkifat oranı (pay)<span class="en">Withholding rate (numerator)</span> |
| 35 | `DEDUCTIONPART2`<span class="ty">smallint?</span> | Tevkifat oranı (payda)<span class="en">Withholding rate (denominator)</span> |
| 36 | `EXEMPTFROMTAXDECL`<span class="ty">smallint?</span> | Vergi beyannamesinden muaf<span class="en">Exempt from tax declaration</span> |
| 37 | `CURRDIFF`<span class="ty">smallint?</span> |  |
| 38 | `DEDUCTCODE`<span class="ty">varchar(11)?</span> | Tevkifat kodu<span class="en">Withholding code</span> |
| 39 | `PROJECTREF`<span class="ty">int?</span> | Proje referansı<span class="en">Project reference</span> |
| 40 | `DEFINITION2`<span class="ty">varchar(201)?</span> | Açıklama 2<span class="en">Description 2</span> |
| 41 | `PARENTSRVREF`<span class="ty">int?</span> | Ana hizmet kartı referansı<span class="en">Parent service card reference</span> |
| 42 | `LOWLEVELCODES1`<span class="ty">int?</span> |  |
| 43 | `LOWLEVELCODES2`<span class="ty">int?</span> |  |
| 44 | `LOWLEVELCODES3`<span class="ty">int?</span> |  |
| 45 | `LOWLEVELCODES4`<span class="ty">int?</span> |  |
| 46 | `LOWLEVELCODES5`<span class="ty">int?</span> |  |
| 47 | `LOWLEVELCODES6`<span class="ty">int?</span> |  |
| 48 | `LOWLEVELCODES7`<span class="ty">int?</span> |  |
| 49 | `LOWLEVELCODES8`<span class="ty">int?</span> |  |
| 50 | `LOWLEVELCODES9`<span class="ty">int?</span> |  |
| 51 | `LOWLEVELCODES10`<span class="ty">int?</span> |  |
| 52 | `SPECODE2`<span class="ty">varchar(11)?</span> | Özel kod 2<span class="en">Special code 2</span> |
| 53 | `SPECODE3`<span class="ty">varchar(11)?</span> | Özel kod 3<span class="en">Special code 3</span> |
| 54 | `SPECODE4`<span class="ty">varchar(11)?</span> | Özel kod 4<span class="en">Special code 4</span> |
| 55 | `SPECODE5`<span class="ty">varchar(11)?</span> | Özel kod 5<span class="en">Special code 5</span> |
| 56 | `MULTIADDTAX`<span class="ty">smallint?</span> | Çoklu ek vergi<span class="en">Multiple additional taxes</span> |
| 57 | `GTIPCODE`<span class="ty">varchar(25)?</span> | GTİP kodu<span class="en">Customs tariff (GTIP) code</span> |
| 58 | `CPACODE`<span class="ty">varchar(25)?</span> | CPA kodu<span class="en">CPA code</span> |
| 59 | `PUBLICCOUNTRYREF`<span class="ty">int?</span> |  |
| 60 | `VEHICLERENT`<span class="ty">smallint?</span> |  |
| 61 | `VEHICLEEXP`<span class="ty">smallint?</span> |  |
| 62 | `OPPOSESRVREF`<span class="ty">int?</span> | Karşı hizmet kartı referansı<span class="en">Opposite service card reference</span> |
| 63 | `OPEX`<span class="ty">smallint?</span> |  |
| 64 | `UNITSERIALCODE`<span class="ty">varchar(25)?</span> |  |
| 65 | `TEXTINC`<span class="ty">smallint?</span> | Ek açıklama (metin) var<span class="en">Has attached text</span> |
| 66 | `TEXTINCENG`<span class="ty">smallint?</span> | İngilizce ek açıklama (metin) var<span class="en">Has attached english text</span> |
| 67 | `LOCALTYRATE`<span class="ty">float?</span> |  |
| 68 | `CLASSIFICATION_`<span class="ty">smallint?</span> |  |

## Kod değerleri

### CARDTYPE

*Hizmet kartı türü. Tüm modüllerin kodları: [Fiş türleri](../fis-turleri.md#srvcard-cardtype).*

<div class="codes" markdown>

| Kod | Anlamı |
|---:|---|
| 1 | Alınan hizmet<span class="en">Purchased service</span> |
| 2 | Verilen hizmet<span class="en">Sold service</span> |

</div>

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `PAYMENTREF` | [PAYPLANS](LG_XXX_PAYPLANS.md) | `LOGICALREF` |  |
| `UNITSETREF` | [UNITSETF](LG_XXX_UNITSETF.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_SRVCARD_I1 | evet | `LOGICALREF` |
| I021_SRVCARD_I2 | evet | `CARDTYPE`, `CODE` |
| I021_SRVCARD_I3 |  | `CARDTYPE`, `DEFINITION_` |
| I021_SRVCARD_I4 | evet | `CARDTYPE`, `ACTIVE`, `CODE` |
| I021_SRVCARD_I5 |  | `CARDTYPE`, `ACTIVE`, `DEFINITION_` |
| I021_SRVCARD_I6 |  | `UNITSETREF` |
| I021_SRVCARD_I7 |  | `ACTIVE`, `CARDTYPE` |
| I021_SRVCARD_I8 | evet | `LOWLEVELCODES1`, `LOWLEVELCODES2`, `LOWLEVELCODES3`, `LOWLEVELCODES4`, `LOWLEVELCODES5`, `LOWLEVELCODES6`, `LOWLEVELCODES7`, `LOGICALREF` |
