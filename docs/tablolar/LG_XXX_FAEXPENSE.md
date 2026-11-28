---
hide:
  - navigation
---

# FAEXPENSE

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_FAEXPENSE</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>12</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `FAREGISTREF`<span class="ty">int?</span> | Sabit kıymet kaydı referansı<span class="en">Fixed asset record reference</span> |
| 3 | `FAEXPITEMREF`<span class="ty">int?</span> |  |
| 4 | `FAEXSTFCREF`<span class="ty">int?</span> |  |
| 5 | `FAEXSTLINEREF`<span class="ty">int?</span> |  |
| 6 | `FAEXPTYP`<span class="ty">smallint?</span> |  |
| 7 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 8 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 9 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 10 | `FAEXPBINDDATE`<span class="ty">datetime?</span> |  |
| 11 | `FAEXPFAREGREF`<span class="ty">int?</span> |  |
| 12 | `DEVIR`<span class="ty">smallint?</span> | Devir<span class="en">Carry-over</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_FAEXPENSE_I1 | evet | `LOGICALREF` |
