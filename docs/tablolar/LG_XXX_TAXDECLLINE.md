---
hide:
  - navigation
---

# TAXDECLLINE

<p class="lede">Vergi beyannamesi satırları<span class="en">Tax declaration lines</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_TAXDECLLINE</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>176</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `TAXDECLREF`<span class="ty">int?</span> | Beyanname referansı<span class="en">Tax declaration reference</span> |
| 3 | `LISTTYP`<span class="ty">smallint?</span> |  |
| 4 | `LINENR`<span class="ty">int?</span> | Satır numarası<span class="en">Line number</span> |
| 5 | `TXTARR1`<span class="ty">varchar(201)?</span> |  |
| 6 | `TXTARR2`<span class="ty">varchar(201)?</span> |  |
| 7 | `TXTARR3`<span class="ty">varchar(201)?</span> |  |
| 8 | `TXTARR4`<span class="ty">varchar(201)?</span> |  |
| 9 | `TXTARR5`<span class="ty">varchar(201)?</span> |  |
| 10 | `TXTARR6`<span class="ty">varchar(201)?</span> |  |
| 11 | `TXTARR7`<span class="ty">varchar(201)?</span> |  |
| 12 | `TXTARR8`<span class="ty">varchar(201)?</span> |  |
| 13 | `TXTARR9`<span class="ty">varchar(201)?</span> |  |
| 14 | `TXTARR10`<span class="ty">varchar(201)?</span> |  |
| 15 | `TXTARR11`<span class="ty">varchar(201)?</span> |  |
| 16 | `TXTARR12`<span class="ty">varchar(201)?</span> |  |
| 17 | `TXTARR13`<span class="ty">varchar(201)?</span> |  |
| 18 | `TXTARR14`<span class="ty">varchar(201)?</span> |  |
| 19 | `TXTARR15`<span class="ty">varchar(201)?</span> |  |
| 20 | `TXTARR16`<span class="ty">varchar(201)?</span> |  |
| 21 | `TXTARR17`<span class="ty">varchar(201)?</span> |  |
| 22 | `TXTARR18`<span class="ty">varchar(201)?</span> |  |
| 23 | `TXTARR19`<span class="ty">varchar(201)?</span> |  |
| 24 | `TXTARR20`<span class="ty">varchar(201)?</span> |  |
| 25 | `TXTARR21`<span class="ty">varchar(201)?</span> |  |
| 26 | `TXTARR22`<span class="ty">varchar(201)?</span> |  |
| 27 | `TXTARR23`<span class="ty">varchar(201)?</span> |  |
| 28 | `TXTARR24`<span class="ty">varchar(201)?</span> |  |
| 29 | `TXTARR25`<span class="ty">varchar(201)?</span> |  |
| 30 | `DTARR1`<span class="ty">datetime?</span> |  |
| 31 | `DTARR2`<span class="ty">datetime?</span> |  |
| 32 | `DTARR3`<span class="ty">datetime?</span> |  |
| 33 | `NUMARR1`<span class="ty">float?</span> | Sayısal değer 1<span class="en">Numeric value 1</span> |
| 34 | `NUMARR2`<span class="ty">float?</span> | Sayısal değer 2<span class="en">Numeric value 2</span> |
| 35 | `NUMARR3`<span class="ty">float?</span> | Sayısal değer 3<span class="en">Numeric value 3</span> |
| 36 | `NUMARR4`<span class="ty">float?</span> | Sayısal değer 4<span class="en">Numeric value 4</span> |
| 37 | `NUMARR5`<span class="ty">float?</span> | Sayısal değer 5<span class="en">Numeric value 5</span> |
| 38 | `NUMARR6`<span class="ty">float?</span> | Sayısal değer 6<span class="en">Numeric value 6</span> |
| 39 | `NUMARR7`<span class="ty">float?</span> | Sayısal değer 7<span class="en">Numeric value 7</span> |
| 40 | `NUMARR8`<span class="ty">float?</span> | Sayısal değer 8<span class="en">Numeric value 8</span> |
| 41 | `NUMARR9`<span class="ty">float?</span> | Sayısal değer 9<span class="en">Numeric value 9</span> |
| 42 | `NUMARR10`<span class="ty">float?</span> | Sayısal değer 10<span class="en">Numeric value 10</span> |
| 43 | `NUMARR11`<span class="ty">float?</span> | Sayısal değer 11<span class="en">Numeric value 11</span> |
| 44 | `NUMARR12`<span class="ty">float?</span> | Sayısal değer 12<span class="en">Numeric value 12</span> |
| 45 | `NUMARR13`<span class="ty">float?</span> | Sayısal değer 13<span class="en">Numeric value 13</span> |
| 46 | `NUMARR14`<span class="ty">float?</span> | Sayısal değer 14<span class="en">Numeric value 14</span> |
| 47 | `NUMARR15`<span class="ty">float?</span> | Sayısal değer 15<span class="en">Numeric value 15</span> |
| 48 | `INTARR1`<span class="ty">smallint?</span> |  |
| 49 | `INTARR2`<span class="ty">smallint?</span> |  |
| 50 | `INTARR3`<span class="ty">smallint?</span> |  |
| 51 | `INTARR4`<span class="ty">smallint?</span> |  |
| 52 | `INTARR5`<span class="ty">smallint?</span> |  |
| 53 | `ACCARR1_ITEMLEVEL`<span class="ty">smallint?</span> |  |
| 54 | `ACCARR1_ITEMTYPE`<span class="ty">smallint?</span> |  |
| 55 | `ACCARR1_ITEMCODE`<span class="ty">varchar(25)?</span> |  |
| 56 | `ACCARR1_ITEMNAME`<span class="ty">varchar(201)?</span> |  |
| 57 | `ACCARR1_BEGCODE`<span class="ty">varchar(101)?</span> | Hesap aralığı 1 başlangıç kodu<span class="en">Account range 1 start code</span> |
| 58 | `ACCARR1_ENDCODE`<span class="ty">varchar(101)?</span> | Hesap aralığı 1 bitiş kodu<span class="en">Account range 1 end code</span> |
| 59 | `ACCARR1_ACCTYPE`<span class="ty">smallint?</span> |  |
| 60 | `ACCARR1_REMTYPE`<span class="ty">smallint?</span> |  |
| 61 | `ACCARR1_TOTTYPE`<span class="ty">smallint?</span> |  |
| 62 | `ACCARR1_FORMULA`<span class="ty">varchar(201)?</span> | Hesap aralığı 1 formülü<span class="en">Account range 1 formula</span> |
| 63 | `ACCARR1_TOTAL`<span class="ty">float?</span> | Hesap aralığı 1 toplamı<span class="en">Account range 1 total</span> |
| 64 | `ACCARR2_ITEMLEVEL`<span class="ty">smallint?</span> |  |
| 65 | `ACCARR2_ITEMTYPE`<span class="ty">smallint?</span> |  |
| 66 | `ACCARR2_ITEMCODE`<span class="ty">varchar(25)?</span> |  |
| 67 | `ACCARR2_ITEMNAME`<span class="ty">varchar(201)?</span> |  |
| 68 | `ACCARR2_BEGCODE`<span class="ty">varchar(101)?</span> | Hesap aralığı 2 başlangıç kodu<span class="en">Account range 2 start code</span> |
| 69 | `ACCARR2_ENDCODE`<span class="ty">varchar(101)?</span> | Hesap aralığı 2 bitiş kodu<span class="en">Account range 2 end code</span> |
| 70 | `ACCARR2_ACCTYPE`<span class="ty">smallint?</span> |  |
| 71 | `ACCARR2_REMTYPE`<span class="ty">smallint?</span> |  |
| 72 | `ACCARR2_TOTTYPE`<span class="ty">smallint?</span> |  |
| 73 | `ACCARR2_FORMULA`<span class="ty">varchar(201)?</span> | Hesap aralığı 2 formülü<span class="en">Account range 2 formula</span> |
| 74 | `ACCARR2_TOTAL`<span class="ty">float?</span> | Hesap aralığı 2 toplamı<span class="en">Account range 2 total</span> |
| 75 | `ACCARR3_ITEMLEVEL`<span class="ty">smallint?</span> |  |
| 76 | `ACCARR3_ITEMTYPE`<span class="ty">smallint?</span> |  |
| 77 | `ACCARR3_ITEMCODE`<span class="ty">varchar(25)?</span> |  |
| 78 | `ACCARR3_ITEMNAME`<span class="ty">varchar(201)?</span> |  |
| 79 | `ACCARR3_BEGCODE`<span class="ty">varchar(101)?</span> | Hesap aralığı 3 başlangıç kodu<span class="en">Account range 3 start code</span> |
| 80 | `ACCARR3_ENDCODE`<span class="ty">varchar(101)?</span> | Hesap aralığı 3 bitiş kodu<span class="en">Account range 3 end code</span> |
| 81 | `ACCARR3_ACCTYPE`<span class="ty">smallint?</span> |  |
| 82 | `ACCARR3_REMTYPE`<span class="ty">smallint?</span> |  |
| 83 | `ACCARR3_TOTTYPE`<span class="ty">smallint?</span> |  |
| 84 | `ACCARR3_FORMULA`<span class="ty">varchar(201)?</span> | Hesap aralığı 3 formülü<span class="en">Account range 3 formula</span> |
| 85 | `ACCARR3_TOTAL`<span class="ty">float?</span> | Hesap aralığı 3 toplamı<span class="en">Account range 3 total</span> |
| 86 | `ACCARR4_ITEMLEVEL`<span class="ty">smallint?</span> |  |
| 87 | `ACCARR4_ITEMTYPE`<span class="ty">smallint?</span> |  |
| 88 | `ACCARR4_ITEMCODE`<span class="ty">varchar(25)?</span> |  |
| 89 | `ACCARR4_ITEMNAME`<span class="ty">varchar(201)?</span> |  |
| 90 | `ACCARR4_BEGCODE`<span class="ty">varchar(101)?</span> | Hesap aralığı 4 başlangıç kodu<span class="en">Account range 4 start code</span> |
| 91 | `ACCARR4_ENDCODE`<span class="ty">varchar(101)?</span> | Hesap aralığı 4 bitiş kodu<span class="en">Account range 4 end code</span> |
| 92 | `ACCARR4_ACCTYPE`<span class="ty">smallint?</span> |  |
| 93 | `ACCARR4_REMTYPE`<span class="ty">smallint?</span> |  |
| 94 | `ACCARR4_TOTTYPE`<span class="ty">smallint?</span> |  |
| 95 | `ACCARR4_FORMULA`<span class="ty">varchar(201)?</span> | Hesap aralığı 4 formülü<span class="en">Account range 4 formula</span> |
| 96 | `ACCARR4_TOTAL`<span class="ty">float?</span> | Hesap aralığı 4 toplamı<span class="en">Account range 4 total</span> |
| 97 | `ACCARR5_ITEMLEVEL`<span class="ty">smallint?</span> |  |
| 98 | `ACCARR5_ITEMTYPE`<span class="ty">smallint?</span> |  |
| 99 | `ACCARR5_ITEMCODE`<span class="ty">varchar(25)?</span> |  |
| 100 | `ACCARR5_ITEMNAME`<span class="ty">varchar(201)?</span> |  |
| 101 | `ACCARR5_BEGCODE`<span class="ty">varchar(101)?</span> | Hesap aralığı 5 başlangıç kodu<span class="en">Account range 5 start code</span> |
| 102 | `ACCARR5_ENDCODE`<span class="ty">varchar(101)?</span> | Hesap aralığı 5 bitiş kodu<span class="en">Account range 5 end code</span> |
| 103 | `ACCARR5_ACCTYPE`<span class="ty">smallint?</span> |  |
| 104 | `ACCARR5_REMTYPE`<span class="ty">smallint?</span> |  |
| 105 | `ACCARR5_TOTTYPE`<span class="ty">smallint?</span> |  |
| 106 | `ACCARR5_FORMULA`<span class="ty">varchar(201)?</span> | Hesap aralığı 5 formülü<span class="en">Account range 5 formula</span> |
| 107 | `ACCARR5_TOTAL`<span class="ty">float?</span> | Hesap aralığı 5 toplamı<span class="en">Account range 5 total</span> |
| 108 | `ACCARR6_ITEMLEVEL`<span class="ty">smallint?</span> |  |
| 109 | `ACCARR6_ITEMTYPE`<span class="ty">smallint?</span> |  |
| 110 | `ACCARR6_ITEMCODE`<span class="ty">varchar(25)?</span> |  |
| 111 | `ACCARR6_ITEMNAME`<span class="ty">varchar(201)?</span> |  |
| 112 | `ACCARR6_BEGCODE`<span class="ty">varchar(101)?</span> | Hesap aralığı 6 başlangıç kodu<span class="en">Account range 6 start code</span> |
| 113 | `ACCARR6_ENDCODE`<span class="ty">varchar(101)?</span> | Hesap aralığı 6 bitiş kodu<span class="en">Account range 6 end code</span> |
| 114 | `ACCARR6_ACCTYPE`<span class="ty">smallint?</span> |  |
| 115 | `ACCARR6_REMTYPE`<span class="ty">smallint?</span> |  |
| 116 | `ACCARR6_TOTTYPE`<span class="ty">smallint?</span> |  |
| 117 | `ACCARR6_FORMULA`<span class="ty">varchar(201)?</span> | Hesap aralığı 6 formülü<span class="en">Account range 6 formula</span> |
| 118 | `ACCARR6_TOTAL`<span class="ty">float?</span> | Hesap aralığı 6 toplamı<span class="en">Account range 6 total</span> |
| 119 | `ACCARR7_ITEMLEVEL`<span class="ty">smallint?</span> |  |
| 120 | `ACCARR7_ITEMTYPE`<span class="ty">smallint?</span> |  |
| 121 | `ACCARR7_ITEMCODE`<span class="ty">varchar(25)?</span> |  |
| 122 | `ACCARR7_ITEMNAME`<span class="ty">varchar(201)?</span> |  |
| 123 | `ACCARR7_BEGCODE`<span class="ty">varchar(101)?</span> | Hesap aralığı 7 başlangıç kodu<span class="en">Account range 7 start code</span> |
| 124 | `ACCARR7_ENDCODE`<span class="ty">varchar(101)?</span> | Hesap aralığı 7 bitiş kodu<span class="en">Account range 7 end code</span> |
| 125 | `ACCARR7_ACCTYPE`<span class="ty">smallint?</span> |  |
| 126 | `ACCARR7_REMTYPE`<span class="ty">smallint?</span> |  |
| 127 | `ACCARR7_TOTTYPE`<span class="ty">smallint?</span> |  |
| 128 | `ACCARR7_FORMULA`<span class="ty">varchar(201)?</span> | Hesap aralığı 7 formülü<span class="en">Account range 7 formula</span> |
| 129 | `ACCARR7_TOTAL`<span class="ty">float?</span> | Hesap aralığı 7 toplamı<span class="en">Account range 7 total</span> |
| 130 | `SITEID`<span class="ty">int?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 131 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 132 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 133 | `ORGLOGOID`<span class="ty">varchar(25)?</span> |  |
| 134 | `TAXDECCHCK1`<span class="ty">smallint?</span> |  |
| 135 | `TAXDECCHCK2`<span class="ty">smallint?</span> |  |
| 136 | `TAXDECCHCK3`<span class="ty">smallint?</span> |  |
| 137 | `TAXDECCHCK4`<span class="ty">smallint?</span> |  |
| 138 | `COUNTRYCODE`<span class="ty">varchar(9)?</span> | Ülke kodu<span class="en">Country code</span> |
| 139 | `ITEMDEFS`<span class="ty">varchar(256)?</span> |  |
| 140 | `ITEMAMOUNTS`<span class="ty">varchar(256)?</span> |  |
| 141 | `TAXASSESSMENTTYPE`<span class="ty">smallint?</span> |  |
| 142 | `ACCARR9_ITEMCODE`<span class="ty">varchar(25)?</span> |  |
| 143 | `ACCARR9_ITEMNAME`<span class="ty">varchar(201)?</span> |  |
| 144 | `ACCARR9_BEGCODE`<span class="ty">varchar(101)?</span> | Hesap aralığı 9 başlangıç kodu<span class="en">Account range 9 start code</span> |
| 145 | `ACCARR8_TOTAL`<span class="ty">float?</span> | Hesap aralığı 8 toplamı<span class="en">Account range 8 total</span> |
| 146 | `ACCARR9_ITEMLEVEL`<span class="ty">smallint?</span> |  |
| 147 | `ACCARR9_ITEMTYPE`<span class="ty">smallint?</span> |  |
| 148 | `ACCARR9_TOTTYPE`<span class="ty">smallint?</span> |  |
| 149 | `ACCARR9_FORMULA`<span class="ty">varchar(201)?</span> | Hesap aralığı 9 formülü<span class="en">Account range 9 formula</span> |
| 150 | `ACCARR9_TOTAL`<span class="ty">float?</span> | Hesap aralığı 9 toplamı<span class="en">Account range 9 total</span> |
| 151 | `ACCARR9_ENDCODE`<span class="ty">varchar(101)?</span> | Hesap aralığı 9 bitiş kodu<span class="en">Account range 9 end code</span> |
| 152 | `ACCARR9_ACCTYPE`<span class="ty">smallint?</span> |  |
| 153 | `ACCARR9_REMTYPE`<span class="ty">smallint?</span> |  |
| 154 | `ACCARR8_ITEMTYPE`<span class="ty">smallint?</span> |  |
| 155 | `ACCARR8_ITEMCODE`<span class="ty">varchar(25)?</span> |  |
| 156 | `ACCARR8_ITEMNAME`<span class="ty">varchar(201)?</span> |  |
| 157 | `INTARR6`<span class="ty">smallint?</span> |  |
| 158 | `INTARR7`<span class="ty">smallint?</span> |  |
| 159 | `ACCARR8_ITEMLEVEL`<span class="ty">smallint?</span> |  |
| 160 | `ACCARR8_REMTYPE`<span class="ty">smallint?</span> |  |
| 161 | `ACCARR8_TOTTYPE`<span class="ty">smallint?</span> |  |
| 162 | `ACCARR8_FORMULA`<span class="ty">varchar(201)?</span> | Hesap aralığı 8 formülü<span class="en">Account range 8 formula</span> |
| 163 | `ACCARR8_BEGCODE`<span class="ty">varchar(101)?</span> | Hesap aralığı 8 başlangıç kodu<span class="en">Account range 8 start code</span> |
| 164 | `ACCARR8_ENDCODE`<span class="ty">varchar(101)?</span> | Hesap aralığı 8 bitiş kodu<span class="en">Account range 8 end code</span> |
| 165 | `ACCARR8_ACCTYPE`<span class="ty">smallint?</span> |  |
| 166 | `ACCARR10_REMTYPE`<span class="ty">smallint?</span> |  |
| 167 | `ACCARR10_ACCTYPE`<span class="ty">smallint?</span> |  |
| 168 | `ACCARR10_TOTTYPE`<span class="ty">smallint?</span> |  |
| 169 | `ACCARR10_TOTAL`<span class="ty">float?</span> | Hesap aralığı 10 toplamı<span class="en">Account range 10 total</span> |
| 170 | `ACCARR10_FORMULA`<span class="ty">varchar(201)?</span> | Hesap aralığı 10 formülü<span class="en">Account range 10 formula</span> |
| 171 | `ACCARR10_ENDCODE`<span class="ty">varchar(101)?</span> | Hesap aralığı 10 bitiş kodu<span class="en">Account range 10 end code</span> |
| 172 | `ACCARR10_ITEMTYPE`<span class="ty">smallint?</span> |  |
| 173 | `ACCARR10_ITEMLEVEL`<span class="ty">smallint?</span> |  |
| 174 | `ACCARR10_ITEMCODE`<span class="ty">varchar(25)?</span> |  |
| 175 | `ACCARR10_BEGCODE`<span class="ty">varchar(101)?</span> | Hesap aralığı 10 başlangıç kodu<span class="en">Account range 10 start code</span> |
| 176 | `ACCARR10_ITEMNAME`<span class="ty">varchar(201)?</span> |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_TAXDECLLINE_I1 | evet | `LOGICALREF` |
| I021_TAXDECLLINE_I2 |  | `TAXDECLREF`, `LISTTYP`, `LINENR` |
