---
hide:
  - navigation
---

# SUPPCRSET

<p class="lede">Tedarikçi değerlendirme kriter setleri<span class="en">Supplier evaluation criteria sets</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_SUPPCRSET</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>32</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `CODE`<span class="ty">varchar(25)?</span> | Kod<span class="en">Code</span> |
| 3 | `NAME`<span class="ty">varchar(51)?</span> | Adı<span class="en">Name</span> |
| 4 | `SPECODE`<span class="ty">varchar(11)?</span> | Özel kod<span class="en">Special code</span> |
| 5 | `CYPHCODE`<span class="ty">varchar(11)?</span> | Yetki kodu<span class="en">Authorization code</span> |
| 6 | `CLIENTCODE`<span class="ty">varchar(17)?</span> | Cari hesap kodu<span class="en">Account code</span> |
| 7 | `CLSPECODE`<span class="ty">varchar(11)?</span> | Cari hesap özel kodu<span class="en">Account special code</span> |
| 8 | `CLSPECODE1`<span class="ty">varchar(11)?</span> |  |
| 9 | `CLSPECODE2`<span class="ty">varchar(11)?</span> | Cari hesap özel kodu 2<span class="en">Account special code 2</span> |
| 10 | `CLSPECODE3`<span class="ty">varchar(11)?</span> | Cari hesap özel kodu 3<span class="en">Account special code 3</span> |
| 11 | `CLSPECODE4`<span class="ty">varchar(11)?</span> | Cari hesap özel kodu 4<span class="en">Account special code 4</span> |
| 12 | `TRADINGGRP`<span class="ty">varchar(17)?</span> | Ticari işlem grubu<span class="en">Trading group</span> |
| 13 | `CITYCODE`<span class="ty">varchar(13)?</span> | Şehir kodu<span class="en">City code</span> |
| 14 | `TOWNCODE`<span class="ty">varchar(13)?</span> | İlçe kodu<span class="en">Town code</span> |
| 15 | `DISTRICTCODE`<span class="ty">varchar(13)?</span> | Semt kodu<span class="en">District code</span> |
| 16 | `COUNTRYCODE`<span class="ty">varchar(13)?</span> | Ülke kodu<span class="en">Country code</span> |
| 17 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 18 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 19 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 20 | `WFSTATUS`<span class="ty">int?</span> | İş akışı durumu<span class="en">Workflow status</span> |
| 21 | `TEXTINC`<span class="ty">smallint?</span> | Ek açıklama (metin) var<span class="en">Has attached text</span> |
| 22 | `CAPIBLOCK_CREATEDBY`<span class="ty">smallint?</span> | Kaydı oluşturan kullanıcı<span class="en">User who created the record</span> |
| 23 | `CAPIBLOCK_CREADEDDATE`<span class="ty">datetime?</span> | Oluşturma tarihi<span class="en">Creation date</span> |
| 24 | `CAPIBLOCK_CREATEDHOUR`<span class="ty">smallint?</span> | Oluşturma saati<span class="en">Creation hour</span> |
| 25 | `CAPIBLOCK_CREATEDMIN`<span class="ty">smallint?</span> | Oluşturma dakikası<span class="en">Creation minute</span> |
| 26 | `CAPIBLOCK_CREATEDSEC`<span class="ty">smallint?</span> | Oluşturma saniyesi<span class="en">Creation second</span> |
| 27 | `CAPIBLOCK_MODIFIEDBY`<span class="ty">smallint?</span> | Kaydı son değiştiren kullanıcı<span class="en">User who last modified the record</span> |
| 28 | `CAPIBLOCK_MODIFIEDDATE`<span class="ty">datetime?</span> | Son değişiklik tarihi<span class="en">Last modification date</span> |
| 29 | `CAPIBLOCK_MODIFIEDHOUR`<span class="ty">smallint?</span> | Son değişiklik saati<span class="en">Last modification hour</span> |
| 30 | `CAPIBLOCK_MODIFIEDMIN`<span class="ty">smallint?</span> | Son değişiklik dakikası<span class="en">Last modification minute</span> |
| 31 | `CAPIBLOCK_MODIFIEDSEC`<span class="ty">smallint?</span> | Son değişiklik saniyesi<span class="en">Last modification second</span> |
| 32 | `GUID`<span class="ty">varchar(37)?</span> | Kaydın genel benzersiz kimliği<span class="en">Globally unique record identifier</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_SUPPCRSET_I1 | evet | `LOGICALREF` |
| I021_SUPPCRSET_I2 | evet | `CODE` |
| I021_SUPPCRSET_I3 |  | `NAME` |
