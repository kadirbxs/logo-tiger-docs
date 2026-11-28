---
hide:
  - navigation
---

# ANBUDGETLN

<p class="lede">Analitik bütçe satırları<span class="en">Analytic budget lines</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_ANBUDGETLN</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>32</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `BDGTREF`<span class="ty">int?</span> | Bütçe referansı<span class="en">Budget reference</span> |
| 3 | `BDGTPRDREF`<span class="ty">int?</span> |  |
| 4 | `SPECODE`<span class="ty">varchar(11)?</span> | Özel kod<span class="en">Special code</span> |
| 5 | `LINEEXP`<span class="ty">varchar(31)?</span> | Satır açıklaması<span class="en">Line description</span> |
| 6 | `LINENO_`<span class="ty">smallint?</span> | Satır numarası<span class="en">Line number</span> |
| 7 | `ACCREF`<span class="ty">int?</span> | Muhasebe hesabı referansı<span class="en">GL account reference</span> |
| 8 | `CRSACCREF`<span class="ty">int?</span> |  |
| 9 | `CRSRACCREF`<span class="ty">int?</span> |  |
| 10 | `ACCCORPCODE1`<span class="ty">varchar(3)?</span> | Kurumsal sınıflandırma kodu (1. düzey)<span class="en">Institutional classification code (level 1)</span> |
| 11 | `ACCCORPCODE2`<span class="ty">varchar(3)?</span> | Kurumsal sınıflandırma kodu (2. düzey)<span class="en">Institutional classification code (level 2)</span> |
| 12 | `ACCCORPCODE3`<span class="ty">varchar(3)?</span> | Kurumsal sınıflandırma kodu (3. düzey)<span class="en">Institutional classification code (level 3)</span> |
| 13 | `ACCCORPCODE4`<span class="ty">varchar(3)?</span> | Kurumsal sınıflandırma kodu (4. düzey)<span class="en">Institutional classification code (level 4)</span> |
| 14 | `ACCFUNCCODE1`<span class="ty">varchar(3)?</span> | Fonksiyonel sınıflandırma kodu (1. düzey)<span class="en">Functional classification code (level 1)</span> |
| 15 | `ACCFUNCCODE2`<span class="ty">varchar(3)?</span> | Fonksiyonel sınıflandırma kodu (2. düzey)<span class="en">Functional classification code (level 2)</span> |
| 16 | `ACCFUNCCODE3`<span class="ty">varchar(3)?</span> | Fonksiyonel sınıflandırma kodu (3. düzey)<span class="en">Functional classification code (level 3)</span> |
| 17 | `ACCFUNCCODE4`<span class="ty">varchar(3)?</span> | Fonksiyonel sınıflandırma kodu (4. düzey)<span class="en">Functional classification code (level 4)</span> |
| 18 | `ACCFINCODE`<span class="ty">varchar(3)?</span> | Finansman tipi kodu<span class="en">Financing type code</span> |
| 19 | `ACCECOCODE1`<span class="ty">varchar(3)?</span> | Ekonomik sınıflandırma kodu (1. düzey)<span class="en">Economic classification code (level 1)</span> |
| 20 | `ACCECOCODE2`<span class="ty">varchar(3)?</span> | Ekonomik sınıflandırma kodu (2. düzey)<span class="en">Economic classification code (level 2)</span> |
| 21 | `ACCECOCODE3`<span class="ty">varchar(3)?</span> | Ekonomik sınıflandırma kodu (3. düzey)<span class="en">Economic classification code (level 3)</span> |
| 22 | `ACCECOCODE4`<span class="ty">varchar(3)?</span> | Ekonomik sınıflandırma kodu (4. düzey)<span class="en">Economic classification code (level 4)</span> |
| 23 | `DEBIT`<span class="ty">float?</span> | Borç<span class="en">Debit</span> |
| 24 | `CREDIT`<span class="ty">float?</span> | Alacak<span class="en">Credit</span> |
| 25 | `BRANCH`<span class="ty">smallint?</span> | İşyeri numarası<span class="en">Division (branch) number</span> |
| 26 | `DEPARTMENT`<span class="ty">smallint?</span> | Bölüm numarası<span class="en">Department number</span> |
| 27 | `BDGTREVFCREF`<span class="ty">int?</span> |  |
| 28 | `BDGTREVNO`<span class="ty">smallint?</span> | Bütçe revizyon numarası<span class="en">Budget revision number</span> |
| 29 | `SITEID`<span class="ty">int?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 30 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 31 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 32 | `ORGLOGOID`<span class="ty">varchar(25)?</span> |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_ANBUDGETLN_I1 | evet | `LOGICALREF` |
