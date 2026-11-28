---
hide:
  - navigation
---

# MBLINFOUSER

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_MBLINFOUSER</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>10</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `USERTYPE`<span class="ty">smallint?</span> |  |
| 3 | `CARDREF`<span class="ty">int?</span> |  |
| 4 | `NAME`<span class="ty">varchar(201)?</span> | Adı<span class="en">Name</span> |
| 5 | `SURNAME`<span class="ty">varchar(51)?</span> | Soyadı<span class="en">Surname</span> |
| 6 | `PHONENUMBER`<span class="ty">varchar(31)?</span> | Telefon numarası<span class="en">Phone number</span> |
| 7 | `SPECODE`<span class="ty">varchar(11)?</span> | Özel kod<span class="en">Special code</span> |
| 8 | `CYPHCODE`<span class="ty">varchar(11)?</span> | Yetki kodu<span class="en">Authorization code</span> |
| 9 | `MBLTYPE`<span class="ty">int?</span> |  |
| 10 | `TCKNO`<span class="ty">varchar(16)?</span> | T.C. kimlik numarası<span class="en">Turkish ID number</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_MBLINFOUSER_I1 | evet | `LOGICALREF` |
