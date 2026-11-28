---
hide:
  - navigation
---

# ANBDGTALLOCLN

<p class="lede">Analitik bütçe aktarım fişi satırları<span class="en">Analytic budget allocation slip lines</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_ANBDGTALLOCLN</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>48</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `DATE_`<span class="ty">datetime?</span> | Tarih<span class="en">Date</span> |
| 3 | `FTIME`<span class="ty">int?</span> | Fiş saati<span class="en">Voucher time</span> |
| 4 | `STATUS`<span class="ty">smallint?</span> | Durum<span class="en">Status</span> |
| 5 | `SRCBDGTREF`<span class="ty">int?</span> | Kaynak bütçe referansı<span class="en">Source budget reference</span> |
| 6 | `DSTBDGTREF`<span class="ty">int?</span> |  |
| 7 | `BDALLOCFCREF`<span class="ty">int?</span> |  |
| 8 | `LINENO_`<span class="ty">smallint?</span> | Satır numarası<span class="en">Line number</span> |
| 9 | `SRCACCREF`<span class="ty">int?</span> | Kaynak hesap referansı<span class="en">Source account reference</span> |
| 10 | `SRCCRSACCREF`<span class="ty">int?</span> |  |
| 11 | `SRCCRSRACCREF`<span class="ty">int?</span> |  |
| 12 | `SACCCORPCODE1`<span class="ty">varchar(3)?</span> | Kaynak hesap kurumsal sınıflandırma kodu 1<span class="en">Source account institutional classification code 1</span> |
| 13 | `SACCCORPCODE2`<span class="ty">varchar(3)?</span> | Kaynak hesap kurumsal sınıflandırma kodu 2<span class="en">Source account institutional classification code 2</span> |
| 14 | `SACCCORPCODE3`<span class="ty">varchar(3)?</span> | Kaynak hesap kurumsal sınıflandırma kodu 3<span class="en">Source account institutional classification code 3</span> |
| 15 | `SACCCORPCODE4`<span class="ty">varchar(3)?</span> | Kaynak hesap kurumsal sınıflandırma kodu 4<span class="en">Source account institutional classification code 4</span> |
| 16 | `SACCFUNCCODE1`<span class="ty">varchar(3)?</span> | Kaynak hesap fonksiyonel sınıflandırma kodu 1<span class="en">Source account functional classification code 1</span> |
| 17 | `SACCFUNCCODE2`<span class="ty">varchar(3)?</span> | Kaynak hesap fonksiyonel sınıflandırma kodu 2<span class="en">Source account functional classification code 2</span> |
| 18 | `SACCFUNCCODE3`<span class="ty">varchar(3)?</span> | Kaynak hesap fonksiyonel sınıflandırma kodu 3<span class="en">Source account functional classification code 3</span> |
| 19 | `SACCFUNCCODE4`<span class="ty">varchar(3)?</span> | Kaynak hesap fonksiyonel sınıflandırma kodu 4<span class="en">Source account functional classification code 4</span> |
| 20 | `SACCFINCODE`<span class="ty">varchar(3)?</span> | Kaynak hesap finansman tipi kodu<span class="en">Source account financing type code</span> |
| 21 | `SACCECOCODE1`<span class="ty">varchar(3)?</span> | Kaynak hesap ekonomik sınıflandırma kodu 1<span class="en">Source account economic classification code 1</span> |
| 22 | `SACCECOCODE2`<span class="ty">varchar(3)?</span> | Kaynak hesap ekonomik sınıflandırma kodu 2<span class="en">Source account economic classification code 2</span> |
| 23 | `SACCECOCODE3`<span class="ty">varchar(3)?</span> | Kaynak hesap ekonomik sınıflandırma kodu 3<span class="en">Source account economic classification code 3</span> |
| 24 | `SACCECOCODE4`<span class="ty">varchar(3)?</span> | Kaynak hesap ekonomik sınıflandırma kodu 4<span class="en">Source account economic classification code 4</span> |
| 25 | `DSTACCREF`<span class="ty">int?</span> |  |
| 26 | `DSTCRSACCREF`<span class="ty">int?</span> |  |
| 27 | `DSTCRSRACCREF`<span class="ty">int?</span> |  |
| 28 | `DACCCORPCODE1`<span class="ty">varchar(3)?</span> |  |
| 29 | `DACCCORPCODE2`<span class="ty">varchar(3)?</span> |  |
| 30 | `DACCCORPCODE3`<span class="ty">varchar(3)?</span> |  |
| 31 | `DACCCORPCODE4`<span class="ty">varchar(3)?</span> |  |
| 32 | `DACCFUNCCODE1`<span class="ty">varchar(3)?</span> |  |
| 33 | `DACCFUNCCODE2`<span class="ty">varchar(3)?</span> |  |
| 34 | `DACCFUNCCODE3`<span class="ty">varchar(3)?</span> |  |
| 35 | `DACCFUNCCODE4`<span class="ty">varchar(3)?</span> |  |
| 36 | `DACCFINCODE`<span class="ty">varchar(3)?</span> |  |
| 37 | `DACCECOCODE1`<span class="ty">varchar(3)?</span> |  |
| 38 | `DACCECOCODE2`<span class="ty">varchar(3)?</span> |  |
| 39 | `DACCECOCODE3`<span class="ty">varchar(3)?</span> |  |
| 40 | `DACCECOCODE4`<span class="ty">varchar(3)?</span> |  |
| 41 | `DEBIT`<span class="ty">float?</span> | Borç<span class="en">Debit</span> |
| 42 | `CREDIT`<span class="ty">float?</span> | Alacak<span class="en">Credit</span> |
| 43 | `LINEEXP`<span class="ty">varchar(31)?</span> | Satır açıklaması<span class="en">Line description</span> |
| 44 | `SITEID`<span class="ty">int?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 45 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 46 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 47 | `ORGLOGOID`<span class="ty">varchar(25)?</span> |  |
| 48 | `GUID`<span class="ty">varchar(37)?</span> | Kaydın genel benzersiz kimliği<span class="en">Globally unique record identifier</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_ANBDGTALLOCLN_I1 | evet | `LOGICALREF` |
| I021_06_ANBDGTALLOCLN_I2 | evet | `BDALLOCFCREF`, `LINENO_` |
