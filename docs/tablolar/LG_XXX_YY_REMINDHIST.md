---
hide:
  - navigation
---

# REMINDHIST

<p class="lede">Ödeme hatırlatma geçmişi<span class="en">Payment reminder history</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_REMINDHIST</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>13</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `CLIENTREF`<span class="ty">int?</span> | Cari hesap referansı<span class="en">Accounts receivable / payable reference</span> |
| 3 | `SENTDATE`<span class="ty">datetime?</span> | İhtar gönderim tarihi<span class="en">Reminder sending date</span> |
| 4 | `REMLEVEL`<span class="ty">smallint?</span> | İhtar gönderim seviyesi<span class="en">Reminder sending level</span> |
| 5 | `DEBIT`<span class="ty">float?</span> | Cari hesap borç<span class="en">AR/AP debit</span> |
| 6 | `CREDIT`<span class="ty">float?</span> | Cari hesap alacak<span class="en">AR/AP credit</span> |
| 7 | `PAYTRANSDATE`<span class="ty">datetime?</span> | Ödeme hareket günü<span class="en">Payment transaction date</span> |
| 8 | `PAYTRANSTOTAL`<span class="ty">float?</span> | Ödeme hareket toplamı<span class="en">Payment transaction total</span> |
| 9 | `FICHEREF`<span class="ty">int?</span> | Malzeme fişleri referansı<span class="en">Item vouchers reference</span> |
| 10 | `PAYTRANSREF`<span class="ty">int?</span> | Ödeme / tahsilat hareket referansı<span class="en">Payment/Collection transaction reference</span> |
| 11 | `PAYPLANREF`<span class="ty">int?</span> | Ödeme planı referansı<span class="en">Payment plan reference</span> |
| 12 | `PAYTRCURR`<span class="ty">smallint?</span> | Ödeme hareketi döviz türü<span class="en">Payment transaction currency</span> |
| 13 | `CANCELLED`<span class="ty">smallint?</span> | İptal edildi<span class="en">Cancelled</span> |

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `CLIENTREF` | [CLCARD](LG_XXX_CLCARD.md) | `LOGICALREF` |  |
| `FICHEREF` | [STFICHE](LG_XXX_YY_STFICHE.md) | `LOGICALREF` |  |
| `PAYTRANSREF` | [PAYTRANS](LG_XXX_YY_PAYTRANS.md) | `LOGICALREF` |  |
| `PAYPLANREF` | [PAYPLANS](LG_XXX_PAYPLANS.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_REMINDHIST_I1 | evet | `LOGICALREF` |
| I021_06_REMINDHIST_I2 |  | `CLIENTREF` |
