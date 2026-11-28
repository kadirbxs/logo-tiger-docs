---
hide:
  - navigation
---

# PRCARDS

<p class="lede">Promosyon kartları<span class="en">Promotion cards</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_PRCARDS</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>333</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `CODE`<span class="ty">varchar(17)?</span> | Promosyon kartı kodu<span class="en">Promotion card code</span> |
| 3 | `DEFINITION_`<span class="ty">varchar(51)?</span> | Promosyon kartı açıklaması<span class="en">Promotion card description</span> |
| 4 | `SPECODE`<span class="ty">varchar(11)?</span> | Özel kod<span class="en">Special code</span> |
| 5 | `CYPHCODE`<span class="ty">varchar(11)?</span> | Yetki kodu<span class="en">Authorization code</span> |
| 6 | `CARDTYPE`<span class="ty">smallint?</span> | Kart türü<span class="en">Card type</span> |
| 7 | `STOCKREF`<span class="ty">int?</span> | Malzeme kartı referansı<span class="en">Item card reference</span> |
| 8 | `MTRLTYPE`<span class="ty">smallint?</span> | Malzeme türü<span class="en">Item type</span> |
| 9 | `BEGDATE`<span class="ty">datetime?</span> | Başlangıç tarihi<span class="en">Start date</span> |
| 10 | `ENDDATE`<span class="ty">datetime?</span> | Bitiş tarihi<span class="en">End date</span> |
| 11 | `COUNTER`<span class="ty">int?</span> | Sayaç<span class="en">Counter</span> |
| 12 | `PRICE`<span class="ty">float?</span> | Fiyat<span class="en">Price</span> |
| 13 | `PROMLINES1_STOCKREF`<span class="ty">int?</span> | Malzeme kartı referansı<span class="en">Item card reference</span> |
| 14 | `PROMLINES1_FORMULA`<span class="ty">varchar(81)?</span> | Formül<span class="en">Formula</span> |
| 15 | `PROMLINES1_PRICE`<span class="ty">float?</span> | Fiyat<span class="en">Price</span> |
| 16 | `PROMLINES1_RNDVAL`<span class="ty">float?</span> | Yuvarlama tabanı<span class="en">Rounding base</span> |
| 17 | `PROMLINES1_UOMREF`<span class="ty">int?</span> | Birim referansı<span class="en">Unit reference</span> |
| 18 | `PROMLINES1_SITEID`<span class="ty">smallint?</span> | Veri merkezi<span class="en">Data processing site</span> |
| 19 | `PROMLINES1_RECSTATUS`<span class="ty">smallint?</span> | Kayıt durumu<span class="en">Record status</span> |
| 20 | `PROMLINES1_ORGLOGICREF`<span class="ty">int?</span> | Orijinal kayıt referansı<span class="en">Original record reference</span> |
| 21 | `PROMLINES1_WFSTATUS`<span class="ty">int?</span> | Kullanımda değil<span class="en">Not in use</span> |
| 22 | `PROMLINES1_VARIANTREF`<span class="ty">int?</span> | Promosyon satırı 1 varyant referansı<span class="en">Promotion line 1 variant reference</span> |
| 23 | `PROMLINES2_STOCKREF`<span class="ty">int?</span> | Malzeme kartı referansı<span class="en">Item card reference</span> |
| 24 | `PROMLINES2_FORMULA`<span class="ty">varchar(81)?</span> | Formül<span class="en">Formula</span> |
| 25 | `PROMLINES2_PRICE`<span class="ty">float?</span> | Fiyat<span class="en">Price</span> |
| 26 | `PROMLINES2_RNDVAL`<span class="ty">float?</span> | Yuvarlama tabanı<span class="en">Rounding base</span> |
| 27 | `PROMLINES2_UOMREF`<span class="ty">int?</span> | Birim referansı<span class="en">Unit reference</span> |
| 28 | `PROMLINES2_SITEID`<span class="ty">smallint?</span> | Veri merkezi<span class="en">Data processing site</span> |
| 29 | `PROMLINES2_RECSTATUS`<span class="ty">smallint?</span> | Kayıt durumu<span class="en">Record status</span> |
| 30 | `PROMLINES2_ORGLOGICREF`<span class="ty">int?</span> | Orijinal kayıt referansı<span class="en">Original record reference</span> |
| 31 | `PROMLINES2_WFSTATUS`<span class="ty">int?</span> | Kullanımda değil<span class="en">Not in use</span> |
| 32 | `PROMLINES2_VARIANTREF`<span class="ty">int?</span> | Promosyon satırı 2 varyant referansı<span class="en">Promotion line 2 variant reference</span> |
| 33 | `PROMLINES3_STOCKREF`<span class="ty">int?</span> | Malzeme kartı referansı<span class="en">Item card reference</span> |
| 34 | `PROMLINES3_FORMULA`<span class="ty">varchar(81)?</span> | Formül<span class="en">Formula</span> |
| 35 | `PROMLINES3_PRICE`<span class="ty">float?</span> | Fiyat<span class="en">Price</span> |
| 36 | `PROMLINES3_RNDVAL`<span class="ty">float?</span> | Yuvarlama tabanı<span class="en">Rounding base</span> |
| 37 | `PROMLINES3_UOMREF`<span class="ty">int?</span> | Birim referansı<span class="en">Unit reference</span> |
| 38 | `PROMLINES3_SITEID`<span class="ty">smallint?</span> | Veri merkezi<span class="en">Data processing site</span> |
| 39 | `PROMLINES3_RECSTATUS`<span class="ty">smallint?</span> | Kayıt durumu<span class="en">Record status</span> |
| 40 | `PROMLINES3_ORGLOGICREF`<span class="ty">int?</span> | Orijinal kayıt referansı<span class="en">Original record reference</span> |
| 41 | `PROMLINES3_WFSTATUS`<span class="ty">int?</span> | Kullanımda değil<span class="en">Not in use</span> |
| 42 | `PROMLINES3_VARIANTREF`<span class="ty">int?</span> | Promosyon satırı 3 varyant referansı<span class="en">Promotion line 3 variant reference</span> |
| 43 | `PROMLINES4_STOCKREF`<span class="ty">int?</span> | Malzeme kartı referansı<span class="en">Item card reference</span> |
| 44 | `PROMLINES4_FORMULA`<span class="ty">varchar(81)?</span> | Formül<span class="en">Formula</span> |
| 45 | `PROMLINES4_PRICE`<span class="ty">float?</span> | Fiyat<span class="en">Price</span> |
| 46 | `PROMLINES4_RNDVAL`<span class="ty">float?</span> | Yuvarlama tabanı<span class="en">Rounding base</span> |
| 47 | `PROMLINES4_UOMREF`<span class="ty">int?</span> | Birim referansı<span class="en">Unit reference</span> |
| 48 | `PROMLINES4_SITEID`<span class="ty">smallint?</span> | Veri merkezi<span class="en">Data processing site</span> |
| 49 | `PROMLINES4_RECSTATUS`<span class="ty">smallint?</span> | Kayıt durumu<span class="en">Record status</span> |
| 50 | `PROMLINES4_ORGLOGICREF`<span class="ty">int?</span> | Orijinal kayıt referansı<span class="en">Original record reference</span> |
| 51 | `PROMLINES4_WFSTATUS`<span class="ty">int?</span> | Kullanımda değil<span class="en">Not in use</span> |
| 52 | `PROMLINES4_VARIANTREF`<span class="ty">int?</span> | Promosyon satırı 4 varyant referansı<span class="en">Promotion line 4 variant reference</span> |
| 53 | `PROMLINES5_STOCKREF`<span class="ty">int?</span> | Malzeme kartı referansı<span class="en">Item card reference</span> |
| 54 | `PROMLINES5_FORMULA`<span class="ty">varchar(81)?</span> | Formül<span class="en">Formula</span> |
| 55 | `PROMLINES5_PRICE`<span class="ty">float?</span> | Fiyat<span class="en">Price</span> |
| 56 | `PROMLINES5_RNDVAL`<span class="ty">float?</span> | Yuvarlama tabanı<span class="en">Rounding base</span> |
| 57 | `PROMLINES5_UOMREF`<span class="ty">int?</span> | Birim referansı<span class="en">Unit reference</span> |
| 58 | `PROMLINES5_SITEID`<span class="ty">smallint?</span> | Veri merkezi<span class="en">Data processing site</span> |
| 59 | `PROMLINES5_RECSTATUS`<span class="ty">smallint?</span> | Kayıt durumu<span class="en">Record status</span> |
| 60 | `PROMLINES5_ORGLOGICREF`<span class="ty">int?</span> | Orijinal kayıt referansı<span class="en">Original record reference</span> |
| 61 | `PROMLINES5_WFSTATUS`<span class="ty">int?</span> | Kullanımda değil<span class="en">Not in use</span> |
| 62 | `PROMLINES5_VARIANTREF`<span class="ty">int?</span> | Promosyon satırı 5 varyant referansı<span class="en">Promotion line 5 variant reference</span> |
| 63 | `PROMLINES6_STOCKREF`<span class="ty">int?</span> | Malzeme kartı referansı<span class="en">Item card reference</span> |
| 64 | `PROMLINES6_FORMULA`<span class="ty">varchar(81)?</span> | Formül<span class="en">Formula</span> |
| 65 | `PROMLINES6_PRICE`<span class="ty">float?</span> | Fiyat<span class="en">Price</span> |
| 66 | `PROMLINES6_RNDVAL`<span class="ty">float?</span> | Yuvarlama tabanı<span class="en">Rounding base</span> |
| 67 | `PROMLINES6_UOMREF`<span class="ty">int?</span> | Birim referansı<span class="en">Unit reference</span> |
| 68 | `PROMLINES6_SITEID`<span class="ty">smallint?</span> | Veri merkezi<span class="en">Data processing site</span> |
| 69 | `PROMLINES6_RECSTATUS`<span class="ty">smallint?</span> | Kayıt durumu<span class="en">Record status</span> |
| 70 | `PROMLINES6_ORGLOGICREF`<span class="ty">int?</span> | Orijinal kayıt referansı<span class="en">Original record reference</span> |
| 71 | `PROMLINES6_WFSTATUS`<span class="ty">int?</span> | Kullanımda değil<span class="en">Not in use</span> |
| 72 | `PROMLINES6_VARIANTREF`<span class="ty">int?</span> | Promosyon satırı 6 varyant referansı<span class="en">Promotion line 6 variant reference</span> |
| 73 | `PROMLINES7_STOCKREF`<span class="ty">int?</span> | Malzeme kartı referansı<span class="en">Item card reference</span> |
| 74 | `PROMLINES7_FORMULA`<span class="ty">varchar(81)?</span> | Formül<span class="en">Formula</span> |
| 75 | `PROMLINES7_PRICE`<span class="ty">float?</span> | Fiyat<span class="en">Price</span> |
| 76 | `PROMLINES7_RNDVAL`<span class="ty">float?</span> | Yuvarlama tabanı<span class="en">Rounding base</span> |
| 77 | `PROMLINES7_UOMREF`<span class="ty">int?</span> | Birim referansı<span class="en">Unit reference</span> |
| 78 | `PROMLINES7_SITEID`<span class="ty">smallint?</span> | Veri merkezi<span class="en">Data processing site</span> |
| 79 | `PROMLINES7_RECSTATUS`<span class="ty">smallint?</span> | Kayıt durumu<span class="en">Record status</span> |
| 80 | `PROMLINES7_ORGLOGICREF`<span class="ty">int?</span> | Orijinal kayıt referansı<span class="en">Original record reference</span> |
| 81 | `PROMLINES7_WFSTATUS`<span class="ty">int?</span> | Kullanımda değil<span class="en">Not in use</span> |
| 82 | `PROMLINES7_VARIANTREF`<span class="ty">int?</span> | Promosyon satırı 7 varyant referansı<span class="en">Promotion line 7 variant reference</span> |
| 83 | `PROMLINES8_STOCKREF`<span class="ty">int?</span> | Malzeme kartı referansı<span class="en">Item card reference</span> |
| 84 | `PROMLINES8_FORMULA`<span class="ty">varchar(81)?</span> | Formül<span class="en">Formula</span> |
| 85 | `PROMLINES8_PRICE`<span class="ty">float?</span> | Fiyat<span class="en">Price</span> |
| 86 | `PROMLINES8_RNDVAL`<span class="ty">float?</span> | Yuvarlama tabanı<span class="en">Rounding base</span> |
| 87 | `PROMLINES8_UOMREF`<span class="ty">int?</span> | Birim referansı<span class="en">Unit reference</span> |
| 88 | `PROMLINES8_SITEID`<span class="ty">smallint?</span> | Veri merkezi<span class="en">Data processing site</span> |
| 89 | `PROMLINES8_RECSTATUS`<span class="ty">smallint?</span> | Kayıt durumu<span class="en">Record status</span> |
| 90 | `PROMLINES8_ORGLOGICREF`<span class="ty">int?</span> | Orijinal kayıt referansı<span class="en">Original record reference</span> |
| 91 | `PROMLINES8_WFSTATUS`<span class="ty">int?</span> | Kullanımda değil<span class="en">Not in use</span> |
| 92 | `PROMLINES8_VARIANTREF`<span class="ty">int?</span> | Promosyon satırı 8 varyant referansı<span class="en">Promotion line 8 variant reference</span> |
| 93 | `PROMLINES9_STOCKREF`<span class="ty">int?</span> | Malzeme kartı referansı<span class="en">Item card reference</span> |
| 94 | `PROMLINES9_FORMULA`<span class="ty">varchar(81)?</span> | Formül<span class="en">Formula</span> |
| 95 | `PROMLINES9_PRICE`<span class="ty">float?</span> | Fiyat<span class="en">Price</span> |
| 96 | `PROMLINES9_RNDVAL`<span class="ty">float?</span> | Yuvarlama tabanı<span class="en">Rounding base</span> |
| 97 | `PROMLINES9_UOMREF`<span class="ty">int?</span> | Birim referansı<span class="en">Unit reference</span> |
| 98 | `PROMLINES9_SITEID`<span class="ty">smallint?</span> | Veri merkezi<span class="en">Data processing site</span> |
| 99 | `PROMLINES9_RECSTATUS`<span class="ty">smallint?</span> | Kayıt durumu<span class="en">Record status</span> |
| 100 | `PROMLINES9_ORGLOGICREF`<span class="ty">int?</span> | Orijinal kayıt referansı<span class="en">Original record reference</span> |
| 101 | `PROMLINES9_WFSTATUS`<span class="ty">int?</span> | Kullanımda değil<span class="en">Not in use</span> |
| 102 | `PROMLINES9_VARIANTREF`<span class="ty">int?</span> | Promosyon satırı 9 varyant referansı<span class="en">Promotion line 9 variant reference</span> |
| 103 | `PROMLINES10_STOCKREF`<span class="ty">int?</span> | Malzeme kartı referansı<span class="en">Item card reference</span> |
| 104 | `PROMLINES10_FORMULA`<span class="ty">varchar(81)?</span> | Formül<span class="en">Formula</span> |
| 105 | `PROMLINES10_PRICE`<span class="ty">float?</span> | Fiyat<span class="en">Price</span> |
| 106 | `PROMLINES10_RNDVAL`<span class="ty">float?</span> | Yuvarlama tabanı<span class="en">Rounding base</span> |
| 107 | `PROMLINES10_UOMREF`<span class="ty">int?</span> | Birim referansı<span class="en">Unit reference</span> |
| 108 | `PROMLINES10_SITEID`<span class="ty">smallint?</span> | Veri merkezi<span class="en">Data processing site</span> |
| 109 | `PROMLINES10_RECSTATUS`<span class="ty">smallint?</span> | Kayıt durumu<span class="en">Record status</span> |
| 110 | `PROMLINES10_ORGLOGICREF`<span class="ty">int?</span> | Orijinal kayıt referansı<span class="en">Original record reference</span> |
| 111 | `PROMLINES10_WFSTATUS`<span class="ty">int?</span> | Kullanımda değil<span class="en">Not in use</span> |
| 112 | `PROMLINES10_VARIANTREF`<span class="ty">int?</span> | Promosyon satırı 10 varyant referansı<span class="en">Promotion line 10 variant reference</span> |
| 113 | `PROMLINES11_STOCKREF`<span class="ty">int?</span> | Malzeme kartı referansı<span class="en">Item card reference</span> |
| 114 | `PROMLINES11_FORMULA`<span class="ty">varchar(81)?</span> | Formül<span class="en">Formula</span> |
| 115 | `PROMLINES11_PRICE`<span class="ty">float?</span> | Fiyat<span class="en">Price</span> |
| 116 | `PROMLINES11_RNDVAL`<span class="ty">float?</span> | Yuvarlama tabanı<span class="en">Rounding base</span> |
| 117 | `PROMLINES11_UOMREF`<span class="ty">int?</span> | Birim referansı<span class="en">Unit reference</span> |
| 118 | `PROMLINES11_SITEID`<span class="ty">smallint?</span> | Veri merkezi<span class="en">Data processing site</span> |
| 119 | `PROMLINES11_RECSTATUS`<span class="ty">smallint?</span> | Kayıt durumu<span class="en">Record status</span> |
| 120 | `PROMLINES11_ORGLOGICREF`<span class="ty">int?</span> | Orijinal kayıt referansı<span class="en">Original record reference</span> |
| 121 | `PROMLINES11_WFSTATUS`<span class="ty">int?</span> | Kullanımda değil<span class="en">Not in use</span> |
| 122 | `PROMLINES11_VARIANTREF`<span class="ty">int?</span> | Promosyon satırı 11 varyant referansı<span class="en">Promotion line 11 variant reference</span> |
| 123 | `PROMLINES12_STOCKREF`<span class="ty">int?</span> | Malzeme kartı referansı<span class="en">Item card reference</span> |
| 124 | `PROMLINES12_FORMULA`<span class="ty">varchar(81)?</span> | Formül<span class="en">Formula</span> |
| 125 | `PROMLINES12_PRICE`<span class="ty">float?</span> | Fiyat<span class="en">Price</span> |
| 126 | `PROMLINES12_RNDVAL`<span class="ty">float?</span> | Yuvarlama tabanı<span class="en">Rounding base</span> |
| 127 | `PROMLINES12_UOMREF`<span class="ty">int?</span> | Birim referansı<span class="en">Unit reference</span> |
| 128 | `PROMLINES12_SITEID`<span class="ty">smallint?</span> | Veri merkezi<span class="en">Data processing site</span> |
| 129 | `PROMLINES12_RECSTATUS`<span class="ty">smallint?</span> | Kayıt durumu<span class="en">Record status</span> |
| 130 | `PROMLINES12_ORGLOGICREF`<span class="ty">int?</span> | Orijinal kayıt referansı<span class="en">Original record reference</span> |
| 131 | `PROMLINES12_WFSTATUS`<span class="ty">int?</span> | Kullanımda değil<span class="en">Not in use</span> |
| 132 | `PROMLINES12_VARIANTREF`<span class="ty">int?</span> | Promosyon satırı 12 varyant referansı<span class="en">Promotion line 12 variant reference</span> |
| 133 | `PROMLINES13_STOCKREF`<span class="ty">int?</span> | Malzeme kartı referansı<span class="en">Item card reference</span> |
| 134 | `PROMLINES13_FORMULA`<span class="ty">varchar(81)?</span> | Formül<span class="en">Formula</span> |
| 135 | `PROMLINES13_PRICE`<span class="ty">float?</span> | Fiyat<span class="en">Price</span> |
| 136 | `PROMLINES13_RNDVAL`<span class="ty">float?</span> | Yuvarlama tabanı<span class="en">Rounding base</span> |
| 137 | `PROMLINES13_UOMREF`<span class="ty">int?</span> | Birim referansı<span class="en">Unit reference</span> |
| 138 | `PROMLINES13_SITEID`<span class="ty">smallint?</span> | Veri merkezi<span class="en">Data processing site</span> |
| 139 | `PROMLINES13_RECSTATUS`<span class="ty">smallint?</span> | Kayıt durumu<span class="en">Record status</span> |
| 140 | `PROMLINES13_ORGLOGICREF`<span class="ty">int?</span> | Orijinal kayıt referansı<span class="en">Original record reference</span> |
| 141 | `PROMLINES13_WFSTATUS`<span class="ty">int?</span> | Kullanımda değil<span class="en">Not in use</span> |
| 142 | `PROMLINES13_VARIANTREF`<span class="ty">int?</span> | Promosyon satırı 13 varyant referansı<span class="en">Promotion line 13 variant reference</span> |
| 143 | `PROMLINES14_STOCKREF`<span class="ty">int?</span> | Malzeme kartı referansı<span class="en">Item card reference</span> |
| 144 | `PROMLINES14_FORMULA`<span class="ty">varchar(81)?</span> | Formül<span class="en">Formula</span> |
| 145 | `PROMLINES14_PRICE`<span class="ty">float?</span> | Fiyat<span class="en">Price</span> |
| 146 | `PROMLINES14_RNDVAL`<span class="ty">float?</span> | Yuvarlama tabanı<span class="en">Rounding base</span> |
| 147 | `PROMLINES14_UOMREF`<span class="ty">int?</span> | Birim referansı<span class="en">Unit reference</span> |
| 148 | `PROMLINES14_SITEID`<span class="ty">smallint?</span> | Veri merkezi<span class="en">Data processing site</span> |
| 149 | `PROMLINES14_RECSTATUS`<span class="ty">smallint?</span> | Kayıt durumu<span class="en">Record status</span> |
| 150 | `PROMLINES14_ORGLOGICREF`<span class="ty">int?</span> | Orijinal kayıt referansı<span class="en">Original record reference</span> |
| 151 | `PROMLINES14_WFSTATUS`<span class="ty">int?</span> | Kullanımda değil<span class="en">Not in use</span> |
| 152 | `PROMLINES14_VARIANTREF`<span class="ty">int?</span> | Promosyon satırı 14 varyant referansı<span class="en">Promotion line 14 variant reference</span> |
| 153 | `PROMLINES15_STOCKREF`<span class="ty">int?</span> | Malzeme kartı referansı<span class="en">Item card reference</span> |
| 154 | `PROMLINES15_FORMULA`<span class="ty">varchar(81)?</span> | Formül<span class="en">Formula</span> |
| 155 | `PROMLINES15_PRICE`<span class="ty">float?</span> | Fiyat<span class="en">Price</span> |
| 156 | `PROMLINES15_RNDVAL`<span class="ty">float?</span> | Yuvarlama tabanı<span class="en">Rounding base</span> |
| 157 | `PROMLINES15_UOMREF`<span class="ty">int?</span> | Birim referansı<span class="en">Unit reference</span> |
| 158 | `PROMLINES15_SITEID`<span class="ty">smallint?</span> | Veri merkezi<span class="en">Data processing site</span> |
| 159 | `PROMLINES15_RECSTATUS`<span class="ty">smallint?</span> | Kayıt durumu<span class="en">Record status</span> |
| 160 | `PROMLINES15_ORGLOGICREF`<span class="ty">int?</span> | Orijinal kayıt referansı<span class="en">Original record reference</span> |
| 161 | `PROMLINES15_WFSTATUS`<span class="ty">int?</span> | Kullanımda değil<span class="en">Not in use</span> |
| 162 | `PROMLINES15_VARIANTREF`<span class="ty">int?</span> | Promosyon satırı 15 varyant referansı<span class="en">Promotion line 15 variant reference</span> |
| 163 | `PROMLINES16_STOCKREF`<span class="ty">int?</span> | Promosyon satırı 16 malzeme referansı<span class="en">Promotion line 16 item reference</span> |
| 164 | `PROMLINES16_FORMULA`<span class="ty">varchar(81)?</span> | Promosyon satırı 16 formülü<span class="en">Promotion line 16 formula</span> |
| 165 | `PROMLINES16_PRICE`<span class="ty">float?</span> | Promosyon satırı 16 fiyatı<span class="en">Promotion line 16 price</span> |
| 166 | `PROMLINES16_RNDVAL`<span class="ty">float?</span> | Promosyon satırı 16 yuvarlama tabanı<span class="en">Promotion line 16 rounding base</span> |
| 167 | `PROMLINES16_UOMREF`<span class="ty">int?</span> | Promosyon satırı 16 birim referansı<span class="en">Promotion line 16 unit reference</span> |
| 168 | `PROMLINES16_SITEID`<span class="ty">smallint?</span> | Promosyon satırı 16 kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Promotion line 16 site where the record was created (distributed data exchange)</span> |
| 169 | `PROMLINES16_RECSTATUS`<span class="ty">smallint?</span> | Promosyon satırı 16 kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Promotion line 16 record transfer status (distributed data exchange)</span> |
| 170 | `PROMLINES16_ORGLOGICREF`<span class="ty">int?</span> | Promosyon satırı 16 kaynak sitedeki orijinal kayıt numarası<span class="en">Promotion line 16 original record ID at the source site</span> |
| 171 | `PROMLINES16_WFSTATUS`<span class="ty">int?</span> | Promosyon satırı 16 iş akışı durumu<span class="en">Promotion line 16 workflow status</span> |
| 172 | `PROMLINES16_VARIANTREF`<span class="ty">int?</span> | Promosyon satırı 16 varyant referansı<span class="en">Promotion line 16 variant reference</span> |
| 173 | `PROMLINES17_STOCKREF`<span class="ty">int?</span> | Promosyon satırı 17 malzeme referansı<span class="en">Promotion line 17 item reference</span> |
| 174 | `PROMLINES17_FORMULA`<span class="ty">varchar(81)?</span> | Promosyon satırı 17 formülü<span class="en">Promotion line 17 formula</span> |
| 175 | `PROMLINES17_PRICE`<span class="ty">float?</span> | Promosyon satırı 17 fiyatı<span class="en">Promotion line 17 price</span> |
| 176 | `PROMLINES17_RNDVAL`<span class="ty">float?</span> | Promosyon satırı 17 yuvarlama tabanı<span class="en">Promotion line 17 rounding base</span> |
| 177 | `PROMLINES17_UOMREF`<span class="ty">int?</span> | Promosyon satırı 17 birim referansı<span class="en">Promotion line 17 unit reference</span> |
| 178 | `PROMLINES17_SITEID`<span class="ty">smallint?</span> | Promosyon satırı 17 kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Promotion line 17 site where the record was created (distributed data exchange)</span> |
| 179 | `PROMLINES17_RECSTATUS`<span class="ty">smallint?</span> | Promosyon satırı 17 kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Promotion line 17 record transfer status (distributed data exchange)</span> |
| 180 | `PROMLINES17_ORGLOGICREF`<span class="ty">int?</span> | Promosyon satırı 17 kaynak sitedeki orijinal kayıt numarası<span class="en">Promotion line 17 original record ID at the source site</span> |
| 181 | `PROMLINES17_WFSTATUS`<span class="ty">int?</span> | Promosyon satırı 17 iş akışı durumu<span class="en">Promotion line 17 workflow status</span> |
| 182 | `PROMLINES17_VARIANTREF`<span class="ty">int?</span> | Promosyon satırı 17 varyant referansı<span class="en">Promotion line 17 variant reference</span> |
| 183 | `PROMLINES18_STOCKREF`<span class="ty">int?</span> | Promosyon satırı 18 malzeme referansı<span class="en">Promotion line 18 item reference</span> |
| 184 | `PROMLINES18_FORMULA`<span class="ty">varchar(81)?</span> | Promosyon satırı 18 formülü<span class="en">Promotion line 18 formula</span> |
| 185 | `PROMLINES18_PRICE`<span class="ty">float?</span> | Promosyon satırı 18 fiyatı<span class="en">Promotion line 18 price</span> |
| 186 | `PROMLINES18_RNDVAL`<span class="ty">float?</span> | Promosyon satırı 18 yuvarlama tabanı<span class="en">Promotion line 18 rounding base</span> |
| 187 | `PROMLINES18_UOMREF`<span class="ty">int?</span> | Promosyon satırı 18 birim referansı<span class="en">Promotion line 18 unit reference</span> |
| 188 | `PROMLINES18_SITEID`<span class="ty">smallint?</span> | Promosyon satırı 18 kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Promotion line 18 site where the record was created (distributed data exchange)</span> |
| 189 | `PROMLINES18_RECSTATUS`<span class="ty">smallint?</span> | Promosyon satırı 18 kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Promotion line 18 record transfer status (distributed data exchange)</span> |
| 190 | `PROMLINES18_ORGLOGICREF`<span class="ty">int?</span> | Promosyon satırı 18 kaynak sitedeki orijinal kayıt numarası<span class="en">Promotion line 18 original record ID at the source site</span> |
| 191 | `PROMLINES18_WFSTATUS`<span class="ty">int?</span> | Promosyon satırı 18 iş akışı durumu<span class="en">Promotion line 18 workflow status</span> |
| 192 | `PROMLINES18_VARIANTREF`<span class="ty">int?</span> | Promosyon satırı 18 varyant referansı<span class="en">Promotion line 18 variant reference</span> |
| 193 | `PROMLINES19_STOCKREF`<span class="ty">int?</span> | Promosyon satırı 19 malzeme referansı<span class="en">Promotion line 19 item reference</span> |
| 194 | `PROMLINES19_FORMULA`<span class="ty">varchar(81)?</span> | Promosyon satırı 19 formülü<span class="en">Promotion line 19 formula</span> |
| 195 | `PROMLINES19_PRICE`<span class="ty">float?</span> | Promosyon satırı 19 fiyatı<span class="en">Promotion line 19 price</span> |
| 196 | `PROMLINES19_RNDVAL`<span class="ty">float?</span> | Promosyon satırı 19 yuvarlama tabanı<span class="en">Promotion line 19 rounding base</span> |
| 197 | `PROMLINES19_UOMREF`<span class="ty">int?</span> | Promosyon satırı 19 birim referansı<span class="en">Promotion line 19 unit reference</span> |
| 198 | `PROMLINES19_SITEID`<span class="ty">smallint?</span> | Promosyon satırı 19 kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Promotion line 19 site where the record was created (distributed data exchange)</span> |
| 199 | `PROMLINES19_RECSTATUS`<span class="ty">smallint?</span> | Promosyon satırı 19 kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Promotion line 19 record transfer status (distributed data exchange)</span> |
| 200 | `PROMLINES19_ORGLOGICREF`<span class="ty">int?</span> | Promosyon satırı 19 kaynak sitedeki orijinal kayıt numarası<span class="en">Promotion line 19 original record ID at the source site</span> |
| 201 | `PROMLINES19_WFSTATUS`<span class="ty">int?</span> | Promosyon satırı 19 iş akışı durumu<span class="en">Promotion line 19 workflow status</span> |
| 202 | `PROMLINES19_VARIANTREF`<span class="ty">int?</span> | Promosyon satırı 19 varyant referansı<span class="en">Promotion line 19 variant reference</span> |
| 203 | `PROMLINES20_STOCKREF`<span class="ty">int?</span> | Promosyon satırı 20 malzeme referansı<span class="en">Promotion line 20 item reference</span> |
| 204 | `PROMLINES20_FORMULA`<span class="ty">varchar(81)?</span> | Promosyon satırı 20 formülü<span class="en">Promotion line 20 formula</span> |
| 205 | `PROMLINES20_PRICE`<span class="ty">float?</span> | Promosyon satırı 20 fiyatı<span class="en">Promotion line 20 price</span> |
| 206 | `PROMLINES20_RNDVAL`<span class="ty">float?</span> | Promosyon satırı 20 yuvarlama tabanı<span class="en">Promotion line 20 rounding base</span> |
| 207 | `PROMLINES20_UOMREF`<span class="ty">int?</span> | Promosyon satırı 20 birim referansı<span class="en">Promotion line 20 unit reference</span> |
| 208 | `PROMLINES20_SITEID`<span class="ty">smallint?</span> | Promosyon satırı 20 kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Promotion line 20 site where the record was created (distributed data exchange)</span> |
| 209 | `PROMLINES20_RECSTATUS`<span class="ty">smallint?</span> | Promosyon satırı 20 kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Promotion line 20 record transfer status (distributed data exchange)</span> |
| 210 | `PROMLINES20_ORGLOGICREF`<span class="ty">int?</span> | Promosyon satırı 20 kaynak sitedeki orijinal kayıt numarası<span class="en">Promotion line 20 original record ID at the source site</span> |
| 211 | `PROMLINES20_WFSTATUS`<span class="ty">int?</span> | Promosyon satırı 20 iş akışı durumu<span class="en">Promotion line 20 workflow status</span> |
| 212 | `PROMLINES20_VARIANTREF`<span class="ty">int?</span> | Promosyon satırı 20 varyant referansı<span class="en">Promotion line 20 variant reference</span> |
| 213 | `PROMLINES21_STOCKREF`<span class="ty">int?</span> | Promosyon satırı 21 malzeme referansı<span class="en">Promotion line 21 item reference</span> |
| 214 | `PROMLINES21_FORMULA`<span class="ty">varchar(81)?</span> | Promosyon satırı 21 formülü<span class="en">Promotion line 21 formula</span> |
| 215 | `PROMLINES21_PRICE`<span class="ty">float?</span> | Promosyon satırı 21 fiyatı<span class="en">Promotion line 21 price</span> |
| 216 | `PROMLINES21_RNDVAL`<span class="ty">float?</span> | Promosyon satırı 21 yuvarlama tabanı<span class="en">Promotion line 21 rounding base</span> |
| 217 | `PROMLINES21_UOMREF`<span class="ty">int?</span> | Promosyon satırı 21 birim referansı<span class="en">Promotion line 21 unit reference</span> |
| 218 | `PROMLINES21_SITEID`<span class="ty">smallint?</span> | Promosyon satırı 21 kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Promotion line 21 site where the record was created (distributed data exchange)</span> |
| 219 | `PROMLINES21_RECSTATUS`<span class="ty">smallint?</span> | Promosyon satırı 21 kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Promotion line 21 record transfer status (distributed data exchange)</span> |
| 220 | `PROMLINES21_ORGLOGICREF`<span class="ty">int?</span> | Promosyon satırı 21 kaynak sitedeki orijinal kayıt numarası<span class="en">Promotion line 21 original record ID at the source site</span> |
| 221 | `PROMLINES21_WFSTATUS`<span class="ty">int?</span> | Promosyon satırı 21 iş akışı durumu<span class="en">Promotion line 21 workflow status</span> |
| 222 | `PROMLINES21_VARIANTREF`<span class="ty">int?</span> | Promosyon satırı 21 varyant referansı<span class="en">Promotion line 21 variant reference</span> |
| 223 | `PROMLINES22_STOCKREF`<span class="ty">int?</span> | Promosyon satırı 22 malzeme referansı<span class="en">Promotion line 22 item reference</span> |
| 224 | `PROMLINES22_FORMULA`<span class="ty">varchar(81)?</span> | Promosyon satırı 22 formülü<span class="en">Promotion line 22 formula</span> |
| 225 | `PROMLINES22_PRICE`<span class="ty">float?</span> | Promosyon satırı 22 fiyatı<span class="en">Promotion line 22 price</span> |
| 226 | `PROMLINES22_RNDVAL`<span class="ty">float?</span> | Promosyon satırı 22 yuvarlama tabanı<span class="en">Promotion line 22 rounding base</span> |
| 227 | `PROMLINES22_UOMREF`<span class="ty">int?</span> | Promosyon satırı 22 birim referansı<span class="en">Promotion line 22 unit reference</span> |
| 228 | `PROMLINES22_SITEID`<span class="ty">smallint?</span> | Promosyon satırı 22 kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Promotion line 22 site where the record was created (distributed data exchange)</span> |
| 229 | `PROMLINES22_RECSTATUS`<span class="ty">smallint?</span> | Promosyon satırı 22 kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Promotion line 22 record transfer status (distributed data exchange)</span> |
| 230 | `PROMLINES22_ORGLOGICREF`<span class="ty">int?</span> | Promosyon satırı 22 kaynak sitedeki orijinal kayıt numarası<span class="en">Promotion line 22 original record ID at the source site</span> |
| 231 | `PROMLINES22_WFSTATUS`<span class="ty">int?</span> | Promosyon satırı 22 iş akışı durumu<span class="en">Promotion line 22 workflow status</span> |
| 232 | `PROMLINES22_VARIANTREF`<span class="ty">int?</span> | Promosyon satırı 22 varyant referansı<span class="en">Promotion line 22 variant reference</span> |
| 233 | `PROMLINES23_STOCKREF`<span class="ty">int?</span> | Promosyon satırı 23 malzeme referansı<span class="en">Promotion line 23 item reference</span> |
| 234 | `PROMLINES23_FORMULA`<span class="ty">varchar(81)?</span> | Promosyon satırı 23 formülü<span class="en">Promotion line 23 formula</span> |
| 235 | `PROMLINES23_PRICE`<span class="ty">float?</span> | Promosyon satırı 23 fiyatı<span class="en">Promotion line 23 price</span> |
| 236 | `PROMLINES23_RNDVAL`<span class="ty">float?</span> | Promosyon satırı 23 yuvarlama tabanı<span class="en">Promotion line 23 rounding base</span> |
| 237 | `PROMLINES23_UOMREF`<span class="ty">int?</span> | Promosyon satırı 23 birim referansı<span class="en">Promotion line 23 unit reference</span> |
| 238 | `PROMLINES23_SITEID`<span class="ty">smallint?</span> | Promosyon satırı 23 kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Promotion line 23 site where the record was created (distributed data exchange)</span> |
| 239 | `PROMLINES23_RECSTATUS`<span class="ty">smallint?</span> | Promosyon satırı 23 kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Promotion line 23 record transfer status (distributed data exchange)</span> |
| 240 | `PROMLINES23_ORGLOGICREF`<span class="ty">int?</span> | Promosyon satırı 23 kaynak sitedeki orijinal kayıt numarası<span class="en">Promotion line 23 original record ID at the source site</span> |
| 241 | `PROMLINES23_WFSTATUS`<span class="ty">int?</span> | Promosyon satırı 23 iş akışı durumu<span class="en">Promotion line 23 workflow status</span> |
| 242 | `PROMLINES23_VARIANTREF`<span class="ty">int?</span> | Promosyon satırı 23 varyant referansı<span class="en">Promotion line 23 variant reference</span> |
| 243 | `PROMLINES24_STOCKREF`<span class="ty">int?</span> | Promosyon satırı 24 malzeme referansı<span class="en">Promotion line 24 item reference</span> |
| 244 | `PROMLINES24_FORMULA`<span class="ty">varchar(81)?</span> | Promosyon satırı 24 formülü<span class="en">Promotion line 24 formula</span> |
| 245 | `PROMLINES24_PRICE`<span class="ty">float?</span> | Promosyon satırı 24 fiyatı<span class="en">Promotion line 24 price</span> |
| 246 | `PROMLINES24_RNDVAL`<span class="ty">float?</span> | Promosyon satırı 24 yuvarlama tabanı<span class="en">Promotion line 24 rounding base</span> |
| 247 | `PROMLINES24_UOMREF`<span class="ty">int?</span> | Promosyon satırı 24 birim referansı<span class="en">Promotion line 24 unit reference</span> |
| 248 | `PROMLINES24_SITEID`<span class="ty">smallint?</span> | Promosyon satırı 24 kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Promotion line 24 site where the record was created (distributed data exchange)</span> |
| 249 | `PROMLINES24_RECSTATUS`<span class="ty">smallint?</span> | Promosyon satırı 24 kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Promotion line 24 record transfer status (distributed data exchange)</span> |
| 250 | `PROMLINES24_ORGLOGICREF`<span class="ty">int?</span> | Promosyon satırı 24 kaynak sitedeki orijinal kayıt numarası<span class="en">Promotion line 24 original record ID at the source site</span> |
| 251 | `PROMLINES24_WFSTATUS`<span class="ty">int?</span> | Promosyon satırı 24 iş akışı durumu<span class="en">Promotion line 24 workflow status</span> |
| 252 | `PROMLINES24_VARIANTREF`<span class="ty">int?</span> | Promosyon satırı 24 varyant referansı<span class="en">Promotion line 24 variant reference</span> |
| 253 | `PROMLINES25_STOCKREF`<span class="ty">int?</span> | Promosyon satırı 25 malzeme referansı<span class="en">Promotion line 25 item reference</span> |
| 254 | `PROMLINES25_FORMULA`<span class="ty">varchar(81)?</span> | Promosyon satırı 25 formülü<span class="en">Promotion line 25 formula</span> |
| 255 | `PROMLINES25_PRICE`<span class="ty">float?</span> | Promosyon satırı 25 fiyatı<span class="en">Promotion line 25 price</span> |
| 256 | `PROMLINES25_RNDVAL`<span class="ty">float?</span> | Promosyon satırı 25 yuvarlama tabanı<span class="en">Promotion line 25 rounding base</span> |
| 257 | `PROMLINES25_UOMREF`<span class="ty">int?</span> | Promosyon satırı 25 birim referansı<span class="en">Promotion line 25 unit reference</span> |
| 258 | `PROMLINES25_SITEID`<span class="ty">smallint?</span> | Promosyon satırı 25 kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Promotion line 25 site where the record was created (distributed data exchange)</span> |
| 259 | `PROMLINES25_RECSTATUS`<span class="ty">smallint?</span> | Promosyon satırı 25 kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Promotion line 25 record transfer status (distributed data exchange)</span> |
| 260 | `PROMLINES25_ORGLOGICREF`<span class="ty">int?</span> | Promosyon satırı 25 kaynak sitedeki orijinal kayıt numarası<span class="en">Promotion line 25 original record ID at the source site</span> |
| 261 | `PROMLINES25_WFSTATUS`<span class="ty">int?</span> | Promosyon satırı 25 iş akışı durumu<span class="en">Promotion line 25 workflow status</span> |
| 262 | `PROMLINES25_VARIANTREF`<span class="ty">int?</span> | Promosyon satırı 25 varyant referansı<span class="en">Promotion line 25 variant reference</span> |
| 263 | `PROMLINES26_STOCKREF`<span class="ty">int?</span> | Promosyon satırı 26 malzeme referansı<span class="en">Promotion line 26 item reference</span> |
| 264 | `PROMLINES26_FORMULA`<span class="ty">varchar(81)?</span> | Promosyon satırı 26 formülü<span class="en">Promotion line 26 formula</span> |
| 265 | `PROMLINES26_PRICE`<span class="ty">float?</span> | Promosyon satırı 26 fiyatı<span class="en">Promotion line 26 price</span> |
| 266 | `PROMLINES26_RNDVAL`<span class="ty">float?</span> | Promosyon satırı 26 yuvarlama tabanı<span class="en">Promotion line 26 rounding base</span> |
| 267 | `PROMLINES26_UOMREF`<span class="ty">int?</span> | Promosyon satırı 26 birim referansı<span class="en">Promotion line 26 unit reference</span> |
| 268 | `PROMLINES26_SITEID`<span class="ty">smallint?</span> | Promosyon satırı 26 kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Promotion line 26 site where the record was created (distributed data exchange)</span> |
| 269 | `PROMLINES26_RECSTATUS`<span class="ty">smallint?</span> | Promosyon satırı 26 kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Promotion line 26 record transfer status (distributed data exchange)</span> |
| 270 | `PROMLINES26_ORGLOGICREF`<span class="ty">int?</span> | Promosyon satırı 26 kaynak sitedeki orijinal kayıt numarası<span class="en">Promotion line 26 original record ID at the source site</span> |
| 271 | `PROMLINES26_WFSTATUS`<span class="ty">int?</span> | Promosyon satırı 26 iş akışı durumu<span class="en">Promotion line 26 workflow status</span> |
| 272 | `PROMLINES26_VARIANTREF`<span class="ty">int?</span> | Promosyon satırı 26 varyant referansı<span class="en">Promotion line 26 variant reference</span> |
| 273 | `PROMLINES27_STOCKREF`<span class="ty">int?</span> | Promosyon satırı 27 malzeme referansı<span class="en">Promotion line 27 item reference</span> |
| 274 | `PROMLINES27_FORMULA`<span class="ty">varchar(81)?</span> | Promosyon satırı 27 formülü<span class="en">Promotion line 27 formula</span> |
| 275 | `PROMLINES27_PRICE`<span class="ty">float?</span> | Promosyon satırı 27 fiyatı<span class="en">Promotion line 27 price</span> |
| 276 | `PROMLINES27_RNDVAL`<span class="ty">float?</span> | Promosyon satırı 27 yuvarlama tabanı<span class="en">Promotion line 27 rounding base</span> |
| 277 | `PROMLINES27_UOMREF`<span class="ty">int?</span> | Promosyon satırı 27 birim referansı<span class="en">Promotion line 27 unit reference</span> |
| 278 | `PROMLINES27_SITEID`<span class="ty">smallint?</span> | Promosyon satırı 27 kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Promotion line 27 site where the record was created (distributed data exchange)</span> |
| 279 | `PROMLINES27_RECSTATUS`<span class="ty">smallint?</span> | Promosyon satırı 27 kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Promotion line 27 record transfer status (distributed data exchange)</span> |
| 280 | `PROMLINES27_ORGLOGICREF`<span class="ty">int?</span> | Promosyon satırı 27 kaynak sitedeki orijinal kayıt numarası<span class="en">Promotion line 27 original record ID at the source site</span> |
| 281 | `PROMLINES27_WFSTATUS`<span class="ty">int?</span> | Promosyon satırı 27 iş akışı durumu<span class="en">Promotion line 27 workflow status</span> |
| 282 | `PROMLINES27_VARIANTREF`<span class="ty">int?</span> | Promosyon satırı 27 varyant referansı<span class="en">Promotion line 27 variant reference</span> |
| 283 | `PROMLINES28_STOCKREF`<span class="ty">int?</span> | Promosyon satırı 28 malzeme referansı<span class="en">Promotion line 28 item reference</span> |
| 284 | `PROMLINES28_FORMULA`<span class="ty">varchar(81)?</span> | Promosyon satırı 28 formülü<span class="en">Promotion line 28 formula</span> |
| 285 | `PROMLINES28_PRICE`<span class="ty">float?</span> | Promosyon satırı 28 fiyatı<span class="en">Promotion line 28 price</span> |
| 286 | `PROMLINES28_RNDVAL`<span class="ty">float?</span> | Promosyon satırı 28 yuvarlama tabanı<span class="en">Promotion line 28 rounding base</span> |
| 287 | `PROMLINES28_UOMREF`<span class="ty">int?</span> | Promosyon satırı 28 birim referansı<span class="en">Promotion line 28 unit reference</span> |
| 288 | `PROMLINES28_SITEID`<span class="ty">smallint?</span> | Promosyon satırı 28 kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Promotion line 28 site where the record was created (distributed data exchange)</span> |
| 289 | `PROMLINES28_RECSTATUS`<span class="ty">smallint?</span> | Promosyon satırı 28 kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Promotion line 28 record transfer status (distributed data exchange)</span> |
| 290 | `PROMLINES28_ORGLOGICREF`<span class="ty">int?</span> | Promosyon satırı 28 kaynak sitedeki orijinal kayıt numarası<span class="en">Promotion line 28 original record ID at the source site</span> |
| 291 | `PROMLINES28_WFSTATUS`<span class="ty">int?</span> | Promosyon satırı 28 iş akışı durumu<span class="en">Promotion line 28 workflow status</span> |
| 292 | `PROMLINES28_VARIANTREF`<span class="ty">int?</span> | Promosyon satırı 28 varyant referansı<span class="en">Promotion line 28 variant reference</span> |
| 293 | `PROMLINES29_STOCKREF`<span class="ty">int?</span> | Promosyon satırı 29 malzeme referansı<span class="en">Promotion line 29 item reference</span> |
| 294 | `PROMLINES29_FORMULA`<span class="ty">varchar(81)?</span> | Promosyon satırı 29 formülü<span class="en">Promotion line 29 formula</span> |
| 295 | `PROMLINES29_PRICE`<span class="ty">float?</span> | Promosyon satırı 29 fiyatı<span class="en">Promotion line 29 price</span> |
| 296 | `PROMLINES29_RNDVAL`<span class="ty">float?</span> | Promosyon satırı 29 yuvarlama tabanı<span class="en">Promotion line 29 rounding base</span> |
| 297 | `PROMLINES29_UOMREF`<span class="ty">int?</span> | Promosyon satırı 29 birim referansı<span class="en">Promotion line 29 unit reference</span> |
| 298 | `PROMLINES29_SITEID`<span class="ty">smallint?</span> | Promosyon satırı 29 kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Promotion line 29 site where the record was created (distributed data exchange)</span> |
| 299 | `PROMLINES29_RECSTATUS`<span class="ty">smallint?</span> | Promosyon satırı 29 kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Promotion line 29 record transfer status (distributed data exchange)</span> |
| 300 | `PROMLINES29_ORGLOGICREF`<span class="ty">int?</span> | Promosyon satırı 29 kaynak sitedeki orijinal kayıt numarası<span class="en">Promotion line 29 original record ID at the source site</span> |
| 301 | `PROMLINES29_WFSTATUS`<span class="ty">int?</span> | Promosyon satırı 29 iş akışı durumu<span class="en">Promotion line 29 workflow status</span> |
| 302 | `PROMLINES29_VARIANTREF`<span class="ty">int?</span> | Promosyon satırı 29 varyant referansı<span class="en">Promotion line 29 variant reference</span> |
| 303 | `PROMLINES30_STOCKREF`<span class="ty">int?</span> | Promosyon satırı 30 malzeme referansı<span class="en">Promotion line 30 item reference</span> |
| 304 | `PROMLINES30_FORMULA`<span class="ty">varchar(81)?</span> | Promosyon satırı 30 formülü<span class="en">Promotion line 30 formula</span> |
| 305 | `PROMLINES30_PRICE`<span class="ty">float?</span> | Promosyon satırı 30 fiyatı<span class="en">Promotion line 30 price</span> |
| 306 | `PROMLINES30_RNDVAL`<span class="ty">float?</span> | Promosyon satırı 30 yuvarlama tabanı<span class="en">Promotion line 30 rounding base</span> |
| 307 | `PROMLINES30_UOMREF`<span class="ty">int?</span> | Promosyon satırı 30 birim referansı<span class="en">Promotion line 30 unit reference</span> |
| 308 | `PROMLINES30_SITEID`<span class="ty">smallint?</span> | Promosyon satırı 30 kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Promotion line 30 site where the record was created (distributed data exchange)</span> |
| 309 | `PROMLINES30_RECSTATUS`<span class="ty">smallint?</span> | Promosyon satırı 30 kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Promotion line 30 record transfer status (distributed data exchange)</span> |
| 310 | `PROMLINES30_ORGLOGICREF`<span class="ty">int?</span> | Promosyon satırı 30 kaynak sitedeki orijinal kayıt numarası<span class="en">Promotion line 30 original record ID at the source site</span> |
| 311 | `PROMLINES30_WFSTATUS`<span class="ty">int?</span> | Promosyon satırı 30 iş akışı durumu<span class="en">Promotion line 30 workflow status</span> |
| 312 | `PROMLINES30_VARIANTREF`<span class="ty">int?</span> | Promosyon satırı 30 varyant referansı<span class="en">Promotion line 30 variant reference</span> |
| 313 | `CAPIBLOCK_CREATEDBY`<span class="ty">smallint?</span> | Kaydı oluşturan kullanıcı<span class="en">User who created the record</span> |
| 314 | `CAPIBLOCK_CREADEDDATE`<span class="ty">datetime?</span> | Oluşturma tarihi<span class="en">Creation date</span> |
| 315 | `CAPIBLOCK_CREATEDHOUR`<span class="ty">smallint?</span> | Oluşturma saati<span class="en">Creation hour</span> |
| 316 | `CAPIBLOCK_CREATEDMIN`<span class="ty">smallint?</span> | Oluşturma dakikası<span class="en">Creation minute</span> |
| 317 | `CAPIBLOCK_CREATEDSEC`<span class="ty">smallint?</span> | Oluşturma saniyesi<span class="en">Creation second</span> |
| 318 | `CAPIBLOCK_MODIFIEDBY`<span class="ty">smallint?</span> | Kaydı son değiştiren kullanıcı<span class="en">User who last modified the record</span> |
| 319 | `CAPIBLOCK_MODIFIEDDATE`<span class="ty">datetime?</span> | Son değişiklik tarihi<span class="en">Last modification date</span> |
| 320 | `CAPIBLOCK_MODIFIEDHOUR`<span class="ty">smallint?</span> | Son değişiklik saati<span class="en">Last modification hour</span> |
| 321 | `CAPIBLOCK_MODIFIEDMIN`<span class="ty">smallint?</span> | Son değişiklik dakikası<span class="en">Last modification minute</span> |
| 322 | `CAPIBLOCK_MODIFIEDSEC`<span class="ty">smallint?</span> | Son değişiklik saniyesi<span class="en">Last modification second</span> |
| 323 | `FICHEMODUL`<span class="ty">smallint?</span> | Fiş modül numarası<span class="en">Voucher module number</span> |
| 324 | `FICHETYPES1`<span class="ty">smallint?</span> | Malzeme fiş türü<span class="en">Item vouchers</span> |
| 325 | `FICHETYPES2`<span class="ty">smallint?</span> | Satınalma fişleri<span class="en">Purchasing vouchers</span> |
| 326 | `FICHETYPES3`<span class="ty">smallint?</span> | Satış dağıtım fişleri<span class="en">Sales and distribution vouchers</span> |
| 327 | `ACTIVE`<span class="ty">smallint?</span> | Promosyon kartı durumu<span class="en">Promotion card status</span> |
| 328 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 329 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 330 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 331 | `WFSTATUS`<span class="ty">int?</span> | İş akışı durumu<span class="en">Workflow status</span> |
| 332 | `ORDFCMODUL`<span class="ty">smallint?</span> | Siparişte kullanım yeri<span class="en">Usage point at order</span> |
| 333 | `VARIANTREF`<span class="ty">int?</span> | Varyant referansı<span class="en">Variant reference</span> |

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `STOCKREF` | [ITEMS](LG_XXX_ITEMS.md) | `LOGICALREF` |  |
| `PROMLINES1_STOCKREF` | [ITEMS](LG_XXX_ITEMS.md) | `LOGICALREF` |  |
| `PROMLINES1_UOMREF` | [UNITSETL](LG_XXX_UNITSETL.md) | `LOGICALREF` |  |
| `PROMLINES2_STOCKREF` | [ITEMS](LG_XXX_ITEMS.md) | `LOGICALREF` |  |
| `PROMLINES2_UOMREF` | [UNITSETL](LG_XXX_UNITSETL.md) | `LOGICALREF` |  |
| `PROMLINES3_STOCKREF` | [ITEMS](LG_XXX_ITEMS.md) | `LOGICALREF` |  |
| `PROMLINES3_UOMREF` | [UNITSETL](LG_XXX_UNITSETL.md) | `LOGICALREF` |  |
| `PROMLINES4_STOCKREF` | [ITEMS](LG_XXX_ITEMS.md) | `LOGICALREF` |  |
| `PROMLINES4_UOMREF` | [UNITSETL](LG_XXX_UNITSETL.md) | `LOGICALREF` |  |
| `PROMLINES5_STOCKREF` | [ITEMS](LG_XXX_ITEMS.md) | `LOGICALREF` |  |
| `PROMLINES5_UOMREF` | [UNITSETL](LG_XXX_UNITSETL.md) | `LOGICALREF` |  |
| `PROMLINES6_STOCKREF` | [ITEMS](LG_XXX_ITEMS.md) | `LOGICALREF` |  |
| `PROMLINES6_UOMREF` | [UNITSETL](LG_XXX_UNITSETL.md) | `LOGICALREF` |  |
| `PROMLINES7_STOCKREF` | [ITEMS](LG_XXX_ITEMS.md) | `LOGICALREF` |  |
| `PROMLINES7_UOMREF` | [UNITSETL](LG_XXX_UNITSETL.md) | `LOGICALREF` |  |
| `PROMLINES8_STOCKREF` | [ITEMS](LG_XXX_ITEMS.md) | `LOGICALREF` |  |
| `PROMLINES8_UOMREF` | [UNITSETL](LG_XXX_UNITSETL.md) | `LOGICALREF` |  |
| `PROMLINES9_STOCKREF` | [ITEMS](LG_XXX_ITEMS.md) | `LOGICALREF` |  |
| `PROMLINES9_UOMREF` | [UNITSETL](LG_XXX_UNITSETL.md) | `LOGICALREF` |  |
| `PROMLINES10_STOCKREF` | [ITEMS](LG_XXX_ITEMS.md) | `LOGICALREF` |  |
| `PROMLINES10_UOMREF` | [UNITSETL](LG_XXX_UNITSETL.md) | `LOGICALREF` |  |
| `PROMLINES11_STOCKREF` | [ITEMS](LG_XXX_ITEMS.md) | `LOGICALREF` |  |
| `PROMLINES11_UOMREF` | [UNITSETL](LG_XXX_UNITSETL.md) | `LOGICALREF` |  |
| `PROMLINES12_STOCKREF` | [ITEMS](LG_XXX_ITEMS.md) | `LOGICALREF` |  |
| `PROMLINES12_UOMREF` | [UNITSETL](LG_XXX_UNITSETL.md) | `LOGICALREF` |  |
| `PROMLINES13_STOCKREF` | [ITEMS](LG_XXX_ITEMS.md) | `LOGICALREF` |  |
| `PROMLINES13_UOMREF` | [UNITSETL](LG_XXX_UNITSETL.md) | `LOGICALREF` |  |
| `PROMLINES14_STOCKREF` | [ITEMS](LG_XXX_ITEMS.md) | `LOGICALREF` |  |
| `PROMLINES14_UOMREF` | [UNITSETL](LG_XXX_UNITSETL.md) | `LOGICALREF` |  |
| `PROMLINES15_STOCKREF` | [ITEMS](LG_XXX_ITEMS.md) | `LOGICALREF` |  |
| `PROMLINES15_UOMREF` | [UNITSETL](LG_XXX_UNITSETL.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_PRCARDS_I1 | evet | `LOGICALREF` |
| I021_PRCARDS_I2 | evet | `CARDTYPE`, `CODE` |
| I021_PRCARDS_I3 |  | `CARDTYPE`, `DEFINITION_` |
| I021_PRCARDS_I4 |  | `STOCKREF`, `BEGDATE` |
| I021_PRCARDS_I5 | evet | `CARDTYPE`, `PROMLINES17_UOMREF`, `CODE` |
| I021_PRCARDS_I6 |  | `CARDTYPE`, `PROMLINES17_UOMREF`, `DEFINITION_` |
