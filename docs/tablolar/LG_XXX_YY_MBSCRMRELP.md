---
hide:
  - navigation
---

# MBSCRMRELP

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_MBSCRMRELP</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>20</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `RECTYPE`<span class="ty">smallint?</span> | Kayıt türü<span class="en">Record type</span> |
| 3 | `LOGOREF`<span class="ty">int?</span> | Kayıt referansı (LOGO)<span class="en">Record reference (LOGO)</span> |
| 4 | `LOGOCREATEDDATE`<span class="ty">datetime?</span> | Oluşturulma tarihi (LOGO)<span class="en">Created date (LOGO)</span> |
| 5 | `LOGOCREATEDHOUR`<span class="ty">smallint?</span> | Oluşturulma saati (LOGO)<span class="en">Created hour (LOGO)</span> |
| 6 | `LOGOCREATEDMIN`<span class="ty">smallint?</span> | Oluşturulma dakikası (LOGO)<span class="en">Created minute (LOGO)</span> |
| 7 | `LOGOCREATEDSEC`<span class="ty">smallint?</span> | Oluşturulma saniyesi (LOGO)<span class="en">Created second (LOGO)</span> |
| 8 | `LOGOMODIFIEDDATE`<span class="ty">datetime?</span> | Değiştirilme tarihi (LOGO)<span class="en">Modified date (LOGO)</span> |
| 9 | `LOGOMODIFIEDHOUR`<span class="ty">smallint?</span> | Değiştirilme saati (LOGO)<span class="en">Modified hour (LOGO)</span> |
| 10 | `LOGOMODIFIEDMIN`<span class="ty">smallint?</span> | Değiştirilme dakikası (LOGO)<span class="en">Modified minute (LOGO)</span> |
| 11 | `LOGOMODIFIEDSEC`<span class="ty">smallint?</span> | Değiştirilme saniyesi (LOGO)<span class="en">Modified second (LOGO)</span> |
| 12 | `CRMGUID`<span class="ty">varchar(41)?</span> | Kayıt referansı (CRM)<span class="en">Record reference (CRM)</span> |
| 13 | `CRMCREATEDDATE`<span class="ty">datetime?</span> | Oluşturulma tarihi (CRM)<span class="en">Created date (CRM)</span> |
| 14 | `CRMCREATEDHOUR`<span class="ty">smallint?</span> | Oluşturulma saati (CRM)<span class="en">Created hour (CRM)</span> |
| 15 | `CRMCREATEDMIN`<span class="ty">smallint?</span> | Oluşturulma dakikası (CRM)<span class="en">Created minute (CRM)</span> |
| 16 | `CRMCREATEDSEC`<span class="ty">smallint?</span> | Oluşturulma saniyesi (CRM)<span class="en">Created second (CRM)</span> |
| 17 | `CRMMODIFIEDDATE`<span class="ty">datetime?</span> | Değiştirilme tarihi (CRM)<span class="en">Modified date (CRM)</span> |
| 18 | `CRMMODIFIEDHOUR`<span class="ty">smallint?</span> | Değiştirilme saati (CRM)<span class="en">Modified hour (CRM)</span> |
| 19 | `CRMMODIFIEDMIN`<span class="ty">smallint?</span> | Değiştirilme dakikası (CRM)<span class="en">Modified minute (CRM)</span> |
| 20 | `CRMMODIFIEDSEC`<span class="ty">smallint?</span> | Değiştirilme saniyesi (CRM)<span class="en">Modified second (CRM)</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_MBSCRMRELP_I1 | evet | `LOGICALREF` |
| I021_06_MBSCRMRELP_I2 |  | `LOGOREF`, `RECTYPE` |
| I021_06_MBSCRMRELP_I3 |  | `CRMGUID`, `RECTYPE` |
| I021_06_MBSCRMRELP_I4 |  | `RECTYPE` |
