---
hide:
  - navigation
---

# APPPARAM

<p class="lede">Kullanıcı bazında uygulama görünüm parametreleri<span class="en">Per-user application display parameters</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_APPPARAM</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>18</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `USERNR`<span class="ty">smallint?</span> | Kullanıcı numarası<span class="en">User number</span> |
| 3 | `TOPTENTYPE`<span class="ty">smallint?</span> |  |
| 4 | `TOPTENINTERVAL`<span class="ty">float?</span> |  |
| 5 | `ITEMTREEVIEW`<span class="ty">smallint?</span> |  |
| 6 | `CLTREEVIEW`<span class="ty">smallint?</span> |  |
| 7 | `BDGTTREEVIEW`<span class="ty">smallint?</span> |  |
| 8 | `PAYDATETYPE`<span class="ty">smallint?</span> |  |
| 9 | `ITMCHARVIEW`<span class="ty">smallint?</span> |  |
| 10 | `VARCHARVIEW`<span class="ty">smallint?</span> |  |
| 11 | `ITMLIVEAPPLY`<span class="ty">smallint?</span> |  |
| 12 | `VARLIVEAPPLY`<span class="ty">smallint?</span> |  |
| 13 | `SRVTREEVIEW`<span class="ty">smallint?</span> |  |
| 14 | `BTTMCUSTGRPH`<span class="ty">smallint?</span> |  |
| 15 | `GNRLSALESGRPH`<span class="ty">smallint?</span> |  |
| 16 | `BTTMCLGRPH`<span class="ty">smallint?</span> |  |
| 17 | `BTTMSPRDTGRPH`<span class="ty">smallint?</span> |  |
| 18 | `BTTMPPRDTGRPH`<span class="ty">smallint?</span> |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_APPPARAM_I1 | evet | `LOGICALREF` |
| I021_APPPARAM_I2 | evet | `USERNR` |
