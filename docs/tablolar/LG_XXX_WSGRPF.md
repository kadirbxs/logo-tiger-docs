---
hide:
  - navigation
---

# WSGRPF

<p class="lede">İş istasyonu grupları<span class="en">Workstation groups</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_WSGRPF</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>34</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `CODE`<span class="ty">varchar(25)?</span> | İş istasyonu grup kodu<span class="en">Workstation group code</span> |
| 3 | `NAME`<span class="ty">varchar(51)?</span> | İş istasyonu grup açıklaması<span class="en">Workstation group description</span> |
| 4 | `SPECODE`<span class="ty">varchar(11)?</span> | Özel kod<span class="en">Special code</span> |
| 5 | `CYPHCODE`<span class="ty">varchar(11)?</span> | Yetki kodu<span class="en">Authorization code</span> |
| 6 | `FACTORYNR`<span class="ty">smallint?</span> | Fabrika numarası<span class="en">Factory number</span> |
| 7 | `APPROVED`<span class="ty">smallint?</span> | Onay bilgisi<span class="en">Approval info</span> |
| 8 | `OPERATIONTIME`<span class="ty">float?</span> | Günlük çalışma saati<span class="en">Daily work hour</span> |
| 9 | `HOURLYSTDCOST`<span class="ty">float?</span> | Saatlik maliyet<span class="en">Hourly cost</span> |
| 10 | `HOURLYSTDRPCOST`<span class="ty">float?</span> | Saatlik maliyet (RD)<span class="en">Hourly cost (reporting currency)</span> |
| 11 | `ACCOUNTREF`<span class="ty">int?</span> | Muhasebe hesabı referansı<span class="en">GL account reference</span> |
| 12 | `CENTERREF`<span class="ty">int?</span> | Masraf merkezi referansı<span class="en">Cost center reference</span> |
| 13 | `ACTIVE`<span class="ty">smallint?</span> | Kullanım durumu<span class="en">Usage status</span> |
| 14 | `CAPIBLOCK_CREATEDBY`<span class="ty">smallint?</span> | Kaydı oluşturan kullanıcı<span class="en">User who created the record</span> |
| 15 | `CAPIBLOCK_CREADEDDATE`<span class="ty">datetime?</span> | Oluşturma tarihi<span class="en">Creation date</span> |
| 16 | `CAPIBLOCK_CREATEDHOUR`<span class="ty">smallint?</span> | Oluşturma saati<span class="en">Creation hour</span> |
| 17 | `CAPIBLOCK_CREATEDMIN`<span class="ty">smallint?</span> | Oluşturma dakikası<span class="en">Creation minute</span> |
| 18 | `CAPIBLOCK_CREATEDSEC`<span class="ty">smallint?</span> | Oluşturma saniyesi<span class="en">Creation second</span> |
| 19 | `CAPIBLOCK_MODIFIEDBY`<span class="ty">smallint?</span> | Kaydı son değiştiren kullanıcı<span class="en">User who last modified the record</span> |
| 20 | `CAPIBLOCK_MODIFIEDDATE`<span class="ty">datetime?</span> | Son değişiklik tarihi<span class="en">Last modification date</span> |
| 21 | `CAPIBLOCK_MODIFIEDHOUR`<span class="ty">smallint?</span> | Son değişiklik saati<span class="en">Last modification hour</span> |
| 22 | `CAPIBLOCK_MODIFIEDMIN`<span class="ty">smallint?</span> | Son değişiklik dakikası<span class="en">Last modification minute</span> |
| 23 | `CAPIBLOCK_MODIFIEDSEC`<span class="ty">smallint?</span> | Son değişiklik saniyesi<span class="en">Last modification second</span> |
| 24 | `TEXTINC`<span class="ty">smallint?</span> | Ek açıklama (metin) var<span class="en">Has attached text</span> |
| 25 | `IMAGEINC`<span class="ty">smallint?</span> | Resim içeriyor<span class="en">Contains image</span> |
| 26 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 27 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 28 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 29 | `WFSTATUS`<span class="ty">int?</span> | İş akışı durumu<span class="en">Workflow status</span> |
| 30 | `HOURDIFFACCREF`<span class="ty">int?</span> | Zaman farkı muhasebe hesabı referansı<span class="en">Time difference GL account reference</span> |
| 31 | `HOURDIFFCENTER`<span class="ty">int?</span> | Zaman farkı masraf merkezi referansı<span class="en">Time difference cost center reference</span> |
| 32 | `PAYDIFFACCREF`<span class="ty">int?</span> | Ödeme farkları muhasebe hesabı referansı<span class="en">Payment differences account reference</span> |
| 33 | `PAYDIFFCENTER`<span class="ty">int?</span> | Ödeme farkları masraf merkezi referansı<span class="en">Payment differences cost center reference</span> |
| 34 | `GUID`<span class="ty">varchar(37)?</span> | Kaydın genel benzersiz kimliği<span class="en">Globally unique record identifier</span> |

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `ACCOUNTREF` | [EMUHACC](LG_XXX_EMUHACC.md) | `LOGICALREF` |  |
| `CENTERREF` | [EMCENTER](LG_XXX_EMCENTER.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_WSGRPF_I1 | evet | `LOGICALREF` |
| I021_WSGRPF_I2 | evet | `CODE` |
| I021_WSGRPF_I3 |  | `NAME` |
| I021_WSGRPF_I4 | evet | `ACTIVE`, `CODE` |
| I021_WSGRPF_I5 |  | `ACTIVE`, `NAME` |
