---
hide:
  - navigation
---

# L_RPFILTSXXX

<p class="lede">Rapor filtre şablonları<span class="en">Report filter templates</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>L_RPFILTSXXX</dd></div>
<div><dt>Kapsam</dt><dd>Sistem</dd></div>
<div><dt>Alan</dt><dd>23</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `DATATYPE`<span class="ty">smallint?</span> |  |
| 3 | `OWNERID`<span class="ty">int?</span> |  |
| 4 | `INSTANCE`<span class="ty">int?</span> |  |
| 5 | `DEFAULTFLG`<span class="ty">smallint?</span> | Varsayılan<span class="en">Default</span> |
| 6 | `TEMPNAME`<span class="ty">varchar(51)?</span> |  |
| 7 | `EXPLANATION`<span class="ty">varchar(81)?</span> | Açıklama<span class="en">Explanation</span> |
| 8 | `DATASIZE`<span class="ty">int?</span> |  |
| 9 | `UPDATEINFO_CREATEDBY`<span class="ty">smallint?</span> | Kaydı oluşturan kullanıcı<span class="en">User who created the record</span> |
| 10 | `UPDATEINFO_CREATEDDATE`<span class="ty">int?</span> | Oluşturma tarihi<span class="en">Creation date</span> |
| 11 | `UPDATEINFO_CREATEDHOUR`<span class="ty">smallint?</span> | Oluşturma saati<span class="en">Creation hour</span> |
| 12 | `UPDATEINFO_CREATEDMIN`<span class="ty">smallint?</span> | Oluşturma dakikası<span class="en">Creation minute</span> |
| 13 | `UPDATEINFO_CREATEDSEC`<span class="ty">smallint?</span> | Oluşturma saniyesi<span class="en">Creation second</span> |
| 14 | `UPDATEINFO_MODIFIEDBY`<span class="ty">smallint?</span> | Kaydı son değiştiren kullanıcı<span class="en">User who last modified the record</span> |
| 15 | `UPDATEINFO_MODIFIEDDATE`<span class="ty">int?</span> | Son değişiklik tarihi<span class="en">Last modification date</span> |
| 16 | `UPDATEINFO_MODIFIEDHOUR`<span class="ty">smallint?</span> | Son değişiklik saati<span class="en">Last modification hour</span> |
| 17 | `UPDATEINFO_MODIFIEDMIN`<span class="ty">smallint?</span> | Son değişiklik dakikası<span class="en">Last modification minute</span> |
| 18 | `UPDATEINFO_MODIFIEDSEC`<span class="ty">smallint?</span> | Son değişiklik saniyesi<span class="en">Last modification second</span> |
| 19 | `USERDEFAULT`<span class="ty">smallint?</span> |  |
| 20 | `USERNR`<span class="ty">int?</span> | Kullanıcı numarası<span class="en">User number</span> |
| 21 | `AUTHCODE`<span class="ty">varchar(11)?</span> | Yetki kodu<span class="en">Authorization code</span> |
| 22 | `WEBDEFFLG`<span class="ty">smallint?</span> |  |
| 23 | `LDATA`<span class="ty">image?</span> | İkili veri içeriği<span class="en">Binary data content</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| RPFILTS021_I1 | evet | `LOGICALREF` |
| RPFILTS021_I2 |  | `DATATYPE`, `OWNERID`, `INSTANCE`, `DEFAULTFLG` |
| RPFILTS021_I3 |  | `DATATYPE`, `OWNERID`, `INSTANCE`, `TEMPNAME` |
