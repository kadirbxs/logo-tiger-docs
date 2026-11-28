---
hide:
  - navigation
---

# BNCARD

<p class="lede">Banka kartları<span class="en">Bank cards</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_BNCARD</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>40</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `ACTIVE`<span class="ty">smallint?</span> | Kullanım durumu<span class="en">Usage status</span> |
| 3 | `CODE`<span class="ty">varchar(7)?</span> | Banka kodu<span class="en">Bank code</span> |
| 4 | `DEFINITION_`<span class="ty">varchar(51)?</span> | Banka adı<span class="en">Bank name</span> |
| 5 | `BRANCH`<span class="ty">varchar(21)?</span> | Banka şubesi<span class="en">Bank branch</span> |
| 6 | `SPECODE`<span class="ty">varchar(11)?</span> | Özel kod<span class="en">Special code</span> |
| 7 | `CYPHCODE`<span class="ty">varchar(11)?</span> | Yetki kodu<span class="en">Authorization code</span> |
| 8 | `BRANCHNO`<span class="ty">varchar(17)?</span> | Şube numarası<span class="en">Branch number</span> |
| 9 | `ADDR1`<span class="ty">varchar(51)?</span> | Adres satırı 1<span class="en">Address line 1</span> |
| 10 | `ADDR2`<span class="ty">varchar(51)?</span> | Adres satırı 2<span class="en">Address line 2</span> |
| 11 | `CITY`<span class="ty">varchar(21)?</span> | Şehir<span class="en">City</span> |
| 12 | `COUNTRY`<span class="ty">varchar(41)?</span> | Ülke<span class="en">Country</span> |
| 13 | `POSTCODE`<span class="ty">varchar(11)?</span> | Posta kodu<span class="en">Zip code</span> |
| 14 | `TELNRS1`<span class="ty">varchar(16)?</span> | Telefon numarası 1<span class="en">Phone number 1</span> |
| 15 | `TELNRS2`<span class="ty">varchar(16)?</span> | Telefon numarası 2<span class="en">Phone number 2</span> |
| 16 | `FAXNR`<span class="ty">varchar(16)?</span> | Faks numarası<span class="en">Fax number</span> |
| 17 | `INCHARGE`<span class="ty">varchar(21)?</span> | İlgili kişi<span class="en">Contact person</span> |
| 18 | `EMAILADDR`<span class="ty">varchar(251)?</span> | E-Posta adresi<span class="en">E-Mail address</span> |
| 19 | `WEBADDR`<span class="ty">varchar(101)?</span> | Web adresi<span class="en">Web address</span> |
| 20 | `TEXTINC`<span class="ty">smallint?</span> | Ek açıklama (metin) var<span class="en">Has attached text</span> |
| 21 | `CAPIBLOCK_CREATEDBY`<span class="ty">smallint?</span> | Kaydı oluşturan kullanıcı<span class="en">User who created the record</span> |
| 22 | `CAPIBLOCK_CREADEDDATE`<span class="ty">datetime?</span> | Oluşturma tarihi<span class="en">Creation date</span> |
| 23 | `CAPIBLOCK_CREATEDHOUR`<span class="ty">smallint?</span> | Oluşturma saati<span class="en">Creation hour</span> |
| 24 | `CAPIBLOCK_CREATEDMIN`<span class="ty">smallint?</span> | Oluşturma dakikası<span class="en">Creation minute</span> |
| 25 | `CAPIBLOCK_CREATEDSEC`<span class="ty">smallint?</span> | Oluşturma saniyesi<span class="en">Creation second</span> |
| 26 | `CAPIBLOCK_MODIFIEDBY`<span class="ty">smallint?</span> | Kaydı son değiştiren kullanıcı<span class="en">User who last modified the record</span> |
| 27 | `CAPIBLOCK_MODIFIEDDATE`<span class="ty">datetime?</span> | Son değişiklik tarihi<span class="en">Last modification date</span> |
| 28 | `CAPIBLOCK_MODIFIEDHOUR`<span class="ty">smallint?</span> | Son değişiklik saati<span class="en">Last modification hour</span> |
| 29 | `CAPIBLOCK_MODIFIEDMIN`<span class="ty">smallint?</span> | Son değişiklik dakikası<span class="en">Last modification minute</span> |
| 30 | `CAPIBLOCK_MODIFIEDSEC`<span class="ty">smallint?</span> | Son değişiklik saniyesi<span class="en">Last modification second</span> |
| 31 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 32 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 33 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 34 | `WFSTATUS`<span class="ty">int?</span> | İş akışı durumu<span class="en">Workflow status</span> |
| 35 | `CNTRYCODE`<span class="ty">varchar(13)?</span> | Ülke kodu<span class="en">Country code</span> |
| 36 | `TOWN`<span class="ty">varchar(21)?</span> | İlçe<span class="en">Town</span> |
| 37 | `DISTRICT`<span class="ty">varchar(21)?</span> | Semt<span class="en">District</span> |
| 38 | `CORRPACC`<span class="ty">varchar(51)?</span> | Muhabir hesap<span class="en">Correspondent account</span> |
| 39 | `VOEN`<span class="ty">varchar(51)?</span> | VÖEN (azerbaycan vergi numarası)<span class="en">VOEN (azerbaijan tax ID)</span> |
| 40 | `GUID`<span class="ty">varchar(37)?</span> | Kaydın genel benzersiz kimliği<span class="en">Globally unique record identifier</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_BNCARD_I1 | evet | `LOGICALREF` |
| I021_BNCARD_I2 | evet | `CODE` |
| I021_BNCARD_I3 |  | `DEFINITION_` |
| I021_BNCARD_I4 | evet | `ACTIVE`, `CODE` |
| I021_BNCARD_I5 |  | `ACTIVE`, `DEFINITION_` |
| I021_BNCARD_I6 |  | `GUID` |
