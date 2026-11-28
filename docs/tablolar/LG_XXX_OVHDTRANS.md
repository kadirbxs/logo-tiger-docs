---
hide:
  - navigation
---

# OVHDTRANS

<p class="lede">Üretim genel gider hareketleri<span class="en">Production overhead transactions</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_OVHDTRANS</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>16</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `PRODORDREF`<span class="ty">int?</span> | Üretim emri referansı<span class="en">Production order reference</span> |
| 3 | `WORKORDREF`<span class="ty">int?</span> | İş emri referansı<span class="en">Work order reference</span> |
| 4 | `OVHDCLNREF`<span class="ty">int?</span> | Genel gider - malzeme satırı referansı<span class="en">Overhead item line reference</span> |
| 5 | `OPACTIVITYREF`<span class="ty">int?</span> | Operasyon ihtiyacı faaliyeti referansı<span class="en">Operation requirement activity reference</span> |
| 6 | `ACCOUNTED`<span class="ty">smallint?</span> | Muhasebeleştirildi<span class="en">Posted to accounting</span> |
| 7 | `ACTIVITY`<span class="ty">smallint?</span> | Aktivite<span class="en">Activity</span> |
| 8 | `TRANTYPE`<span class="ty">smallint?</span> | Tür<span class="en">Type</span> |
| 9 | `TRANBEGDATE`<span class="ty">datetime?</span> | Hareket başlangıç tarihi<span class="en">Transaction begin date</span> |
| 10 | `TRANENDDATE`<span class="ty">datetime?</span> | Hareket bitiş tarihi<span class="en">Transaction end date</span> |
| 11 | `AMOUNT`<span class="ty">float?</span> |  |
| 12 | `UNITCOST`<span class="ty">float?</span> | Birim maliyeti<span class="en">Unit cost</span> |
| 13 | `TOTAL`<span class="ty">float?</span> | Toplam<span class="en">Total</span> |
| 14 | `RDTOTAL`<span class="ty">float?</span> | Raporlama dövizi - toplam<span class="en">Reporting currency - total</span> |
| 15 | `CREATEDBYACT`<span class="ty">smallint?</span> | Oluşturan<span class="en">Created by actual</span> |
| 16 | `TYP`<span class="ty">smallint?</span> |  |

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `PRODORDREF` | [PRODORD](LG_XXX_PRODORD.md) | `LOGICALREF` |  |
| `WORKORDREF` | [DISPLINE](LG_XXX_DISPLINE.md) | `LOGICALREF` |  |
| `OVHDCLNREF` | [OVRHDCENTERLN](LG_XXX_OVRHDCENTERLN.md) | `LOGICALREF` |  |
| `OPACTIVITYREF` | [OPREQACTIVITY](LG_XXX_OPREQACTIVITY.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_OVHDTRANS_I1 | evet | `LOGICALREF` |
| I021_OVHDTRANS_I2 |  | `OVHDCLNREF` |
| I021_OVHDTRANS_I3 |  | `PRODORDREF`, `TRANTYPE` |
| I021_OVHDTRANS_I4 |  | `WORKORDREF`, `TRANTYPE` |
