---
hide:
  - navigation
---

# CRDACREF

<p class="lede">Kart muhasebe hesap bağlantıları<span class="en">Card GL account links</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_CRDACREF</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>10</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `TRCODE`<span class="ty">smallint?</span> | Kart türü<span class="en">Card type</span> |
| 3 | `CARDREF`<span class="ty">int?</span> | Cari hesap kartı referansı<span class="en">Account receivable / payable card reference</span> |
| 4 | `TYP`<span class="ty">smallint?</span> | Hareket türü<span class="en">Transaction type</span> |
| 5 | `ACCOUNTREF`<span class="ty">int?</span> | Muhasebe hesabı referansı<span class="en">GL account reference</span> |
| 6 | `CENTERREF`<span class="ty">int?</span> | Masraf merkezi referansı<span class="en">Cost center reference</span> |
| 7 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 8 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 9 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 10 | `PROJECTREF`<span class="ty">int?</span> | Proje referansı<span class="en">Project reference</span> |

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `CARDREF` | [ITEMS](LG_XXX_ITEMS.md) | `LOGICALREF` | TRCODE=1 |
| `CARDREF` | [SRVCARD](LG_XXX_SRVCARD.md) | `LOGICALREF` | TRCODE=3,4 |
| `CARDREF` | [CLCARD](LG_XXX_CLCARD.md) | `LOGICALREF` | TRCODE=5 |
| `CARDREF` | [KSCARD](LG_XXX_KSCARD.md) | `LOGICALREF` | TRCODE=8 |
| `CARDREF` | [PRCARDS](LG_XXX_PRCARDS.md) | `LOGICALREF` | TRCODE=9,10 |
| `CARDREF` | [DECARDS](LG_XXX_DECARDS.md) | `LOGICALREF` | TRCODE=11,12,13,14 |
| `ACCOUNTREF` | [EMUHACC](LG_XXX_EMUHACC.md) | `LOGICALREF` |  |
| `CENTERREF` | [EMCENTER](LG_XXX_EMCENTER.md) | `LOGICALREF` |  |
| `PROJECTREF` | [PROJECT](LG_XXX_PROJECT.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_CRDACREF_I1 | evet | `LOGICALREF` |
| I021_CRDACREF_I2 | evet | `TRCODE`, `CARDREF`, `TYP` |
