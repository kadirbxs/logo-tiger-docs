---
hide:
  - navigation
---

# UETDSCARGOINFO

<p class="lede">U-ETDS yük bilgileri<span class="en">U-ETDS cargo information</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_UETDSCARGOINFO</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>35</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `VOYAGEREF`<span class="ty">int?</span> | Sefer referansı<span class="en">Voyage reference</span> |
| 3 | `TRANSPORTTYPE`<span class="ty">smallint?</span> |  |
| 4 | `LOADCNTRYCODE`<span class="ty">varchar(9)?</span> | Yükleme ülkesi kodu<span class="en">Loading country code</span> |
| 5 | `LOADCNTRYDEF`<span class="ty">varchar(51)?</span> | Yükleme ülkesi adı<span class="en">Loading country name</span> |
| 6 | `LOADCITYCODE`<span class="ty">varchar(9)?</span> | Yükleme ili kodu<span class="en">Loading province code</span> |
| 7 | `LOADCITYDEF`<span class="ty">varchar(51)?</span> | Yükleme ili adı<span class="en">Loading province name</span> |
| 8 | `LOADDSTRCTCODE`<span class="ty">varchar(9)?</span> | Yükleme ilçesi kodu<span class="en">Loading district code</span> |
| 9 | `LOADDSTRCTDEF`<span class="ty">varchar(51)?</span> | Yükleme ilçesi adı<span class="en">Loading district name</span> |
| 10 | `UNLOADCNTRYCODE`<span class="ty">varchar(9)?</span> | Boşaltma ülkesi kodu<span class="en">Unloading country code</span> |
| 11 | `UNLOADCNTRYDEF`<span class="ty">varchar(51)?</span> | Boşaltma ülkesi adı<span class="en">Unloading country name</span> |
| 12 | `UNLOADCITYCODE`<span class="ty">varchar(9)?</span> | Boşaltma ili kodu<span class="en">Unloading city code</span> |
| 13 | `UNLOADCITYDEF`<span class="ty">varchar(51)?</span> | Boşaltma ili adı<span class="en">Unloading city name</span> |
| 14 | `UNLOADDSTRCTCODE`<span class="ty">varchar(9)?</span> | Boşaltma ilçesi kodu<span class="en">Unloading district code</span> |
| 15 | `UNLOADDSTRCTDEF`<span class="ty">varchar(51)?</span> | Boşaltma ilçesi adı<span class="en">Unloading district name</span> |
| 16 | `LOADDATE`<span class="ty">datetime?</span> | Yükleme tarihi<span class="en">Loading date</span> |
| 17 | `LOADTIME`<span class="ty">int?</span> | Yükleme saati<span class="en">Loading time</span> |
| 18 | `UNLOADDATE`<span class="ty">datetime?</span> | Boşaltma tarihi<span class="en">Unloading date</span> |
| 19 | `UNLOADTIME`<span class="ty">int?</span> | Boşaltma saati<span class="en">Unloading time</span> |
| 20 | `LOADTYPE`<span class="ty">varchar(5)?</span> | Yük cinsi kodu<span class="en">Cargo type code</span> |
| 21 | `LOADTYPEDEF`<span class="ty">varchar(256)?</span> | Yük cinsi açıklaması<span class="en">Cargo type description</span> |
| 22 | `LOADAMOUNT`<span class="ty">float?</span> | Yük miktarı<span class="en">Cargo quantity</span> |
| 23 | `LOADUNIT`<span class="ty">varchar(5)?</span> | Yük birimi<span class="en">Cargo unit</span> |
| 24 | `TRANSPORTMODE`<span class="ty">smallint?</span> |  |
| 25 | `UNCODE`<span class="ty">varchar(9)?</span> | UN numarası (tehlikeli madde)<span class="en">UN number (dangerous goods)</span> |
| 26 | `UNDEF`<span class="ty">varchar(256)?</span> | UN numarası açıklaması (tehlikeli madde)<span class="en">UN number description (dangerous goods)</span> |
| 27 | `SENDERTITLE`<span class="ty">varchar(256)?</span> | Gönderici unvanı<span class="en">Sender title</span> |
| 28 | `SENDERTAXNO`<span class="ty">varchar(12)?</span> | Gönderici vergi numarası<span class="en">Sender tax number</span> |
| 29 | `BUYERTITLE`<span class="ty">varchar(256)?</span> | Alıcı unvanı<span class="en">Buyer title</span> |
| 30 | `BUYERTAXNO`<span class="ty">varchar(12)?</span> | Alıcı vergi numarası<span class="en">Buyer tax number</span> |
| 31 | `FIRMCARGONO`<span class="ty">varchar(31)?</span> |  |
| 32 | `LINEEXP`<span class="ty">varchar(256)?</span> | Satır açıklaması<span class="en">Line description</span> |
| 33 | `CARGOID`<span class="ty">varchar(31)?</span> |  |
| 34 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 35 | `LINENR`<span class="ty">smallint?</span> | Satır numarası<span class="en">Line number</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_UETDSCARGOINFO_I1 | evet | `LOGICALREF` |
