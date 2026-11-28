---
hide:
  - navigation
---

# CLINTEL

<p class="lede">Cari hesap ek açıklamaları<span class="en">Account additional notes</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_CLINTEL</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>4</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `CLIENTREF`<span class="ty">int?</span> | Cari hesap referansı<span class="en">Accounts receivable / payable reference</span> |
| 3 | `LINENUM`<span class="ty">smallint?</span> | Satır numarası<span class="en">Line number</span> |
| 4 | `INTELLINE`<span class="ty">varchar(51)?</span> | İstihbarat bilgileri satırı<span class="en">Additional notes line</span> |

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `CLIENTREF` | [CLCARD](LG_XXX_CLCARD.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_CLINTEL_I1 | evet | `LOGICALREF` |
| I021_CLINTEL_I2 | evet | `CLIENTREF`, `LINENUM` |
