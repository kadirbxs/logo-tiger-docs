---
hide:
  - navigation
---

# STDUNITCOST

<p class="lede">Standart birim maliyetler<span class="en">Standard unit costs</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_STDUNITCOST</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>15</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `CARDTYPE`<span class="ty">smallint?</span> | Kart türü<span class="en">Card type</span> |
| 3 | `CARDREF`<span class="ty">int?</span> | Kart referansı<span class="en">Card reference</span> |
| 4 | `PERIODREF`<span class="ty">int?</span> | Periyot referansı<span class="en">Period reference</span> |
| 5 | `FACTORYNR`<span class="ty">smallint?</span> | Fabrika numarası<span class="en">Factory number</span> |
| 6 | `UNITCOST`<span class="ty">float?</span> | Birim maliyeti<span class="en">Unit cost</span> |
| 7 | `REPUNITCOST`<span class="ty">float?</span> | RD birim maliyeti<span class="en">Reporting currency unit cost</span> |
| 8 | `TRUNITCOST`<span class="ty">float?</span> | İD birim maliyeti<span class="en">Transaction currency unit cost</span> |
| 9 | `TRCURR`<span class="ty">smallint?</span> | İşlem dövizi türü<span class="en">Transaction currency</span> |
| 10 | `TRRATE`<span class="ty">float?</span> | İşlem dövizi kuru<span class="en">Transaction currency rate</span> |
| 11 | `REPORTRATE`<span class="ty">float?</span> | Raporlama dövizi kuru<span class="en">Reporting currency rate</span> |
| 12 | `LINENO_`<span class="ty">int?</span> | Satır numarası<span class="en">Line number</span> |
| 13 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 14 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 15 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `CARDREF` | [ITEMS](LG_XXX_ITEMS.md) | `LOGICALREF` | CARDTYPE = 1 |
| `CARDREF` | [WORKSTAT](LG_XXX_WORKSTAT.md) | `LOGICALREF` | CARDTYPE = 2 |
| `CARDREF` | [EMPLOYEE](LG_XXX_EMPLOYEE.md) | `LOGICALREF` | CARDTYPE = 3 |
| `PERIODREF` | [STDCOSTPERIOD](LG_XXX_STDCOSTPERIOD.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_STDUNITCOST_I1 | evet | `LOGICALREF` |
| I021_STDUNITCOST_I2 | evet | `CARDTYPE`, `CARDREF`, `PERIODREF`, `FACTORYNR` |
| I021_STDUNITCOST_I3 |  | `PERIODREF` |
