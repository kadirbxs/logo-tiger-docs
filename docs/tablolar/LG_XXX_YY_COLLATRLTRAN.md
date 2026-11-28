---
hide:
  - navigation
---

# COLLATRLTRAN

<p class="lede">Teminat hareketleri<span class="en">Collateral transactions</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_COLLATRLTRAN</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>21</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `DATE_`<span class="ty">datetime?</span> | Tarih<span class="en">Date</span> |
| 3 | `COLLCARDREF`<span class="ty">int?</span> | Teminat kartı referansı<span class="en">Collateral card reference</span> |
| 4 | `COLLROLLREF`<span class="ty">int?</span> | Teminat bordrosu referansı<span class="en">Collateral slip reference</span> |
| 5 | `TRCODE`<span class="ty">smallint?</span> |  |
| 6 | `PROCTYPE`<span class="ty">smallint?</span> |  |
| 7 | `ACCOUNTED`<span class="ty">smallint?</span> | Muhasebeleştirildi<span class="en">Posted to accounting</span> |
| 8 | `STATUS`<span class="ty">smallint?</span> | Durum<span class="en">Status</span> |
| 9 | `CLCARDREF`<span class="ty">int?</span> | Cari hesap referansı<span class="en">Account reference</span> |
| 10 | `BANKREF`<span class="ty">int?</span> | Banka referansı<span class="en">Bank reference</span> |
| 11 | `STATNO`<span class="ty">smallint?</span> | Statü numarası<span class="en">Status number</span> |
| 12 | `LINENO_`<span class="ty">smallint?</span> | Satır numarası<span class="en">Line number</span> |
| 13 | `ACCREF`<span class="ty">int?</span> | Muhasebe hesabı referansı<span class="en">GL account reference</span> |
| 14 | `COSTREF`<span class="ty">int?</span> | Masraf merkezi referansı<span class="en">Cost center reference</span> |
| 15 | `CRSACCREF`<span class="ty">int?</span> |  |
| 16 | `CRSCOSTREF`<span class="ty">int?</span> |  |
| 17 | `CANCELLED`<span class="ty">smallint?</span> | İptal edildi<span class="en">Cancelled</span> |
| 18 | `LINEEXCTYP`<span class="ty">smallint?</span> |  |
| 19 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 20 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 21 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_COLLATRLTRAN_I1 | evet | `LOGICALREF` |
| I021_06_COLLATRLTRAN_I2 |  | `COLLCARDREF`, `STATNO` |
| I021_06_COLLATRLTRAN_I3 |  | `COLLROLLREF`, `LINENO_` |
| I021_06_COLLATRLTRAN_I4 |  | `DATE_` |
