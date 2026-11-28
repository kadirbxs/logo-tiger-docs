---
hide:
  - navigation
---

# ACTOVRHDDIST

<p class="lede">Gerçekleşen genel gider dağıtımları<span class="en">Actual overhead distributions</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_ACTOVRHDDIST</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>16</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `EXPCENTERREF`<span class="ty">int?</span> | Masraf merkezi referansı<span class="en">Cost center reference</span> |
| 3 | `ACCOUNTREF`<span class="ty">int?</span> | Muhasebe hesabı referansı<span class="en">GL account reference</span> |
| 4 | `OVHDCLNREF`<span class="ty">int?</span> | Genel gider - malzeme satırı referansı<span class="en">Overhead item line reference</span> |
| 5 | `LINETYPE`<span class="ty">smallint?</span> | Satır türü<span class="en">Line type</span> |
| 6 | `PARENTREF`<span class="ty">int?</span> | Üst satır referansı<span class="en">Parent line reference</span> |
| 7 | `TOTAL`<span class="ty">float?</span> | Toplam<span class="en">Total</span> |
| 8 | `RDTOTAL`<span class="ty">float?</span> | Raporlama dövizi - toplam<span class="en">Reporting currency - total</span> |
| 9 | `REALCAPACITY`<span class="ty">float?</span> | Gerçek kapasite<span class="en">Actual capacity</span> |
| 10 | `ACTUNITCOST`<span class="ty">float?</span> | Gerçekleşen birim maliyeti<span class="en">Actual unit cost</span> |
| 11 | `POSTEDPRDREF`<span class="ty">int?</span> | Yükleme periyodu referansı<span class="en">Loading period reference</span> |
| 12 | `LOADRATE`<span class="ty">float?</span> | Yükleme oranı<span class="en">Loading rate</span> |
| 13 | `ACCOUNTED`<span class="ty">smallint?</span> | Muhasebeleştirildi<span class="en">Posted to accounting</span> |
| 14 | `TYP`<span class="ty">smallint?</span> |  |
| 15 | `EXPCENTERSPECODE`<span class="ty">varchar(11)?</span> | Masraf merkezi özel kodu<span class="en">Cost center special code</span> |
| 16 | `EXPBRANCH`<span class="ty">smallint?</span> |  |

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `EXPCENTERREF` | [EMCENTER](LG_XXX_EMCENTER.md) | `LOGICALREF` |  |
| `ACCOUNTREF` | [EMUHACC](LG_XXX_EMUHACC.md) | `LOGICALREF` |  |
| `OVHDCLNREF` | [OVRHDCENTERLN](LG_XXX_OVRHDCENTERLN.md) | `LOGICALREF` |  |
| `PARENTREF` | [ACTOVRHDDIST](LG_XXX_ACTOVRHDDIST.md) | `LOGICALREF` |  |
| `POSTEDPRDREF` | [STDCOSTPERIOD](LG_XXX_STDCOSTPERIOD.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_ACTOVRHDDIST_I1 | evet | `LOGICALREF` |
| I021_ACTOVRHDDIST_I2 |  | `OVHDCLNREF`, `ACCOUNTREF` |
| I021_ACTOVRHDDIST_I3 |  | `PARENTREF` |
