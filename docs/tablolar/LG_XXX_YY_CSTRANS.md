---
hide:
  - navigation
---

# CSTRANS

<p class="lede">Çek/senet hareketleri<span class="en">Cheque/promissory note transactions</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_CSTRANS</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>35</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `DATE_`<span class="ty">datetime?</span> | Tarih<span class="en">Date</span> |
| 3 | `CSREF`<span class="ty">int?</span> | Çek / senet kartı referansı<span class="en">Check / P. note card reference</span> |
| 4 | `ROLLREF`<span class="ty">int?</span> | Bordro referansı<span class="en">Roll reference</span> |
| 5 | `TRCODE`<span class="ty">smallint?</span> | Hareket türü<span class="en">Transaction type</span> |
| 6 | `ACCOUNTED`<span class="ty">smallint?</span> | Muhasebeleştirildi<span class="en">Posted to accounting</span> |
| 7 | `DEVIR`<span class="ty">smallint?</span> | Devir kaydı<span class="en">Carried-over record</span> |
| 8 | `STATUS`<span class="ty">smallint?</span> | Durum<span class="en">Status</span> |
| 9 | `CARDMD`<span class="ty">smallint?</span> | Kart modül numarası<span class="en">Card module number</span> |
| 10 | `CARDREF`<span class="ty">int?</span> | Cari hesap ya da banka hesabı referansı<span class="en">AR/AP account or bank account reference</span> |
| 11 | `STATNO`<span class="ty">smallint?</span> | Statü numarası<span class="en">Status number</span> |
| 12 | `LINENO_`<span class="ty">smallint?</span> | Bordro satır numarası<span class="en">Roll line number</span> |
| 13 | `ACCREF`<span class="ty">int?</span> | Muhasebe hesabı referansı<span class="en">GL account reference</span> |
| 14 | `COSTREF`<span class="ty">int?</span> | Masraf merkezi referansı<span class="en">Cost center reference</span> |
| 15 | `CRSACCREF`<span class="ty">int?</span> | Karşı muhasebe hesabı referansı<span class="en">Contra GL account reference</span> |
| 16 | `CRSCOSTREF`<span class="ty">int?</span> | Karşı masraf merkezi referansı<span class="en">Contra cost center reference</span> |
| 17 | `FROMCASH`<span class="ty">smallint?</span> | Kasadan<span class="en">Processed from cash register</span> |
| 18 | `CANCELLED`<span class="ty">smallint?</span> | İptal edildi<span class="en">Cancelled</span> |
| 19 | `LINEEXCTYP`<span class="ty">smallint?</span> |  |
| 20 | `OPSTAT`<span class="ty">smallint?</span> | Hareket durumu<span class="en">Transaction status</span> |
| 21 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 22 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 23 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 24 | `PROVLNACCREF`<span class="ty">int?</span> |  |
| 25 | `PROVLNCOSTREF`<span class="ty">int?</span> |  |
| 26 | `AFFECTCOLLATRL`<span class="ty">smallint?</span> | Teminat riskini etkiler<span class="en">Affects collateral risk</span> |
| 27 | `AFFECTRISK`<span class="ty">smallint?</span> | Riski etkiler<span class="en">Affects risk</span> |
| 28 | `ORGLOGOID`<span class="ty">varchar(25)?</span> |  |
| 29 | `USEGIRORATE`<span class="ty">smallint?</span> |  |
| 30 | `FROMBANK`<span class="ty">smallint?</span> | Bankadan<span class="en">From bank</span> |
| 31 | `USERAISEDVAL`<span class="ty">smallint?</span> |  |
| 32 | `CLACCREF`<span class="ty">int?</span> | Cari hesap muhasebe hesabı referansı<span class="en">Account's GL account reference</span> |
| 33 | `CLCOSTREF`<span class="ty">int?</span> | Cari hesap masraf merkezi referansı<span class="en">AR/AP account cost center reference</span> |
| 34 | `GUID`<span class="ty">varchar(37)?</span> | Kaydın genel benzersiz kimliği<span class="en">Globally unique record identifier</span> |
| 35 | `BNCREREF`<span class="ty">int?</span> |  |

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `CSREF` | [CSCARD](LG_XXX_YY_CSCARD.md) | `LOGICALREF` |  |
| `ROLLREF` | [CSROLL](LG_XXX_YY_CSROLL.md) | `LOGICALREF` |  |
| `CARDREF` | [CLCARD](LG_XXX_CLCARD.md) | `LOGICALREF` | TRCODE=01, 02, 03, 04, 09, 10, 11, 12 |
| `CARDREF` | [BANKACC](LG_XXX_BANKACC.md) | `LOGICALREF` | TRCODE=05, 06, 07, 08, |
| `ACCREF` | [EMUHACC](LG_XXX_EMUHACC.md) | `LOGICALREF` |  |
| `COSTREF` | [EMCENTER](LG_XXX_EMCENTER.md) | `LOGICALREF` |  |
| `CRSACCREF` | [EMUHACC](LG_XXX_EMUHACC.md) | `LOGICALREF` |  |
| `CRSCOSTREF` | [EMCENTER](LG_XXX_EMCENTER.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_CSTRANS_I1 | evet | `LOGICALREF` |
| I021_06_CSTRANS_I2 |  | `CSREF`, `STATNO` |
| I021_06_CSTRANS_I3 |  | `ROLLREF`, `LINENO_` |
| I021_06_CSTRANS_I4 |  | `DATE_` |
