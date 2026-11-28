---
hide:
  - navigation
---

# FCACCREF

<p class="lede">P. Orders GL Acc. Connections</p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_FCACCREF</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>9</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `FICHEREF`<span class="ty">int?</span> | Fiş referansı<span class="en">Voucher reference</span> |
| 3 | `TYP`<span class="ty">smallint?</span> | Genel muh. bağlantı türü<span class="en">GL account connection type</span> |
| 4 | `WSREF`<span class="ty">int?</span> | İş istasyonu referansı<span class="en">Workstation reference</span> |
| 5 | `ACCOUNTREF`<span class="ty">int?</span> | Muhasebe hesabı referansı<span class="en">GL account reference</span> |
| 6 | `CENTERREF`<span class="ty">int?</span> | Masraf merkezi referansı<span class="en">Cost center reference</span> |
| 7 | `OVHDREF`<span class="ty">int?</span> | Genel gider (çıkış) kart referansı<span class="en">Overhead (outgoing) card reference</span> |
| 8 | `STREF`<span class="ty">int?</span> | Malzeme referansı<span class="en">Item reference</span> |
| 9 | `OVHDTRANTYP`<span class="ty">smallint?</span> | Genel gider hareket türü<span class="en">Overhead transaction type</span> |

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `FICHEREF` | [STFICHE](LG_XXX_YY_STFICHE.md) | `LOGICALREF` |  |
| `WSREF` | [WORKSTAT](LG_XXX_WORKSTAT.md) | `LOGICALREF` |  |
| `ACCOUNTREF` | [EMUHACC](LG_XXX_EMUHACC.md) | `LOGICALREF` |  |
| `CENTERREF` | [EMCENTER](LG_XXX_EMCENTER.md) | `LOGICALREF` |  |
| `OVHDREF` | [OVERHEADS](LG_XXX_OVERHEADS.md) | `LOGICALREF` |  |
| `STREF` | [ITEMS](LG_XXX_ITEMS.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_FCACCREF_I1 | evet | `LOGICALREF` |
| I021_06_FCACCREF_I2 |  | `FICHEREF` |
