---
hide:
  - navigation
---

# ASCOND

<p class="lede">Alış/satış koşulları<span class="en">Purchase/sales conditions</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_ASCOND</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>16</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `USETYPE`<span class="ty">smallint?</span> | Satınalma / satış<span class="en">Purchase / sales</span> |
| 3 | `LINENO_`<span class="ty">smallint?</span> | Satır numarası<span class="en">Line number</span> |
| 4 | `CARDREF`<span class="ty">int?</span> | Kart referansı<span class="en">Card reference</span> |
| 5 | `LINETYPE`<span class="ty">smallint?</span> | Satır tipi<span class="en">Line type</span> |
| 6 | `ACTIVE`<span class="ty">smallint?</span> | Kullanım durumu<span class="en">Usage status</span> |
| 7 | `PRIORITY`<span class="ty">smallint?</span> | Öncelik<span class="en">Priority</span> |
| 8 | `BEGDATE`<span class="ty">datetime?</span> | Başlangıç tarihi<span class="en">Start date</span> |
| 9 | `ENDDATE`<span class="ty">datetime?</span> | Bitiş tarihi<span class="en">End date</span> |
| 10 | `STCODES`<span class="ty">varchar(101)?</span> | Malzeme kodu<span class="en">Item code</span> |
| 11 | `CICODES`<span class="ty">varchar(101)?</span> | Cari hesap kodu<span class="en">Account receivable / payable code</span> |
| 12 | `PAYCODES`<span class="ty">varchar(101)?</span> | Ödeme kodu<span class="en">Payment code</span> |
| 13 | `ITEMTYPE`<span class="ty">smallint?</span> | Malzeme kartı türü<span class="en">Item card type</span> |
| 14 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 15 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 16 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `LOGICALREF` | [PRCARDS](LG_XXX_PRCARDS.md) | `LOGICALREF` | LINETYPE = 3 |
| `CARDREF` | [DECARDS](LG_XXX_DECARDS.md) | `LOGICALREF` | LINETYPE = 1 |
| `CARDREF` | [DECARDS](LG_XXX_DECARDS.md) | `LOGICALREF` | LINETYPE = 2 |
| `STCODES` | [ITEMS](LG_XXX_ITEMS.md) | `CODE` |  |
| `CICODES` | [CLCARD](LG_XXX_CLCARD.md) | `CODE` |  |
| `PAYCODES` | [PAYPLANS](LG_XXX_PAYPLANS.md) | `CODE` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_ASCOND_I1 | evet | `LOGICALREF` |
| I021_ASCOND_I2 |  | `USETYPE`, `LINENO_` |
