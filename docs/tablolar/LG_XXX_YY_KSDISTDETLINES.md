---
hide:
  - navigation
---

# KSDISTDETLINES

<p class="lede">Kasa hareketi dağıtım detay satırları<span class="en">Cash transaction distribution detail lines</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_KSDISTDETLINES</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>26</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `CARDREF`<span class="ty">int?</span> | Kasa referansı<span class="en">Cash register reference</span> |
| 3 | `CASHTRANSREF`<span class="ty">int?</span> | Kasa hareketi referansı<span class="en">Cash transaction reference</span> |
| 4 | `LINENR`<span class="ty">smallint?</span> | Satır numarası<span class="en">Line number</span> |
| 5 | `CSDISTTEMPLINE`<span class="ty">smallint?</span> |  |
| 6 | `ACCREF`<span class="ty">int?</span> | Muhasebe hesabı referansı<span class="en">GL account reference</span> |
| 7 | `CENTERREF`<span class="ty">int?</span> | Masraf merkezi referansı<span class="en">Cost center reference</span> |
| 8 | `PROJECTREF`<span class="ty">int?</span> | Proje referansı<span class="en">Project reference</span> |
| 9 | `DISTRATE`<span class="ty">float?</span> | Dağıtım oranı<span class="en">Distribution rate</span> |
| 10 | `DATE_`<span class="ty">datetime?</span> | Tarih<span class="en">Date</span> |
| 11 | `TRCODE`<span class="ty">smallint?</span> | Hareket türü<span class="en">Transaction type</span> |
| 12 | `BRANCH`<span class="ty">smallint?</span> | İşyeri numarası<span class="en">Division (branch) number</span> |
| 13 | `DEPARTMENT`<span class="ty">smallint?</span> | Bölüm numarası<span class="en">Department number</span> |
| 14 | `AMOUNT`<span class="ty">float?</span> | Tutar<span class="en">Amount</span> |
| 15 | `REPORTRATE`<span class="ty">float?</span> | Raporlama dövizi kuru<span class="en">Reporting currency rate</span> |
| 16 | `REPORTNET`<span class="ty">float?</span> | Raporlama dövizi cinsinden net tutar<span class="en">Net amount in reporting currency</span> |
| 17 | `TRRATE`<span class="ty">float?</span> | İşlem dövizi kuru<span class="en">Transaction currency rate</span> |
| 18 | `TRNET`<span class="ty">float?</span> | İşlem dövizi cinsinden net tutar<span class="en">Net amount in transaction currency</span> |
| 19 | `TRCURR`<span class="ty">smallint?</span> | İşlem dövizi türü<span class="en">Transaction currency</span> |
| 20 | `SIGN`<span class="ty">smallint?</span> | Borç/Alacak işareti<span class="en">Debit / credit sign</span> |
| 21 | `LINEEXCTYP`<span class="ty">smallint?</span> |  |
| 22 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 23 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 24 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 25 | `WFSTATUS`<span class="ty">int?</span> | İş akışı durumu<span class="en">Workflow status</span> |
| 26 | `DISTTEMPLNTYP`<span class="ty">smallint?</span> | Kasa muhasebe dağıtım satır tipi<span class="en">Cash register G/L distribution line type</span> |

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `CARDREF` | [KSCARD](LG_XXX_KSCARD.md) | `LOGICALREF` |  |
| `CASHTRANSREF` | [KSLINES](LG_XXX_YY_KSLINES.md) | `LOGICALREF` |  |
| `ACCREF` | [EMUHACC](LG_XXX_EMUHACC.md) | `LOGICALREF` |  |
| `CENTERREF` | [EMCENTER](LG_XXX_EMCENTER.md) | `LOGICALREF` |  |
| `PROJECTREF` | [PROJECT](LG_XXX_PROJECT.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_KSDISTDETLINES_I1 | evet | `LOGICALREF` |
| I021_06_KSDISTDETLINES_I2 |  | `CASHTRANSREF` |
| I021_06_KSDISTDETLINES_I3 |  | `CENTERREF`, `DATE_`, `SIGN` |
| I021_06_KSDISTDETLINES_I4 |  | `PROJECTREF`, `DATE_`, `SIGN` |
