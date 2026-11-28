---
hide:
  - navigation
---

# FAYEAR

<p class="lede">Sabit kıymet yıllık kayıtları<span class="en">Fixed asset annual records</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_FAYEAR</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>80</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `TABLETY`<span class="ty">smallint?</span> | Tablo türü<span class="en">Table type</span> |
| 3 | `FREGREF`<span class="ty">int?</span> | Sabit kıymet kaydı referansı<span class="en">Fixed asset record reference</span> |
| 4 | `YEAR_`<span class="ty">smallint?</span> | Yıl<span class="en">Year</span> |
| 5 | `DRATE`<span class="ty">float?</span> | Amortisman oranı<span class="en">Depreciation rate</span> |
| 6 | `REVRATE`<span class="ty">float?</span> | Yeniden değerleme oranı<span class="en">Revaluation rate</span> |
| 7 | `DTYPE`<span class="ty">smallint?</span> | Amortisman türü<span class="en">Depreciation type</span> |
| 8 | `QUANOUT`<span class="ty">float?</span> | İndirilen miktar<span class="en">Decreased quantity</span> |
| 9 | `LOCFIGS_COSTOP`<span class="ty">float?</span> |  |
| 10 | `LOCFIGS_EXPUSUAL`<span class="ty">float?</span> | Değerlemeye tabi giderler (yerel para birimi için)<span class="en">Expenses revaluated for local currency</span> |
| 11 | `LOCFIGS_EXPOUTREV`<span class="ty">float?</span> | Değerleme harici giderler (yerel para birimi için)<span class="en">Expenses not revaluated for local currency</span> |
| 12 | `LOCFIGS_CUMEXPOR`<span class="ty">float?</span> | Değerleme harici giderler (yerel para birimi için)<span class="en">Accumulated expenses not revaluated for local currency</span> |
| 13 | `LOCFIGS_AMOUNTOUT`<span class="ty">float?</span> | İndirilen değer (yerel para birimi için)<span class="en">Decreased value for local currency</span> |
| 14 | `LOCFIGS_AMOUNTOUTR`<span class="ty">float?</span> | Değerleme harici indirilen tutar (yerel para birimi için)<span class="en">Decreased amount not revaluated for local currency</span> |
| 15 | `LOCFIGS_BOOKVALOP`<span class="ty">float?</span> | Değerleme öncesi sabit kıymet değeri (yerel para birimi için)<span class="en">Fixed asset value before revaluation for local currency</span> |
| 16 | `LOCFIGS_ACCDEPROP`<span class="ty">float?</span> | Değerleme öncesi birikmiş amortisman (yerel para birimi için)<span class="en">Accumulated depreciation before revaluation for local currency</span> |
| 17 | `LOCFIGS_ACCDPOUT`<span class="ty">float?</span> | Birikmiş amortismandan düşülecek tutar (yerel para birimi için)<span class="en">Amount that will be decreased from accumulated depreciation for local currency</span> |
| 18 | `LOCFIGS_BOOKVALRV`<span class="ty">float?</span> | Değerleme sonrası sabit kıymet değeri (yerel para birimi için)<span class="en">Fixed asset value after revaluation for local currency</span> |
| 19 | `LOCFIGS_ACCDEPRRV`<span class="ty">float?</span> | Değerleme sonrası birikmiş amortisman (yerel para birimi için)<span class="en">Accumulated depreciation after revaluation for local currency</span> |
| 20 | `LOCFIGS_DEPRANN`<span class="ty">float?</span> | Yıllık amortisman tutarı (yerel para birimi)<span class="en">Yearly depreciation amount for local currency</span> |
| 21 | `LOCFIGS_ACCDEPREOY`<span class="ty">float?</span> | Yıl sonu birikmiş amortisman (yerel para birimi için)<span class="en">End of year accumulated depreciation for local currency</span> |
| 22 | `LOCFIGS_ACCDEPRCST`<span class="ty">float?</span> | Maliyetlendirme için birikmiş amortisman (yerel para birimi için)<span class="en">Accumulated depreciation for cost for local currency</span> |
| 23 | `LOCFIGS_REVAMOUNIN`<span class="ty">float?</span> |  |
| 24 | `LOCFIGS_REVAMOUNOUT`<span class="ty">float?</span> |  |
| 25 | `CURFIGS_COSTOP`<span class="ty">float?</span> | Değerleme öncesi maliyet (raporlama dövizi)<span class="en">Cost before revaluation (reporting currency)</span> |
| 26 | `CURFIGS_EXPUSUAL`<span class="ty">float?</span> | Değerlemeye tabi giderler (RD için)<span class="en">Expenses revaluated for reporting currency</span> |
| 27 | `CURFIGS_EXPOUTREV`<span class="ty">float?</span> | Değerleme harici giderler (RD için)<span class="en">Expenses not revaluated for reporting currency</span> |
| 28 | `CURFIGS_CUMEXPOR`<span class="ty">float?</span> | Değerleme harici giderler (raporlama dövizi için)<span class="en">Accumulated expenses not revaluated for reporting currency</span> |
| 29 | `CURFIGS_AMOUNTOUT`<span class="ty">float?</span> | İndirilen değer (RD için)<span class="en">Decreased value for reporting currency</span> |
| 30 | `CURFIGS_AMOUNTOUTR`<span class="ty">float?</span> | Değerleme harici indirilen tutar (RD için)<span class="en">Decreased amount not revaluated for reporting currency</span> |
| 31 | `CURFIGS_BOOKVALOP`<span class="ty">float?</span> | Değerleme öncesi sabit kıymet değeri (RD için)<span class="en">Fixed asset value before revaluation for reporting currency</span> |
| 32 | `CURFIGS_ACCDEPROP`<span class="ty">float?</span> | Değerleme öncesi birikmiş amortisman (raporlama dövizi için)<span class="en">Accumulated depreciation before revaluation for reporting currency</span> |
| 33 | `CURFIGS_ACCDPOUT`<span class="ty">float?</span> | Birikmiş amortismandan düşülecek tutar (raporlama dövizi için)<span class="en">Amount that will be decreased from accumulated depreciation for reporting currency</span> |
| 34 | `CURFIGS_BOOKVALRV`<span class="ty">float?</span> | Değerleme sonrası sabit kıymet değeri (RD için)<span class="en">Fixed asset value after revaluation for reporting currency</span> |
| 35 | `CURFIGS_ACCDEPRRV`<span class="ty">float?</span> | Değerleme sonrası birikmiş amortisman (raporlama dövizi için)<span class="en">Accumulated depreciation after revaluation for reporting currency</span> |
| 36 | `CURFIGS_DEPRANN`<span class="ty">float?</span> | Yıllık amortisman tutarı (RD)<span class="en">Yearly depreciation amount for reporting currency</span> |
| 37 | `CURFIGS_ACCDEPREOY`<span class="ty">float?</span> | Yıl sonu birikmiş amortisman (RD için)<span class="en">End of year accumulated depreciation for reporting currency</span> |
| 38 | `CURFIGS_ACCDEPRCST`<span class="ty">float?</span> | Maliyetlendirme için birikmiş amortisman (raporlama dövizi için)<span class="en">Accumulated depreciation for cost for reporting currency</span> |
| 39 | `CURFIGS_REVAMOUNIN`<span class="ty">float?</span> |  |
| 40 | `CURFIGS_REVAMOUNOUT`<span class="ty">float?</span> |  |
| 41 | `VATPOSTED`<span class="ty">float?</span> | Muhasebeleşmiş KDV<span class="en">VAT that posted to general ledger</span> |
| 42 | `DACCFLAG`<span class="ty">smallint?</span> | Amortisman muhasebe işareti<span class="en">Depreciation posted flag</span> |
| 43 | `RACCFLAG`<span class="ty">smallint?</span> | Değerleme muhasebeleştirme işareti<span class="en">Revaluation posted flag</span> |
| 44 | `VACCFLAG`<span class="ty">smallint?</span> | KDV muhasebeleştirme işareti<span class="en">VAT posted flag</span> |
| 45 | `CALCMON`<span class="ty">smallint?</span> | Hesaplanan dönem sonu<span class="en">Calculated end of period</span> |
| 46 | `ACCFICHEREF`<span class="ty">int?</span> | Muhasebe fişi referansı<span class="en">Accounting voucher reference</span> |
| 47 | `LOCFIGS2_PERDREVAL`<span class="ty">float?</span> | Periyodik aktif değerleme<span class="en">Periodic active revaluation</span> |
| 48 | `LOCFIGS2_PERDACCDEPRRV`<span class="ty">float?</span> | Periyodik birikmiş amortisman değerlemesi<span class="en">Periodic accumulated depreciation reveluation</span> |
| 49 | `LOCFIGS2_PERDDEPR`<span class="ty">float?</span> | Periyodik amortisman<span class="en">Periodic depreciation</span> |
| 50 | `CURFIGS2_PERDREVAL`<span class="ty">float?</span> | Periyodik aktif değerleme (RD)<span class="en">Periodic active revaluation (reporting currency)</span> |
| 51 | `CURFIGS2_PERDACCDEPRRV`<span class="ty">float?</span> | Periyodik birikmiş amortisman değerlemesi (RD)<span class="en">Periodic accumulated depreciation reveluation (reporting currency)</span> |
| 52 | `CURFIGS2_PERDDEPR`<span class="ty">float?</span> | Periyodik amortisman (RD)<span class="en">Periodic depreciation (reporting currency)</span> |
| 53 | `INFIDX`<span class="ty">float?</span> | Enflasyon endeksi<span class="en">Inflation index</span> |
| 54 | `CLOSED`<span class="ty">smallint?</span> | Amortisman tablosu kapama<span class="en">Depreciation table closing line</span> |
| 55 | `FAEXPITEMREF`<span class="ty">int?</span> |  |
| 56 | `FAEXPTYPE`<span class="ty">smallint?</span> |  |
| 57 | `PRODAMOUNT`<span class="ty">float?</span> |  |
| 58 | `CUTDEPRAMNT`<span class="ty">float?</span> |  |
| 59 | `STOPPED`<span class="ty">smallint?</span> |  |
| 60 | `BRANCH`<span class="ty">smallint?</span> | İşyeri numarası<span class="en">Division (branch) number</span> |
| 61 | `ALLOCATEALL`<span class="ty">smallint?</span> |  |
| 62 | `SKIPDEPR`<span class="ty">smallint?</span> |  |
| 63 | `CURFIGS2_PERDDEPRKKEG`<span class="ty">float?</span> | Periyodik amortisman KKEG tutarı (raporlama dövizi)<span class="en">Periodic depreciation non-deductible expense amount (reporting currency)</span> |
| 64 | `LOCFIGS2_PERDDEPRKKEG`<span class="ty">float?</span> |  |
| 65 | `CURFIGS2_REVFUND`<span class="ty">float?</span> | Yeniden değerleme fonu (raporlama dövizi)<span class="en">Revaluation fund (reporting currency)</span> |
| 66 | `REVPRICEIDXDATE`<span class="ty">datetime?</span> |  |
| 67 | `REVACCFICHEREF`<span class="ty">int?</span> | Yeniden değerleme muhasebe fişi referansı<span class="en">Revaluation accounting voucher reference</span> |
| 68 | `LOCFIGS_NETVALRV`<span class="ty">float?</span> |  |
| 69 | `CURFIGS_NETVALRV`<span class="ty">float?</span> | Değerleme sonrası net değer (raporlama dövizi)<span class="en">Net value after revaluation (reporting currency)</span> |
| 70 | `LOCFIGS2_REVFUND`<span class="ty">float?</span> |  |
| 71 | `PERDINFCORRECT`<span class="ty">float?</span> |  |
| 72 | `INFREVRATE`<span class="ty">float?</span> |  |
| 73 | `PERDINFCORRECTCALC`<span class="ty">smallint?</span> |  |
| 74 | `PERDACCDEPRCORRECT`<span class="ty">float?</span> |  |
| 75 | `REVCALCTYPE`<span class="ty">smallint?</span> |  |
| 76 | `LOCFIGS_NETFAVAL`<span class="ty">float?</span> |  |
| 77 | `LOCFIGS_TOTCOST`<span class="ty">float?</span> |  |
| 78 | `CURFIGS_NETFAVAL`<span class="ty">float?</span> | Net sabit kıymet değeri (raporlama dövizi)<span class="en">Net fixed asset value (reporting currency)</span> |
| 79 | `CURFIGS_TOTCOST`<span class="ty">float?</span> | Toplam maliyet (raporlama dövizi)<span class="en">Total cost (reporting currency)</span> |
| 80 | `PERDACCDEPRCORRECT2`<span class="ty">float?</span> |  |

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `FREGREF` | [FAREGIST](LG_XXX_FAREGIST.md) | `LOGICALREF` |  |
| `ACCFICHEREF` | [EMFICHE](LG_XXX_YY_EMFICHE.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_FAYEAR_I1 | evet | `LREF` |
| I021_FAYEAR_I2 |  | `TABLETY`, `FREGREF`, `YEAR_` |
