---
hide:
  - navigation
---

# SLSCLREL

<p class="lede">Satış elemanı - cari hesap ilişkileri<span class="en">Salesperson to account relations</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_SLSCLREL</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>12</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `SALESMANREF`<span class="ty">int?</span> | Satış elemanı referansı<span class="en">Salesperson reference</span> |
| 3 | `LINENO_`<span class="ty">smallint?</span> | Satır numarası<span class="en">Line number</span> |
| 4 | `CLIENTREF`<span class="ty">int?</span> | Cari hesap referansı<span class="en">Account receivable / payable reference</span> |
| 5 | `BEGDATE`<span class="ty">datetime?</span> | Ziyaret başlangıç tarihi<span class="en">Visit start date</span> |
| 6 | `VISITDAY`<span class="ty">smallint?</span> | Ziyaret günü<span class="en">Visit day</span> |
| 7 | `VISITPERIOD`<span class="ty">varchar(51)?</span> | Ziyaret periyodu<span class="en">Visit period</span> |
| 8 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 9 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 10 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 11 | `SHIPREF`<span class="ty">int?</span> |  |
| 12 | `CLLINENO_`<span class="ty">smallint?</span> |  |

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `LOGICALREF` | L_SLSMAN | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_SLSCLREL_I1 | evet | `LOGICALREF` |
| I021_SLSCLREL_I2 |  | `SALESMANREF`, `CLIENTREF` |
| I021_SLSCLREL_I3 |  | `CLIENTREF`, `SALESMANREF` |
| I021_SLSCLREL_I4 |  | `SALESMANREF`, `LINENO_` |
| I021_SLSCLREL_I5 |  | `CLIENTREF`, `CLLINENO_` |
