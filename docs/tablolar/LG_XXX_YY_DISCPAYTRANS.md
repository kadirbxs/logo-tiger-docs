---
hide:
  - navigation
---

# DISCPAYTRANS

<p class="lede">Ödeme hareketi indirim kayıtları<span class="en">Payment transaction discount records</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_DISCPAYTRANS</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>14</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `PAYTRANREF`<span class="ty">int?</span> | KSLINES LOGICALREF |
| 3 | `CARDREF`<span class="ty">int?</span> | KSCARD LOGICALREF |
| 4 | `TRCODE`<span class="ty">smallint?</span> | Hareket türü<span class="en">Transaction type</span> |
| 5 | `MODULENR`<span class="ty">smallint?</span> | Kart modül numarası<span class="en">Card module number</span> |
| 6 | `TSIGN`<span class="ty">smallint?</span> | Borç/Alacak işareti<span class="en">Debit / credit sign</span> |
| 7 | `FICHEREF`<span class="ty">int?</span> | Fiş referansı<span class="en">Voucher reference</span> |
| 8 | `FICHELINEREF`<span class="ty">int?</span> | Fiş satırı referansı<span class="en">Voucher line reference</span> |
| 9 | `DISCRATE`<span class="ty">float?</span> | İndirim oranı<span class="en">Discount rate</span> |
| 10 | `DISCDUEDATE`<span class="ty">datetime?</span> | Geçerlilik tarihi<span class="en">Validity date</span> |
| 11 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 12 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 13 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 14 | `WFSTATUS`<span class="ty">int?</span> | İş akışı durumu<span class="en">Workflow status</span> |

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `PAYTRANREF` | [KSLINES](LG_XXX_YY_KSLINES.md) | `LOGICALREF` |  |
| `CARDREF` | [KSCARD](LG_XXX_KSCARD.md) | `LOGICALREF` |  |
| `FICHEREF` | [INVOICE](LG_XXX_YY_INVOICE.md) | `LOGICALREF` | MODULENR=4 and TRCODE=INVOICE.TRCODE |
| `FICHEREF` | [CLFLINE](LG_XXX_YY_CLFLINE.md) | `LOGICALREF` | MODULENR=5 AND TRCODE=CLFLINE.TRCODE |
| `FICHEREF` | [CSROLL](LG_XXX_YY_CSROLL.md) | `LOGICALREF` | MODULENR=6 AND TRCODE=CSROLL.TRCODE |
| `FICHEREF` | [BNFLINE](LG_XXX_YY_BNFLINE.md) | `LOGICALREF` | MODULENR=7 |
| `FICHEREF` | [KSLINES](LG_XXX_YY_KSLINES.md) | `LOGICALREF` | MODULENR=10 |
| `FICHELINEREF` | [CSTRANS](LG_XXX_YY_CSTRANS.md) | `LOGICALREF` | MODULENR=6 |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_DISCPAYTRANS_I1 | evet | `LOGICALREF` |
