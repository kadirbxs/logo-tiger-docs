---
hide:
  - navigation
---

# GLASSGN

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_GLASSGN</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>9</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `MODULENR`<span class="ty">smallint?</span> | Modül numarası<span class="en">Module number</span> |
| 3 | `TRANTYPE`<span class="ty">smallint?</span> | Hareket türü<span class="en">Transaction type</span> |
| 4 | `TRANREF`<span class="ty">int?</span> | Malzeme fişleri referansı<span class="en">Item vouchers reference</span> |
| 5 | `ACCREF`<span class="ty">int?</span> | Muhasebe hesabı referansı<span class="en">GL account reference</span> |
| 6 | `CCENTERREF`<span class="ty">int?</span> | Masraf merkezi referansı<span class="en">Cost center reference</span> |
| 7 | `PROJECTREF`<span class="ty">int?</span> | Proje referansı<span class="en">Project reference</span> |
| 8 | `ACCDISTTEMPREF`<span class="ty">int?</span> | Hesap dağıtım şablonu referansı<span class="en">Account distribution template reference</span> |
| 9 | `EXPLAIN`<span class="ty">varchar(51)?</span> | Mahsup fişi satır açıklaması<span class="en">Journal slip line explanation</span> |

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `TRANREF` | [STFICHE](LG_XXX_YY_STFICHE.md) | `LOGICALREF` | ModuleNr=25 |
| `ACCREF` | [EMUHACC](LG_XXX_EMUHACC.md) | `LOGICALREF` |  |
| `CCENTERREF` | [EMCENTER](LG_XXX_EMCENTER.md) | `LOGICALREF` |  |
| `PROJECTREF` | [PROJECT](LG_XXX_PROJECT.md) | `LOGICALREF` |  |
| `ACCDISTTEMPREF` | [ACCDISTTEMP](LG_XXX_ACCDISTTEMP.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_GLASSGN_I1 | evet | `LOGICALREF` |
| I021_GLASSGN_I2 |  | `MODULENR`, `TRANTYPE`, `TRANREF` |
| I021_GLASSGN_I3 |  | `MODULENR`, `TRANREF`, `TRANTYPE` |
