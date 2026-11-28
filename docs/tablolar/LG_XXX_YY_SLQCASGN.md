---
hide:
  - navigation
---

# SLQCASGN

<p class="lede">Seri/lot kalite kontrol hareketleri<span class="en">Serial/lot quality control transactions</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_SLQCASGN</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>25</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `ASGNTYPE`<span class="ty">smallint?</span> | Atama türü<span class="en">Assignment type</span> |
| 3 | `ITEMREF`<span class="ty">int?</span> | Malzeme kartı referansı<span class="en">Item card reference</span> |
| 4 | `FICHEREF`<span class="ty">int?</span> | Fiş referansı<span class="en">Voucher reference</span> |
| 5 | `STTRANSREF`<span class="ty">int?</span> | Malzeme hareketi referansı<span class="en">Item transaction reference</span> |
| 6 | `SLTRANSREF`<span class="ty">int?</span> | Lot / seri / stok yeri hareket referansı<span class="en">Lot / serial / location transaction reference</span> |
| 7 | `QCSETREF`<span class="ty">int?</span> | Kalite kontrol seti referansı<span class="en">Inspection set reference</span> |
| 8 | `QCCODEREF`<span class="ty">int?</span> | Kalite kontrol kodu<span class="en">Inspection code</span> |
| 9 | `QCVALREF`<span class="ty">int?</span> | Kalite kontrol değeri kodu<span class="en">Inspection value code</span> |
| 10 | `QCASGNLOGICREF`<span class="ty">int?</span> | Kalite kontrol ataması referansı<span class="en">Inspection assignment reference</span> |
| 11 | `QCREVNO`<span class="ty">int?</span> | Kalite kontrol ataması revizyon numarası<span class="en">Inspection assignment revision number</span> |
| 12 | `QTYPE`<span class="ty">smallint?</span> | Kalite kontrol tipi<span class="en">Inspection type</span> |
| 13 | `LINENR`<span class="ty">smallint?</span> | Satır numarası<span class="en">Line number</span> |
| 14 | `AMOUNT`<span class="ty">float?</span> | Miktar<span class="en">Quantity</span> |
| 15 | `QVALUE`<span class="ty">float?</span> | Kalite kontrol değeri<span class="en">Inspection value</span> |
| 16 | `CONFIRMED`<span class="ty">smallint?</span> | Kalite kontrol değeri uygunluğu<span class="en">Inspection value suitable</span> |
| 17 | `QDATE`<span class="ty">datetime?</span> | Kalite kontrol değeri giriş tarihi<span class="en">Inspection value entering date</span> |
| 18 | `CANCELLED`<span class="ty">smallint?</span> | İptal edildi<span class="en">Cancelled</span> |
| 19 | `LINEEXP`<span class="ty">varchar(201)?</span> | Satır açıklaması<span class="en">Line description</span> |
| 20 | `CONDCONAMOUNT`<span class="ty">float?</span> |  |
| 21 | `GUID`<span class="ty">varchar(37)?</span> | Kaydın genel benzersiz kimliği<span class="en">Globally unique record identifier</span> |
| 22 | `QTIME`<span class="ty">int?</span> | Kalite kontrol değeri giriş saati<span class="en">Quality control value entry time</span> |
| 23 | `CONDEXP`<span class="ty">varchar(251)?</span> |  |
| 24 | `NONCONAMOUNT`<span class="ty">float?</span> | Uygun olmayan miktar<span class="en">Nonconforming quantity</span> |
| 25 | `QCRESULT`<span class="ty">smallint?</span> | Kalite kontrol sonucu<span class="en">Quality control result</span> |

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `ITEMREF` | [ITEMS](LG_XXX_ITEMS.md) | `LOGICALREF` | ASGNTYPE=1 |
| `ITEMREF` | [OPERTION](LG_XXX_OPERTION.md) | `LOGICALREF` | ASGNTYPE=2 |
| `FICHEREF` | [STFICHE](LG_XXX_YY_STFICHE.md) | `LOGICALREF` | ASGNTYPE=1 |
| `FICHEREF` | [PRODORD](LG_XXX_PRODORD.md) | `LOGICALREF` | ASGNTYPE=2 |
| `STTRANSREF` | [STLINE](LG_XXX_YY_STLINE.md) | `LOGICALREF` | ASGNTYPE=1 |
| `STTRANSREF` | [DISPLINE](LG_XXX_DISPLINE.md) | `LOGICALREF` | ASGNTYPE=2 |
| `SLTRANSREF` | [SLTRANS](LG_XXX_YY_SLTRANS.md) | `LOGICALREF` |  |
| `QCSETREF` | [QCSET](LG_XXX_QCSET.md) | `LOGICALREF` |  |
| `QCVALREF` | [QCLVAL](LG_XXX_QCLVAL.md) | `LOGICALREF` |  |
| `QCASGNLOGICREF` | [QASGN](LG_XXX_QASGN.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_SLQCASGN_I1 | evet | `LOGICALREF` |
| I021_06_SLQCASGN_I2 |  | `ASGNTYPE`, `STTRANSREF`, `LINENR` |
| I021_06_SLQCASGN_I3 |  | `ASGNTYPE`, `SLTRANSREF`, `LINENR` |
