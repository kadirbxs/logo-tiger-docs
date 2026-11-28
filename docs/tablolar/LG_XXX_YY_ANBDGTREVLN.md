---
hide:
  - navigation
---

# ANBDGTREVLN

<p class="lede">Analitik bütçe revizyon fişi satırları<span class="en">Analytic budget revision slip lines</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_ANBDGTREVLN</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>31</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `DATE_`<span class="ty">datetime?</span> | Tarih<span class="en">Date</span> |
| 3 | `FTIME`<span class="ty">int?</span> | Fiş saati<span class="en">Voucher time</span> |
| 4 | `STATUS`<span class="ty">smallint?</span> | Durum<span class="en">Status</span> |
| 5 | `BDGTREF`<span class="ty">int?</span> | Bütçe referansı<span class="en">Budget reference</span> |
| 6 | `BDALLOCFCREF`<span class="ty">int?</span> |  |
| 7 | `BDREVFCREF`<span class="ty">int?</span> |  |
| 8 | `LINENO_`<span class="ty">smallint?</span> | Satır numarası<span class="en">Line number</span> |
| 9 | `ACCREF`<span class="ty">int?</span> | Muhasebe hesabı referansı<span class="en">GL account reference</span> |
| 10 | `CRSACCREF`<span class="ty">int?</span> |  |
| 11 | `CRSRACCREF`<span class="ty">int?</span> |  |
| 12 | `ACCCORPCODE1`<span class="ty">varchar(3)?</span> | Kurumsal sınıflandırma kodu (1. düzey)<span class="en">Institutional classification code (level 1)</span> |
| 13 | `ACCCORPCODE2`<span class="ty">varchar(3)?</span> | Kurumsal sınıflandırma kodu (2. düzey)<span class="en">Institutional classification code (level 2)</span> |
| 14 | `ACCCORPCODE3`<span class="ty">varchar(3)?</span> | Kurumsal sınıflandırma kodu (3. düzey)<span class="en">Institutional classification code (level 3)</span> |
| 15 | `ACCCORPCODE4`<span class="ty">varchar(3)?</span> | Kurumsal sınıflandırma kodu (4. düzey)<span class="en">Institutional classification code (level 4)</span> |
| 16 | `ACCFUNCCODE1`<span class="ty">varchar(3)?</span> | Fonksiyonel sınıflandırma kodu (1. düzey)<span class="en">Functional classification code (level 1)</span> |
| 17 | `ACCFUNCCODE2`<span class="ty">varchar(3)?</span> | Fonksiyonel sınıflandırma kodu (2. düzey)<span class="en">Functional classification code (level 2)</span> |
| 18 | `ACCFUNCCODE3`<span class="ty">varchar(3)?</span> | Fonksiyonel sınıflandırma kodu (3. düzey)<span class="en">Functional classification code (level 3)</span> |
| 19 | `ACCFUNCCODE4`<span class="ty">varchar(3)?</span> | Fonksiyonel sınıflandırma kodu (4. düzey)<span class="en">Functional classification code (level 4)</span> |
| 20 | `ACCFINCODE`<span class="ty">varchar(3)?</span> | Finansman tipi kodu<span class="en">Financing type code</span> |
| 21 | `ACCECOCODE1`<span class="ty">varchar(3)?</span> | Ekonomik sınıflandırma kodu (1. düzey)<span class="en">Economic classification code (level 1)</span> |
| 22 | `ACCECOCODE2`<span class="ty">varchar(3)?</span> | Ekonomik sınıflandırma kodu (2. düzey)<span class="en">Economic classification code (level 2)</span> |
| 23 | `ACCECOCODE3`<span class="ty">varchar(3)?</span> | Ekonomik sınıflandırma kodu (3. düzey)<span class="en">Economic classification code (level 3)</span> |
| 24 | `ACCECOCODE4`<span class="ty">varchar(3)?</span> | Ekonomik sınıflandırma kodu (4. düzey)<span class="en">Economic classification code (level 4)</span> |
| 25 | `DEBIT`<span class="ty">float?</span> | Borç<span class="en">Debit</span> |
| 26 | `CREDIT`<span class="ty">float?</span> | Alacak<span class="en">Credit</span> |
| 27 | `LINEEXP`<span class="ty">varchar(31)?</span> | Satır açıklaması<span class="en">Line description</span> |
| 28 | `SITEID`<span class="ty">int?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 29 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 30 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 31 | `ORGLOGOID`<span class="ty">varchar(25)?</span> |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_ANBDGTREVLN_I1 | evet | `LOGICALREF` |
| I021_06_ANBDGTREVLN_I2 | evet | `BDREVFCREF`, `LINENO_` |
