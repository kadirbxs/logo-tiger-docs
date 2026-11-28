---
hide:
  - navigation
---

# ACCDISTDETLN

<p class="lede">Muhasebe fişi satırı dağıtım detayları (masraf merkezi/proje)<span class="en">GL voucher line distribution details (cost center/project)</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_ACCDISTDETLN</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>30</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `ACCFICHEREF`<span class="ty">int?</span> | Muhasebe fişi referansı<span class="en">Accounting voucher reference</span> |
| 3 | `LINENR`<span class="ty">smallint?</span> | Satır numarası<span class="en">Line number</span> |
| 4 | `ACCOUNTREF`<span class="ty">int?</span> | Muhasebe hesabı referansı<span class="en">GL account reference</span> |
| 5 | `PREVLINEREF`<span class="ty">int?</span> |  |
| 6 | `CENTERREF`<span class="ty">int?</span> | Masraf merkezi referansı<span class="en">Cost center reference</span> |
| 7 | `PROJECTREF`<span class="ty">int?</span> | Proje referansı<span class="en">Project reference</span> |
| 8 | `BRANCH`<span class="ty">smallint?</span> | İşyeri numarası<span class="en">Division (branch) number</span> |
| 9 | `DISTRATE`<span class="ty">float?</span> | Dağıtım oranı<span class="en">Distribution rate</span> |
| 10 | `CREDEBNET`<span class="ty">float?</span> | Borç/Alacak net tutar<span class="en">Debit / credit net amount</span> |
| 11 | `EMUCREDEBNET`<span class="ty">float?</span> | Borç/Alacak net tutar (EURO)<span class="en">Debit / credit net amount (EURO)</span> |
| 12 | `TRCURR`<span class="ty">smallint?</span> | İşlem dövizi türü<span class="en">Transaction currency</span> |
| 13 | `TRRATE`<span class="ty">float?</span> | İşlem dövizi kuru<span class="en">Transaction currency rate</span> |
| 14 | `TRNET`<span class="ty">float?</span> | İşlem dövizi cinsinden net tutar<span class="en">Net amount in transaction currency</span> |
| 15 | `REPORTRATE`<span class="ty">float?</span> | Raporlama dövizi kuru<span class="en">Reporting currency rate</span> |
| 16 | `REPORTNET`<span class="ty">float?</span> | Raporlama dövizi cinsinden net tutar<span class="en">Net amount in reporting currency</span> |
| 17 | `LINEEXCTYP`<span class="ty">smallint?</span> |  |
| 18 | `TRCODE`<span class="ty">smallint?</span> | Fiş türü<span class="en">Voucher type</span> |
| 19 | `DATE_`<span class="ty">datetime?</span> | Tarih<span class="en">Date</span> |
| 20 | `TSIGN`<span class="ty">smallint?</span> | Borç/Alacak işareti<span class="en">Debit / credit sign</span> |
| 21 | `CANCELLED`<span class="ty">smallint?</span> | İptal edildi<span class="en">Cancelled</span> |
| 22 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 23 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 24 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 25 | `WFSTATUS`<span class="ty">int?</span> | İş akışı durumu<span class="en">Workflow status</span> |
| 26 | `DEPARTMENT`<span class="ty">smallint?</span> | Bölüm numarası<span class="en">Department number</span> |
| 27 | `STATUS`<span class="ty">smallint?</span> | Durum<span class="en">Status</span> |
| 28 | `MONTH_`<span class="ty">smallint?</span> | Ay<span class="en">Month</span> |
| 29 | `YEAR_`<span class="ty">smallint?</span> | Yıl<span class="en">Year</span> |
| 30 | `DISTTEMPREF`<span class="ty">int?</span> | Dağıtım şablonu referansı<span class="en">Distribution template reference</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_ACCDISTDETLN_I1 | evet | `LOGICALREF` |
| I021_06_ACCDISTDETLN_I2 |  | `PREVLINEREF` |
| I021_06_ACCDISTDETLN_I3 |  | `CENTERREF`, `DATE_`, `TSIGN` |
| I021_06_ACCDISTDETLN_I4 |  | `PROJECTREF`, `DATE_`, `TSIGN` |
