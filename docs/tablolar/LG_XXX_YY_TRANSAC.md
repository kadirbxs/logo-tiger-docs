---
hide:
  - navigation
---

# TRANSAC

<p class="lede">Firma dönem bilgileri<span class="en">Company period information</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_TRANSAC</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>28</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `APPRDATES1`<span class="ty">datetime?</span> | Onay tarihi<span class="en">Approval date</span> |
| 3 | `APPRDATES2`<span class="ty">datetime?</span> | Onay tarihi<span class="en">Approval date</span> |
| 4 | `APPRDATES3`<span class="ty">datetime?</span> | Onay tarihi<span class="en">Approval date</span> |
| 5 | `APPRDATES4`<span class="ty">datetime?</span> | Onay tarihi<span class="en">Approval date</span> |
| 6 | `APPRDATES5`<span class="ty">datetime?</span> | Onay tarihi<span class="en">Approval date</span> |
| 7 | `APPRDATES6`<span class="ty">datetime?</span> | Onay tarihi<span class="en">Approval date</span> |
| 8 | `APPRDATES7`<span class="ty">datetime?</span> | Onay tarihi<span class="en">Approval date</span> |
| 9 | `APPRDATES8`<span class="ty">datetime?</span> | Onay tarihi<span class="en">Approval date</span> |
| 10 | `APPRDATES9`<span class="ty">datetime?</span> | Onay tarihi<span class="en">Approval date</span> |
| 11 | `APPRDATES10`<span class="ty">datetime?</span> | Onay tarihi<span class="en">Approval date</span> |
| 12 | `APPRDATES11`<span class="ty">datetime?</span> | Onay tarihi<span class="en">Approval date</span> |
| 13 | `APPRDATES12`<span class="ty">datetime?</span> | Onay tarihi<span class="en">Approval date</span> |
| 14 | `APPRDATES13`<span class="ty">datetime?</span> | Onay tarihi<span class="en">Approval date</span> |
| 15 | `APPRDATES14`<span class="ty">datetime?</span> | Onay tarihi<span class="en">Approval date</span> |
| 16 | `APPRDATES15`<span class="ty">datetime?</span> | Onay tarihi<span class="en">Approval date</span> |
| 17 | `APPRDATES16`<span class="ty">datetime?</span> | Onay tarihi<span class="en">Approval date</span> |
| 18 | `APPRDATES17`<span class="ty">datetime?</span> | Onay tarihi<span class="en">Approval date</span> |
| 19 | `APPRDATES18`<span class="ty">datetime?</span> | Onay tarihi<span class="en">Approval date</span> |
| 20 | `APPRDATES19`<span class="ty">datetime?</span> | Onay tarihi 19<span class="en">Approval date 19</span> |
| 21 | `APPRDATES20`<span class="ty">datetime?</span> | Onay tarihi<span class="en">Approval date</span> |
| 22 | `LASTJNDATE`<span class="ty">datetime?</span> | Son yevmiye tarihi<span class="en">Last journal date</span> |
| 23 | `LASTJNUMBER`<span class="ty">int?</span> | Son yevmiye no<span class="en">Last journal number</span> |
| 24 | `PERIODNR`<span class="ty">smallint?</span> | Periyot numarası<span class="en">Period number</span> |
| 25 | `PERIODBEGDATE`<span class="ty">datetime?</span> | Periyot başlama tarihi<span class="en">Period start date</span> |
| 26 | `PERIODENDDATE`<span class="ty">datetime?</span> | Periyot kapanış tarihi<span class="en">Period end date</span> |
| 27 | `LASTANDATE`<span class="ty">int?</span> |  |
| 28 | `LASTANUMBER`<span class="ty">int?</span> |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_TRANSAC_I1 | evet | `LOGICALREF` |
