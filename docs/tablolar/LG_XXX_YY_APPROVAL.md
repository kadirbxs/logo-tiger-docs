---
hide:
  - navigation
---

# APPROVAL

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_APPROVAL</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>94</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `DOCNR`<span class="ty">varchar(25)?</span> | Belge numarası<span class="en">Document number</span> |
| 3 | `GENEXP`<span class="ty">varchar(251)?</span> | Genel açıklama<span class="en">General explanation</span> |
| 4 | `DATE_`<span class="ty">datetime?</span> | Tarih<span class="en">Date</span> |
| 5 | `RECTYPE`<span class="ty">smallint?</span> |  |
| 6 | `STATUS`<span class="ty">smallint?</span> | Durum<span class="en">Status</span> |
| 7 | `APPROVED`<span class="ty">smallint?</span> | Onay durumu<span class="en">Approval status</span> |
| 8 | `TRANSREF`<span class="ty">int?</span> |  |
| 9 | `LINECOUNT`<span class="ty">smallint?</span> |  |
| 10 | `SENDER`<span class="ty">varchar(25)?</span> | Gönderen<span class="en">Sender</span> |
| 11 | `EXPLAIN`<span class="ty">varchar(101)?</span> | Açıklama<span class="en">Explanation</span> |
| 12 | `FILENAME`<span class="ty">varchar(51)?</span> | Dosya adı<span class="en">File name</span> |
| 13 | `TRCODE`<span class="ty">smallint?</span> |  |
| 14 | `DOCREF`<span class="ty">int?</span> | Belge referansı<span class="en">Document reference</span> |
| 15 | `ATTRIBUTE`<span class="ty">smallint?</span> |  |
| 16 | `ERRORCODE`<span class="ty">smallint?</span> | Hata kodu<span class="en">Error code</span> |
| 17 | `TIME`<span class="ty">int?</span> | Zaman<span class="en">Time</span> |
| 18 | `SCROSS`<span class="ty">smallint?</span> |  |
| 19 | `SUBTYPE`<span class="ty">smallint?</span> |  |
| 20 | `DECRYPTED`<span class="ty">smallint?</span> |  |
| 21 | `APPROVERGROUPREF`<span class="ty">int?</span> | Onaylayıcı grup referansı<span class="en">Approver group reference</span> |
| 22 | `CUSTOMDATA1`<span class="ty">varchar(51)?</span> |  |
| 23 | `CUSTOMDATA2`<span class="ty">varchar(51)?</span> |  |
| 24 | `CUSTOMDATA3`<span class="ty">varchar(51)?</span> |  |
| 25 | `CUSTOMDATA4`<span class="ty">varchar(51)?</span> |  |
| 26 | `PLUGID`<span class="ty">smallint?</span> |  |
| 27 | `AUTOPACKREF`<span class="ty">int?</span> |  |
| 28 | `OPTYPE`<span class="ty">smallint?</span> |  |
| 29 | `DISPCOLOR`<span class="ty">smallint?</span> |  |
| 30 | `ARPREF`<span class="ty">int?</span> | Cari hesap referansı<span class="en">Account reference</span> |
| 31 | `ENVELOPETYPE`<span class="ty">smallint?</span> | Zarf türü<span class="en">Envelope type</span> |
| 32 | `CONFIRMRES`<span class="ty">smallint?</span> |  |
| 33 | `PROFILEID`<span class="ty">smallint?</span> |  |
| 34 | `ENVELOPEREF`<span class="ty">int?</span> | Zarf referansı<span class="en">Envelope reference</span> |
| 35 | `RESPCODE`<span class="ty">smallint?</span> |  |
| 36 | `READFLAG`<span class="ty">smallint?</span> | Okundu<span class="en">Read</span> |
| 37 | `GBLABEL`<span class="ty">varchar(101)?</span> | Gönderici birim etiketi<span class="en">Sender unit label</span> |
| 38 | `PKLABEL`<span class="ty">varchar(101)?</span> |  |
| 39 | `APPRFLOWSTAT`<span class="ty">smallint?</span> |  |
| 40 | `APPRFLOWGRP`<span class="ty">smallint?</span> |  |
| 41 | `DOCDATE`<span class="ty">datetime?</span> | Belge tarihi<span class="en">Document date</span> |
| 42 | `DOCTOTAL`<span class="ty">float?</span> | Belge toplamı<span class="en">Document total</span> |
| 43 | `DOCEXPLAIN`<span class="ty">varchar(201)?</span> |  |
| 44 | `APPRFLOWACTION`<span class="ty">smallint?</span> |  |
| 45 | `RESPONSECODE`<span class="ty">smallint?</span> | Yanıt kodu<span class="en">Response code</span> |
| 46 | `RESPONSEDESC`<span class="ty">varchar(256)?</span> | Yanıt açıklaması<span class="en">Response description</span> |
| 47 | `ENVELOPEID`<span class="ty">varchar(41)?</span> | Zarf kimliği<span class="en">Envelope ID</span> |
| 48 | `REFERENCEID`<span class="ty">varchar(41)?</span> |  |
| 49 | `SENDERTITLE`<span class="ty">varchar(201)?</span> |  |
| 50 | `RESPONSESTATUS`<span class="ty">smallint?</span> | Yanıt durumu<span class="en">Response status</span> |
| 51 | `DESPMATCHINGSTAT`<span class="ty">smallint?</span> |  |
| 52 | `EMAILCOUNT`<span class="ty">smallint?</span> | E-posta gönderim sayısı<span class="en">E-mail send count</span> |
| 53 | `SERVERREF`<span class="ty">int?</span> |  |
| 54 | `PRINTCOUNT`<span class="ty">int?</span> | Yazdırılma sayısı<span class="en">Print count</span> |
| 55 | `BRANCH`<span class="ty">smallint?</span> | İşyeri numarası<span class="en">Division (branch) number</span> |
| 56 | `DATATYPE`<span class="ty">smallint?</span> |  |
| 57 | `DATASIZE`<span class="ty">int?</span> |  |
| 58 | `EARCREPREF`<span class="ty">int?</span> | E-Arşiv raporu referansı<span class="en">E-Archive report reference</span> |
| 59 | `OTHERWORKSP`<span class="ty">smallint?</span> |  |
| 60 | `GIBRESPONSE`<span class="ty">smallint?</span> | GİB yanıtı<span class="en">GIB response</span> |
| 61 | `RCVRESPONSE`<span class="ty">smallint?</span> |  |
| 62 | `LIFECYCLE`<span class="ty">smallint?</span> |  |
| 63 | `CURRENTDATE`<span class="ty">datetime?</span> |  |
| 64 | `CURRENTTIME`<span class="ty">int?</span> |  |
| 65 | `CYPHCODE`<span class="ty">varchar(11)?</span> | Yetki kodu<span class="en">Authorization code</span> |
| 66 | `EARCSENDMOD`<span class="ty">smallint?</span> | E-Arşiv gönderim şekli<span class="en">E-Archive sending mode</span> |
| 67 | `CANCELLED`<span class="ty">smallint?</span> | İptal edildi<span class="en">Cancelled</span> |
| 68 | `DOCTAXTOTAL`<span class="ty">float?</span> | Belgenin vergi toplamı<span class="en">Document tax total</span> |
| 69 | `DOCTAXEXCLUSIVETOTAL`<span class="ty">float?</span> | Belgenin vergiler hariç toplamı<span class="en">Document total excluding taxes</span> |
| 70 | `DOCCURRENCY`<span class="ty">varchar(7)?</span> |  |
| 71 | `SECONDKEY`<span class="ty">varchar(51)?</span> |  |
| 72 | `SENDDATE`<span class="ty">datetime?</span> |  |
| 73 | `REPORTNO`<span class="ty">varchar(41)?</span> |  |
| 74 | `REPORTSTAT`<span class="ty">smallint?</span> |  |
| 75 | `REPORTSTATDESC`<span class="ty">varchar(256)?</span> |  |
| 76 | `GENEXP2`<span class="ty">varchar(51)?</span> | Genel açıklama 2<span class="en">General explanation 2</span> |
| 77 | `EDESPUSERTYP`<span class="ty">smallint?</span> |  |
| 78 | `CLRETAILDEF`<span class="ty">varchar(201)?</span> | Perakende müşteri unvanı<span class="en">Retail customer name</span> |
| 79 | `CLRETAILVKN`<span class="ty">varchar(17)?</span> | Perakende müşteri vergi/T.C. kimlik numarası<span class="en">Retail customer tax/national ID number</span> |
| 80 | `CLRETAILEMAIL`<span class="ty">varchar(251)?</span> | Perakende müşteri e-posta adresi<span class="en">Retail customer e-mail address</span> |
| 81 | `DESPSHIPDATE`<span class="ty">int?</span> | İrsaliye sevk tarihi<span class="en">Dispatch shipment date</span> |
| 82 | `DESPSHIPTIME`<span class="ty">int?</span> | İrsaliye sevk saati<span class="en">Dispatch shipment time</span> |
| 83 | `APPROVERUSER`<span class="ty">varchar(21)?</span> | Onaylayan kullanıcı<span class="en">Approver user</span> |
| 84 | `USERNAME`<span class="ty">varchar(21)?</span> | Kullanıcı adı<span class="en">User name</span> |
| 85 | `EDOCTYPE`<span class="ty">smallint?</span> | E-Belge türü<span class="en">E-Document type</span> |
| 86 | `DOCTOTALLOCAL`<span class="ty">float?</span> | Belge toplamı (yerel para birimi)<span class="en">Document total (local currency)</span> |
| 87 | `DEPARTMENT`<span class="ty">smallint?</span> | Bölüm numarası<span class="en">Department number</span> |
| 88 | `FACTORY`<span class="ty">smallint?</span> | Fabrika numarası<span class="en">Factory number</span> |
| 89 | `WAREHOUSE`<span class="ty">smallint?</span> | Ambar numarası<span class="en">Warehouse number</span> |
| 90 | `TEMPCODE`<span class="ty">varchar(101)?</span> |  |
| 91 | `EINVOICETYP`<span class="ty">smallint?</span> | E-Fatura tipi<span class="en">E-Invoice type</span> |
| 92 | `LDATA`<span class="ty">image?</span> | İkili veri içeriği<span class="en">Binary data content</span> |
| 93 | `MAPPINGBRFRM`<span class="ty">smallint?</span> |  |
| 94 | `FICHENO`<span class="ty">varchar(17)?</span> | Fiş numarası<span class="en">Voucher number</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_APPROVAL_I1 | evet | `LOGICALREF` |
| I021_06_APPROVAL_I10 |  | `FILENAME` |
| I021_06_APPROVAL_I11 |  | `OPTYPE`, `FILENAME`, `ENVELOPEID` |
| I021_06_APPROVAL_I12 |  | `ENVELOPEREF` |
| I021_06_APPROVAL_I13 |  | `DOCNR` |
| I021_06_APPROVAL_I14 |  | `TRANSREF` |
| I021_06_APPROVAL_I15 |  | `CURRENTDATE` |
| I021_06_APPROVAL_I2 |  | `RECTYPE`, `FILENAME` |
| I021_06_APPROVAL_I3 |  | `RECTYPE`, `TRCODE` |
| I021_06_APPROVAL_I4 |  | `CUSTOMDATA1` |
| I021_06_APPROVAL_I5 |  | `CUSTOMDATA2` |
| I021_06_APPROVAL_I8 |  | `OPTYPE`, `STATUS` |
| I021_06_APPROVAL_I9 |  | `RECTYPE`, `STATUS`, `OPTYPE` |
