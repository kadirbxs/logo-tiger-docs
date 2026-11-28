---
hide:
  - navigation
---

# L_LBSLOADGRPRIGHTS

<dl class="facts">
<div><dt>Tam ad</dt><dd>L_LBSLOADGRPRIGHTS</dd></div>
<div><dt>Kapsam</dt><dd>Sistem</dd></div>
<div><dt>Alan</dt><dd>4</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `GRPNR`<span class="ty">int?</span> | Kullanıcı grubu numarası<span class="en">User group number</span> |
| 3 | `DLLNM`<span class="ty">varchar(31)?</span> |  |
| 4 | `STATUS`<span class="ty">smallint?</span> | Durum<span class="en">Status</span> |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| LBSLOADGRPRIGHTS_I1 | evet | `LOGICALREF` |
