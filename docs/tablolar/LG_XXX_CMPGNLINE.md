---
hide:
  - navigation
---

# CMPGNLINE

<p class="lede">Kampanya satırları<span class="en">Campaign lines</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_CMPGNLINE</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>17</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `CAMPCARDREF`<span class="ty">int?</span> | Kampanya kartı referansı<span class="en">Campaign card reference</span> |
| 3 | `LINENR`<span class="ty">smallint?</span> | Satır numarası<span class="en">Line number</span> |
| 4 | `LINETYPE`<span class="ty">smallint?</span> | Satır tipi<span class="en">Line type</span> |
| 5 | `APPLYTYPE`<span class="ty">smallint?</span> | Uygulama türü<span class="en">Application type</span> |
| 6 | `CONDITEMCODE`<span class="ty">varchar(25)?</span> | Koşul malzeme kodu<span class="en">Condition item code</span> |
| 7 | `CONDITION`<span class="ty">varchar(251)?</span> | Koşul<span class="en">Condition</span> |
| 8 | `FORMULA`<span class="ty">varchar(251)?</span> | Formül<span class="en">Formula</span> |
| 9 | `ITEMREF`<span class="ty">int?</span> | Malzeme kartı referansı<span class="en">Item card reference</span> |
| 10 | `USREF`<span class="ty">int?</span> | Birim seti referansı<span class="en">Unit set reference</span> |
| 11 | `UOMREF`<span class="ty">int?</span> | Birim referansı<span class="en">Unit reference</span> |
| 12 | `PROMISCLASS`<span class="ty">smallint?</span> | Malzeme sınıfı<span class="en">Is material class</span> |
| 13 | `LINEEXP`<span class="ty">varchar(31)?</span> | Satır açıklaması<span class="en">Line description</span> |
| 14 | `ACCOUNTREF`<span class="ty">int?</span> | Muhasebe hesabı referansı<span class="en">GL account reference</span> |
| 15 | `CENTERREF`<span class="ty">int?</span> | Masraf merkezi referansı<span class="en">Cost center reference</span> |
| 16 | `VARIANTREF`<span class="ty">int?</span> | Varyant referansı<span class="en">Variant reference</span> |
| 17 | `PAYDEFREF`<span class="ty">int?</span> | Ödeme planı referansı<span class="en">Payment plan reference</span> |

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `CAMPCARDREF` | [CAMPAIGN](LG_XXX_CAMPAIGN.md) | `LOGICALREF` |  |
| `USREF` | [UNITSETF](LG_XXX_UNITSETF.md) | `LOGICALREF` |  |
| `UOMREF` | [UNITSETL](LG_XXX_UNITSETL.md) | `LOGICALREF` |  |
| `ACCOUNTREF` | [EMUHACC](LG_XXX_EMUHACC.md) | `LOGICALREF` |  |
| `CENTERREF` | [EMCENTER](LG_XXX_EMCENTER.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_CMPGNLINE_I1 | evet | `LOGICALREF` |
| I021_CMPGNLINE_I2 |  | `CAMPCARDREF`, `LINENR` |
