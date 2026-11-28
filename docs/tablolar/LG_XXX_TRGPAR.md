---
hide:
  - navigation
---

# TRGPAR

<p class="lede">Risk kontrol parametreleri<span class="en">Risk control parameters</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_TRGPAR</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>38</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `RISKTYPE`<span class="ty">smallint?</span> | Risk toplamı (bakiye - irsaliye)<span class="en">Credit total (balance - dispatch / receipt)</span> |
| 3 | `RISKOVER`<span class="ty">smallint?</span> | Müşteri genel risk limiti aşıldığında uyar<span class="en">Action when general customer credit limit exceeded</span> |
| 4 | `ORDRISKOVER`<span class="ty">smallint?</span> | Müşteri siparişi risk limiti aşıldığında uyar<span class="en">Action when customer order credit limit exceeded</span> |
| 5 | `DESPRISKOVER`<span class="ty">smallint?</span> | Müşteri irsaliyesi risk limiti aşıldığında uyar<span class="en">Action when customer dispatche credit limit exceeded</span> |
| 6 | `USEREPRISK`<span class="ty">smallint?</span> | Risk izleme (yerel para birimi veya RD)<span class="en">Credit taracking is local or reporting currency</span> |
| 7 | `PRETURNEFFECTORDER`<span class="ty">smallint?</span> | Satınalma iadeleri siparişi etkilesin<span class="en">Purchase returns affect orders</span> |
| 8 | `SRETURNEFFECTORDER`<span class="ty">smallint?</span> | İade hareketi siparişi etkileyecek (satış)<span class="en">Return transactions will be effected order (sales &amp; distribution)</span> |
| 9 | `FIRMCALENDARTYPE`<span class="ty">smallint?</span> |  |
| 10 | `COLLRISKTYPE`<span class="ty">smallint?</span> |  |
| 11 | `COLLRISKOVER`<span class="ty">smallint?</span> |  |
| 12 | `ORDCOLLRISKOVER`<span class="ty">smallint?</span> |  |
| 13 | `DESPCOLLRISKOVER`<span class="ty">smallint?</span> |  |
| 14 | `USEREPCOLLRISK`<span class="ty">smallint?</span> |  |
| 15 | `FIRMREPCURR`<span class="ty">smallint?</span> | Firma raporlama dövizi<span class="en">Company reporting currency</span> |
| 16 | `RISKTYPES1`<span class="ty">smallint?</span> |  |
| 17 | `RISKTYPES2`<span class="ty">smallint?</span> |  |
| 18 | `RISKTYPES3`<span class="ty">smallint?</span> |  |
| 19 | `RISKTYPES4`<span class="ty">smallint?</span> |  |
| 20 | `RISKTYPES5`<span class="ty">smallint?</span> |  |
| 21 | `RISKTYPES6`<span class="ty">smallint?</span> |  |
| 22 | `RISKTYPES7`<span class="ty">smallint?</span> |  |
| 23 | `RISKTYPES8`<span class="ty">smallint?</span> |  |
| 24 | `RISKTYPES9`<span class="ty">smallint?</span> |  |
| 25 | `RISKTYPES10`<span class="ty">smallint?</span> |  |
| 26 | `RISKTYPES11`<span class="ty">smallint?</span> |  |
| 27 | `RISKTYPES12`<span class="ty">smallint?</span> |  |
| 28 | `RISKTYPES13`<span class="ty">smallint?</span> |  |
| 29 | `RISKTYPES14`<span class="ty">smallint?</span> |  |
| 30 | `RISKTYPES15`<span class="ty">smallint?</span> |  |
| 31 | `ACCRISKOVER`<span class="ty">smallint?</span> | Hesap riski limiti aşımında yapılacak işlem<span class="en">Action when account risk limit is exceeded</span> |
| 32 | `MYCSRISKOVER`<span class="ty">smallint?</span> | Kendi çek/senetlerimiz risk limiti aşıldığında yapılacak işlem<span class="en">Action when own cheques/notes risk limit is exceeded</span> |
| 33 | `CSTCSRISKOVER`<span class="ty">smallint?</span> |  |
| 34 | `RISKGRPCTRL`<span class="ty">smallint?</span> |  |
| 35 | `RISKCTRLTYPE`<span class="ty">smallint?</span> |  |
| 36 | `ORDRISKOVERSUGG`<span class="ty">smallint?</span> | Öneri siparişler risk limiti aşıldığında yapılacak işlem<span class="en">Action when suggested orders risk limit is exceeded</span> |
| 37 | `CSTCSCIRORISKOVER`<span class="ty">smallint?</span> |  |
| 38 | `DESPRISKOVERSUGG`<span class="ty">smallint?</span> |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_TRGPAR_I1 | evet | `LOGICALREF` |
