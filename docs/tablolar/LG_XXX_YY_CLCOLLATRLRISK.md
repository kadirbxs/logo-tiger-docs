---
hide:
  - navigation
---

# CLCOLLATRLRISK

<p class="lede">Cari hesap teminat risk bilgileri<span class="en">Account collateral risk information</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_CLCOLLATRLRISK</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>28</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `CLCARDREF`<span class="ty">int?</span> | Cari hesap referansı<span class="en">Account reference</span> |
| 3 | `RISKTYPE`<span class="ty">smallint?</span> |  |
| 4 | `RISKOVER`<span class="ty">smallint?</span> |  |
| 5 | `ORDRISKOVER`<span class="ty">smallint?</span> | Sipariş risk limiti aşıldığında yapılacak işlem<span class="en">Action when order risk limit is exceeded</span> |
| 6 | `DESPRISKOVER`<span class="ty">smallint?</span> |  |
| 7 | `USEREPRISK`<span class="ty">smallint?</span> |  |
| 8 | `PCOLLATRLTOTAL`<span class="ty">float?</span> |  |
| 9 | `REPPCOLLATRLTOTAL`<span class="ty">float?</span> |  |
| 10 | `SCOLLATRLTOTAL`<span class="ty">float?</span> |  |
| 11 | `REPSCOLLATRLTOTAL`<span class="ty">float?</span> |  |
| 12 | `RISKTOTAL`<span class="ty">float?</span> | Risk toplamı<span class="en">Credit total</span> |
| 13 | `REPRISKTOTAL`<span class="ty">float?</span> | Risk toplamı (raporlama dövizi)<span class="en">Credit total (reporting currency)</span> |
| 14 | `DESPRISKTOTAL`<span class="ty">float?</span> | İrsaliye risk toplamı<span class="en">Dispatch risk total</span> |
| 15 | `REPDESPRISKTOTAL`<span class="ty">float?</span> | İrsaliye risk toplamı (raporlama dövizi)<span class="en">Dispatch credit total (reporting currency)</span> |
| 16 | `RISKLIMIT`<span class="ty">float?</span> | Risk limiti<span class="en">Credit limit</span> |
| 17 | `REPRISKLIMIT`<span class="ty">float?</span> | Risk limiti (raporlama dövizi)<span class="en">Credit limit (reporting currency)</span> |
| 18 | `RISKBALANCED`<span class="ty">float?</span> |  |
| 19 | `REPRISKBALANCED`<span class="ty">float?</span> |  |
| 20 | `ORDRISKTOTAL`<span class="ty">float?</span> | Sipariş risk toplamı<span class="en">Order risk total</span> |
| 21 | `REPORDRISKTOTAL`<span class="ty">float?</span> | Sipariş risk toplamı (raporlama dövizi)<span class="en">Order credit total (reporting currency)</span> |
| 22 | `ORDRISKTOTALSUGG`<span class="ty">float?</span> | Öneri siparişler risk toplamı<span class="en">Suggested orders risk total</span> |
| 23 | `REPORDRISKTOTALSUGG`<span class="ty">float?</span> | Sipariş risk toplamı (öneri, raporlama dövizi)<span class="en">Order credit total (suggestion, reporting currency)</span> |
| 24 | `RISKFACTOR`<span class="ty">float?</span> | Risk faktörü<span class="en">Risk factor</span> |
| 25 | `SEPARATECSRISKTOTAL`<span class="ty">smallint?</span> |  |
| 26 | `CSRISKOVER`<span class="ty">smallint?</span> |  |
| 27 | `CSRISKTOTAL`<span class="ty">float?</span> |  |
| 28 | `REPCSRISKTOTAL`<span class="ty">float?</span> | Çek/senet risk toplamı (raporlama dövizi)<span class="en">Check/note credit total (reporting currency)</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_CLCOLLATRLRISK_I1 | evet | `LOGICALREF` |
| I021_06_CLCOLLATRLRISK_I2 | evet | `CLCARDREF` |
