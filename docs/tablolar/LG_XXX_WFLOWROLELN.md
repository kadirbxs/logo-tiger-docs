---
hide:
  - navigation
---

# WFLOWROLELN

<p class="lede">İş akış rolü kullanıcı satırları<span class="en">Workflow role user lines</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_WFLOWROLELN</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>5</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `LINENR`<span class="ty">smallint?</span> | Satır numarası<span class="en">Line number</span> |
| 3 | `WFROLEREF`<span class="ty">int?</span> | İş akışı rolü referansı<span class="en">Workflow role reference</span> |
| 4 | `WFUSERNR`<span class="ty">smallint?</span> | Kullanıcı numarası<span class="en">User number</span> |
| 5 | `WFGRPNR`<span class="ty">smallint?</span> |  |

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `WFROLEREF` | [WFLOWROLE](LG_XXX_WFLOWROLE.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_WFLOWROLELN_I1 | evet | `LOGICALREF` |
| I021_WFLOWROLELN_I2 |  | `WFROLEREF` |
