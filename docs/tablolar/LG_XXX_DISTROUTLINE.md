---
hide:
  - navigation
---

# DISTROUTLINE

<p class="lede">Dağıtım rotası satırları<span class="en">Distribution route lines</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_DISTROUTLINE</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>12</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `DISTROUTREF`<span class="ty">int?</span> | Dağıtım rotası referansı<span class="en">Distribution route reference</span> |
| 3 | `LINENR`<span class="ty">smallint?</span> | Satır numarası<span class="en">Line number</span> |
| 4 | `SALESMANREF`<span class="ty">int?</span> | Satış elemanı referansı<span class="en">Salesperson reference</span> |
| 5 | `BCOUNTRYCODE`<span class="ty">varchar(13)?</span> | Başlangıç ülke kodu<span class="en">Start country code</span> |
| 6 | `BCITYCODE`<span class="ty">varchar(13)?</span> | Başlangıç şehir kodu<span class="en">Start city code</span> |
| 7 | `BTOWNCODE`<span class="ty">varchar(13)?</span> | Başlangıç ilçe kodu<span class="en">Start town code</span> |
| 8 | `BDISTRICTCODE`<span class="ty">varchar(13)?</span> | Başlangıç semt kodu<span class="en">Start district code</span> |
| 9 | `ECOUNTRYCODE`<span class="ty">varchar(13)?</span> | Bitiş ülke kodu<span class="en">End country code</span> |
| 10 | `ECITYCODE`<span class="ty">varchar(13)?</span> | Bitiş şehir kodu<span class="en">End city code</span> |
| 11 | `ETOWNCODE`<span class="ty">varchar(13)?</span> | Bitiş ilçe kodu<span class="en">End town code</span> |
| 12 | `EDISTRICTCODE`<span class="ty">varchar(13)?</span> | Bitiş semt kodu<span class="en">End district code</span> |

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `DISTROUTREF` | [DISTROUTING](LG_XXX_DISTROUTING.md) | `LOGICALREF` |  |
| `SALESMANREF` | L_SLSMAN | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_DISTROUTLINE_I1 | evet | `LOGICALREF` |
| I021_DISTROUTLINE_I2 |  | `DISTROUTREF` |
| I021_DISTROUTLINE_I3 |  | `DISTROUTREF`, `LINENR` |
