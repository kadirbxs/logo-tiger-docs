---
hide:
  - navigation
---

# PRODUCER

<p class="lede">Müstahsil makbuzu kesinti bilgileri<span class="en">Producer receipt deduction information</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_PRODUCER</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>49</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `INVREF`<span class="ty">int?</span> | Fatura referansı<span class="en">Invoice reference (producer invoice reference)</span> |
| 3 | `STOPAJPER`<span class="ty">float?</span> | Stopaj (%)<span class="en">Stoppage (%)</span> |
| 4 | `SSDFPER`<span class="ty">float?</span> | SSDF (%) |
| 5 | `BORSAPER`<span class="ty">float?</span> | Borsa (%)<span class="en">Stock market (%)</span> |
| 6 | `KOMISYONPER`<span class="ty">float?</span> | Komisyon (%)<span class="en">Comission (%)</span> |
| 7 | `KOMKDVPER`<span class="ty">float?</span> | Komisyon KDV'si (%)<span class="en">VAT of comission (%)</span> |
| 8 | `BAGKURPER`<span class="ty">float?</span> | Bağkur (%)<span class="en">Bagkur (%)</span> |
| 9 | `STOPAJ`<span class="ty">float?</span> | Stopaj<span class="en">Stoppage</span> |
| 10 | `SSDF`<span class="ty">float?</span> | SSDF |
| 11 | `BORSA`<span class="ty">float?</span> | Borsa<span class="en">Stock market</span> |
| 12 | `KOMISYON`<span class="ty">float?</span> | Komisyon<span class="en">Comission</span> |
| 13 | `KOMKDV`<span class="ty">float?</span> | Komisyon KDV'si<span class="en">VAT of comission</span> |
| 14 | `BAGKUR`<span class="ty">float?</span> | Bağkur<span class="en">Bagkur</span> |
| 15 | `STOPAJACCREF`<span class="ty">int?</span> | Stopaj muhasebe hesabı referansı<span class="en">Stoppage general ledger account reference</span> |
| 16 | `SSDFACCREF`<span class="ty">int?</span> | SSDF genel muhasebe hesabı referansı<span class="en">SSDF general ledger account reference</span> |
| 17 | `BORSAACCREF`<span class="ty">int?</span> | Borsa muhasebe hesabı referansı<span class="en">Stock market general ledger account reference</span> |
| 18 | `KOMISYONACCREF`<span class="ty">int?</span> | Komisyon genel muh. hesabı referansı<span class="en">Comission general ledger account reference</span> |
| 19 | `KOMKDVACCREF`<span class="ty">int?</span> | Komisyon KDV'si muhasebe hesabı referansı<span class="en">VAT of comission general ledger account reference</span> |
| 20 | `BAGKURACCREF`<span class="ty">int?</span> | Bağkur genel muhasebe hesabı referansı<span class="en">Bagkur general ledger account reference</span> |
| 21 | `STOPAJCREF`<span class="ty">int?</span> | Stopaj masraf merkezi referansı<span class="en">Stoppage cost center reference</span> |
| 22 | `SSDFCREF`<span class="ty">int?</span> | SSDF masraf merkezi referansı<span class="en">SSDF cost center reference</span> |
| 23 | `BORSACREF`<span class="ty">int?</span> | Borsa masraf merkezi referansı<span class="en">Stock market cost center reference</span> |
| 24 | `KOMISYONCREF`<span class="ty">int?</span> | Komisyon masraf merkezi referansı<span class="en">Comission cost center reference</span> |
| 25 | `KOMKDVCREF`<span class="ty">int?</span> | Komisyon KDV'si masraf merkezi referansı<span class="en">VAT of comission cost center reference</span> |
| 26 | `BAGKURCREF`<span class="ty">int?</span> | Bağkur masraf merkezi referansı<span class="en">Bagkur cost center reference</span> |
| 27 | `KOMENTRY`<span class="ty">smallint?</span> | Komisyon girişi<span class="en">Comission entry</span> |
| 28 | `EK1PER`<span class="ty">float?</span> | Ek 1 oran (%)<span class="en">Additional 1 rate (%)</span> |
| 29 | `EK2PER`<span class="ty">float?</span> | Ek 2 oran (%)<span class="en">Additional 2 rate (%)</span> |
| 30 | `EK1`<span class="ty">float?</span> | Ek 1 tutarı<span class="en">Additional 1 amount</span> |
| 31 | `EK2`<span class="ty">float?</span> | Ek 2 tutarı<span class="en">Additional 2 amount</span> |
| 32 | `EK1ACCREF`<span class="ty">int?</span> | Ek 1 muhasebe hesabı referansı<span class="en">Additional 1 GL account reference</span> |
| 33 | `EK2ACCREF`<span class="ty">int?</span> | Ek 2 muhasebe hesabı referansı<span class="en">Additional 2 GL account reference</span> |
| 34 | `EK1CREF`<span class="ty">int?</span> | Ek 1 masraf merkezi referansı<span class="en">Additional 1 cost center reference</span> |
| 35 | `EK2CREF`<span class="ty">int?</span> | Ek 2 masraf merkezi referansı<span class="en">Additional 2 cost center reference</span> |
| 36 | `EK3`<span class="ty">float?</span> | Ek 3 tutarı<span class="en">Additional 3 amount</span> |
| 37 | `EK4`<span class="ty">float?</span> | Ek 4 tutarı<span class="en">Additional 4 amount</span> |
| 38 | `EK5`<span class="ty">float?</span> | Ek 5 tutarı<span class="en">Additional 5 amount</span> |
| 39 | `EK3PER`<span class="ty">float?</span> | Ek 3 oranı (%)<span class="en">Additional 3 rate (%)</span> |
| 40 | `EK4PER`<span class="ty">float?</span> | Ek 4 oranı (%)<span class="en">Additional 4 rate (%)</span> |
| 41 | `EK5PER`<span class="ty">float?</span> | Ek 5 oranı (%)<span class="en">Additional 5 rate (%)</span> |
| 42 | `EK3ACCREF`<span class="ty">int?</span> | Ek 3 muhasebe hesabı referansı<span class="en">Additional 3 GL account reference</span> |
| 43 | `EK4ACCREF`<span class="ty">int?</span> | Ek 4 muhasebe hesabı referansı<span class="en">Additional 4 GL account reference</span> |
| 44 | `EK5ACCREF`<span class="ty">int?</span> | Ek 5 muhasebe hesabı referansı<span class="en">Additional 5 GL account reference</span> |
| 45 | `EK3CREF`<span class="ty">int?</span> | Ek 3 masraf merkezi referansı<span class="en">Additional 3 cost center reference</span> |
| 46 | `EK4CREF`<span class="ty">int?</span> | Ek 4 masraf merkezi referansı<span class="en">Additional 4 cost center reference</span> |
| 47 | `EK5CREF`<span class="ty">int?</span> | Ek 5 masraf merkezi referansı<span class="en">Additional 5 cost center reference</span> |
| 48 | `STOPAJCALCTYPE`<span class="ty">smallint?</span> |  |
| 49 | `BAGKURCALCTYPE`<span class="ty">smallint?</span> |  |

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `INVREF` | [INVOICE](LG_XXX_YY_INVOICE.md) | `LOGICALREF` |  |
| `STOPAJACCREF` | [EMUHACC](LG_XXX_EMUHACC.md) | `LOGICALREF` |  |
| `SSDFACCREF` | [EMUHACC](LG_XXX_EMUHACC.md) | `LOGICALREF` |  |
| `BORSAACCREF` | [EMUHACC](LG_XXX_EMUHACC.md) | `LOGICALREF` |  |
| `KOMISYONACCREF` | [EMUHACC](LG_XXX_EMUHACC.md) | `LOGICALREF` |  |
| `KOMKDVACCREF` | [EMUHACC](LG_XXX_EMUHACC.md) | `LOGICALREF` |  |
| `BAGKURACCREF` | [EMUHACC](LG_XXX_EMUHACC.md) | `LOGICALREF` |  |
| `STOPAJCREF` | [EMCENTER](LG_XXX_EMCENTER.md) | `LOGICALREF` |  |
| `SSDFCREF` | [EMCENTER](LG_XXX_EMCENTER.md) | `LOGICALREF` |  |
| `BORSACREF` | [EMCENTER](LG_XXX_EMCENTER.md) | `LOGICALREF` |  |
| `KOMISYONCREF` | [EMCENTER](LG_XXX_EMCENTER.md) | `LOGICALREF` |  |
| `KOMKDVCREF` | [EMCENTER](LG_XXX_EMCENTER.md) | `LOGICALREF` |  |
| `BAGKURCREF` | [EMCENTER](LG_XXX_EMCENTER.md) | `LOGICALREF` |  |
| `EK1ACCREF` | [EMUHACC](LG_XXX_EMUHACC.md) | `LOGICALREF` |  |
| `EK2ACCREF` | [EMUHACC](LG_XXX_EMUHACC.md) | `LOGICALREF` |  |
| `EK1CREF` | [EMCENTER](LG_XXX_EMCENTER.md) | `LOGICALREF` |  |
| `EK2CREF` | [EMCENTER](LG_XXX_EMCENTER.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_PRODUCER_I1 | evet | `LOGICALREF` |
| I021_06_PRODUCER_I2 | evet | `INVREF` |
