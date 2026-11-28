---
hide:
  - navigation
---

# L_LDOCNUM

<p class="lede">Belge numaralama tanımları<span class="en">Document numbering definitions</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>L_LDOCNUM</dd></div>
<div><dt>Kapsam</dt><dd>Sistem</dd></div>
<div><dt>Alan</dt><dd>183</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `DOCIDEN`<span class="ty">int?</span> | Numaralanacak belge türü<span class="en">Document type to be numbered</span> |
| 3 | `APPMODULE`<span class="ty">int?</span> |  |
| 4 | `FIRMID`<span class="ty">int?</span> | Firma numarası<span class="en">Firm number</span> |
| 5 | `DIVISID`<span class="ty">int?</span> |  |
| 6 | `WHID`<span class="ty">int?</span> |  |
| 7 | `FACTID`<span class="ty">int?</span> | Fabrika numarası<span class="en">Factory number</span> |
| 8 | `GROUPID`<span class="ty">int?</span> | Kullanıcı grubu numarası<span class="en">User group number</span> |
| 9 | `ROLEID`<span class="ty">int?</span> |  |
| 10 | `USERID`<span class="ty">int?</span> | Kullanıcı kimliği<span class="en">User ID</span> |
| 11 | `FIRSTNUM`<span class="ty">varchar(65)?</span> | İlk numara<span class="en">First number</span> |
| 12 | `LASTNUM`<span class="ty">varchar(65)?</span> |  |
| 13 | `EFFSDATE`<span class="ty">datetime?</span> | Geçerlilik başlangıç tarihi<span class="en">Effective start date</span> |
| 14 | `EFFEDATE`<span class="ty">datetime?</span> | Geçerlilik bitiş tarihi<span class="en">Effective end date</span> |
| 15 | `NUMFORM`<span class="ty">smallint?</span> |  |
| 16 | `LASTASGND`<span class="ty">varchar(65)?</span> |  |
| 17 | `OWNCODE`<span class="ty">varchar(65)?</span> |  |
| 18 | `SEGMENTS1_SEGSTART`<span class="ty">varchar(33)?</span> | 1. segment başlangıç değeri<span class="en">Segment 1 start value</span> |
| 19 | `SEGMENTS1_SEGEND`<span class="ty">varchar(33)?</span> | 1. segment bitiş değeri<span class="en">Segment 1 end value</span> |
| 20 | `SEGMENTS1_SEGLEN`<span class="ty">smallint?</span> | 1. segment uzunluğu<span class="en">Segment 1 length</span> |
| 21 | `SEGMENTS1_SEGATTRB`<span class="ty">smallint?</span> |  |
| 22 | `SEGMENTS1_FILLCH`<span class="ty">smallint?</span> | 1. segment dolgu karakteri<span class="en">Segment 1 fill character</span> |
| 23 | `SEGMENTS1_SEGFORM`<span class="ty">smallint?</span> |  |
| 24 | `SEGMENTS1_INCREM`<span class="ty">smallint?</span> |  |
| 25 | `SEGMENTS1_TXTLANG`<span class="ty">smallint?</span> |  |
| 26 | `SEGMENTS1_RESVD1`<span class="ty">int?</span> | 1. segment rezerve alan 1<span class="en">Segment 1 reserved field 1</span> |
| 27 | `SEGMENTS1_RESVD2`<span class="ty">int?</span> | 1. segment rezerve alan 2<span class="en">Segment 1 reserved field 2</span> |
| 28 | `SEGMENTS2_SEGSTART`<span class="ty">varchar(33)?</span> | 2. segment başlangıç değeri<span class="en">Segment 2 start value</span> |
| 29 | `SEGMENTS2_SEGEND`<span class="ty">varchar(33)?</span> | 2. segment bitiş değeri<span class="en">Segment 2 end value</span> |
| 30 | `SEGMENTS2_SEGLEN`<span class="ty">smallint?</span> | 2. segment uzunluğu<span class="en">Segment 2 length</span> |
| 31 | `SEGMENTS2_SEGATTRB`<span class="ty">smallint?</span> |  |
| 32 | `SEGMENTS2_FILLCH`<span class="ty">smallint?</span> | 2. segment dolgu karakteri<span class="en">Segment 2 fill character</span> |
| 33 | `SEGMENTS2_SEGFORM`<span class="ty">smallint?</span> |  |
| 34 | `SEGMENTS2_INCREM`<span class="ty">smallint?</span> |  |
| 35 | `SEGMENTS2_TXTLANG`<span class="ty">smallint?</span> |  |
| 36 | `SEGMENTS2_RESVD1`<span class="ty">int?</span> | 2. segment rezerve alan 1<span class="en">Segment 2 reserved field 1</span> |
| 37 | `SEGMENTS2_RESVD2`<span class="ty">int?</span> | 2. segment rezerve alan 2<span class="en">Segment 2 reserved field 2</span> |
| 38 | `SEGMENTS3_SEGSTART`<span class="ty">varchar(33)?</span> | 3. segment başlangıç değeri<span class="en">Segment 3 start value</span> |
| 39 | `SEGMENTS3_SEGEND`<span class="ty">varchar(33)?</span> | 3. segment bitiş değeri<span class="en">Segment 3 end value</span> |
| 40 | `SEGMENTS3_SEGLEN`<span class="ty">smallint?</span> | 3. segment uzunluğu<span class="en">Segment 3 length</span> |
| 41 | `SEGMENTS3_SEGATTRB`<span class="ty">smallint?</span> |  |
| 42 | `SEGMENTS3_FILLCH`<span class="ty">smallint?</span> | 3. segment dolgu karakteri<span class="en">Segment 3 fill character</span> |
| 43 | `SEGMENTS3_SEGFORM`<span class="ty">smallint?</span> |  |
| 44 | `SEGMENTS3_INCREM`<span class="ty">smallint?</span> |  |
| 45 | `SEGMENTS3_TXTLANG`<span class="ty">smallint?</span> |  |
| 46 | `SEGMENTS3_RESVD1`<span class="ty">int?</span> | 3. segment rezerve alan 1<span class="en">Segment 3 reserved field 1</span> |
| 47 | `SEGMENTS3_RESVD2`<span class="ty">int?</span> | 3. segment rezerve alan 2<span class="en">Segment 3 reserved field 2</span> |
| 48 | `SEGMENTS4_SEGSTART`<span class="ty">varchar(33)?</span> | 4. segment başlangıç değeri<span class="en">Segment 4 start value</span> |
| 49 | `SEGMENTS4_SEGEND`<span class="ty">varchar(33)?</span> | 4. segment bitiş değeri<span class="en">Segment 4 end value</span> |
| 50 | `SEGMENTS4_SEGLEN`<span class="ty">smallint?</span> | 4. segment uzunluğu<span class="en">Segment 4 length</span> |
| 51 | `SEGMENTS4_SEGATTRB`<span class="ty">smallint?</span> |  |
| 52 | `SEGMENTS4_FILLCH`<span class="ty">smallint?</span> | 4. segment dolgu karakteri<span class="en">Segment 4 fill character</span> |
| 53 | `SEGMENTS4_SEGFORM`<span class="ty">smallint?</span> |  |
| 54 | `SEGMENTS4_INCREM`<span class="ty">smallint?</span> |  |
| 55 | `SEGMENTS4_TXTLANG`<span class="ty">smallint?</span> |  |
| 56 | `SEGMENTS4_RESVD1`<span class="ty">int?</span> | 4. segment rezerve alan 1<span class="en">Segment 4 reserved field 1</span> |
| 57 | `SEGMENTS4_RESVD2`<span class="ty">int?</span> | 4. segment rezerve alan 2<span class="en">Segment 4 reserved field 2</span> |
| 58 | `SEGMENTS5_SEGSTART`<span class="ty">varchar(33)?</span> | 5. segment başlangıç değeri<span class="en">Segment 5 start value</span> |
| 59 | `SEGMENTS5_SEGEND`<span class="ty">varchar(33)?</span> | 5. segment bitiş değeri<span class="en">Segment 5 end value</span> |
| 60 | `SEGMENTS5_SEGLEN`<span class="ty">smallint?</span> | 5. segment uzunluğu<span class="en">Segment 5 length</span> |
| 61 | `SEGMENTS5_SEGATTRB`<span class="ty">smallint?</span> |  |
| 62 | `SEGMENTS5_FILLCH`<span class="ty">smallint?</span> | 5. segment dolgu karakteri<span class="en">Segment 5 fill character</span> |
| 63 | `SEGMENTS5_SEGFORM`<span class="ty">smallint?</span> |  |
| 64 | `SEGMENTS5_INCREM`<span class="ty">smallint?</span> |  |
| 65 | `SEGMENTS5_TXTLANG`<span class="ty">smallint?</span> |  |
| 66 | `SEGMENTS5_RESVD1`<span class="ty">int?</span> | 5. segment rezerve alan 1<span class="en">Segment 5 reserved field 1</span> |
| 67 | `SEGMENTS5_RESVD2`<span class="ty">int?</span> | 5. segment rezerve alan 2<span class="en">Segment 5 reserved field 2</span> |
| 68 | `SEGMENTS6_SEGSTART`<span class="ty">varchar(33)?</span> | 6. segment başlangıç değeri<span class="en">Segment 6 start value</span> |
| 69 | `SEGMENTS6_SEGEND`<span class="ty">varchar(33)?</span> | 6. segment bitiş değeri<span class="en">Segment 6 end value</span> |
| 70 | `SEGMENTS6_SEGLEN`<span class="ty">smallint?</span> | 6. segment uzunluğu<span class="en">Segment 6 length</span> |
| 71 | `SEGMENTS6_SEGATTRB`<span class="ty">smallint?</span> |  |
| 72 | `SEGMENTS6_FILLCH`<span class="ty">smallint?</span> | 6. segment dolgu karakteri<span class="en">Segment 6 fill character</span> |
| 73 | `SEGMENTS6_SEGFORM`<span class="ty">smallint?</span> |  |
| 74 | `SEGMENTS6_INCREM`<span class="ty">smallint?</span> |  |
| 75 | `SEGMENTS6_TXTLANG`<span class="ty">smallint?</span> |  |
| 76 | `SEGMENTS6_RESVD1`<span class="ty">int?</span> | 6. segment rezerve alan 1<span class="en">Segment 6 reserved field 1</span> |
| 77 | `SEGMENTS6_RESVD2`<span class="ty">int?</span> | 6. segment rezerve alan 2<span class="en">Segment 6 reserved field 2</span> |
| 78 | `SEGMENTS7_SEGSTART`<span class="ty">varchar(33)?</span> | 7. segment başlangıç değeri<span class="en">Segment 7 start value</span> |
| 79 | `SEGMENTS7_SEGEND`<span class="ty">varchar(33)?</span> | 7. segment bitiş değeri<span class="en">Segment 7 end value</span> |
| 80 | `SEGMENTS7_SEGLEN`<span class="ty">smallint?</span> | 7. segment uzunluğu<span class="en">Segment 7 length</span> |
| 81 | `SEGMENTS7_SEGATTRB`<span class="ty">smallint?</span> |  |
| 82 | `SEGMENTS7_FILLCH`<span class="ty">smallint?</span> | 7. segment dolgu karakteri<span class="en">Segment 7 fill character</span> |
| 83 | `SEGMENTS7_SEGFORM`<span class="ty">smallint?</span> |  |
| 84 | `SEGMENTS7_INCREM`<span class="ty">smallint?</span> |  |
| 85 | `SEGMENTS7_TXTLANG`<span class="ty">smallint?</span> |  |
| 86 | `SEGMENTS7_RESVD1`<span class="ty">int?</span> | 7. segment rezerve alan 1<span class="en">Segment 7 reserved field 1</span> |
| 87 | `SEGMENTS7_RESVD2`<span class="ty">int?</span> | 7. segment rezerve alan 2<span class="en">Segment 7 reserved field 2</span> |
| 88 | `SEGMENTS8_SEGSTART`<span class="ty">varchar(33)?</span> | 8. segment başlangıç değeri<span class="en">Segment 8 start value</span> |
| 89 | `SEGMENTS8_SEGEND`<span class="ty">varchar(33)?</span> | 8. segment bitiş değeri<span class="en">Segment 8 end value</span> |
| 90 | `SEGMENTS8_SEGLEN`<span class="ty">smallint?</span> | 8. segment uzunluğu<span class="en">Segment 8 length</span> |
| 91 | `SEGMENTS8_SEGATTRB`<span class="ty">smallint?</span> |  |
| 92 | `SEGMENTS8_FILLCH`<span class="ty">smallint?</span> | 8. segment dolgu karakteri<span class="en">Segment 8 fill character</span> |
| 93 | `SEGMENTS8_SEGFORM`<span class="ty">smallint?</span> |  |
| 94 | `SEGMENTS8_INCREM`<span class="ty">smallint?</span> |  |
| 95 | `SEGMENTS8_TXTLANG`<span class="ty">smallint?</span> |  |
| 96 | `SEGMENTS8_RESVD1`<span class="ty">int?</span> | 8. segment rezerve alan 1<span class="en">Segment 8 reserved field 1</span> |
| 97 | `SEGMENTS8_RESVD2`<span class="ty">int?</span> | 8. segment rezerve alan 2<span class="en">Segment 8 reserved field 2</span> |
| 98 | `SEGMENTS9_SEGSTART`<span class="ty">varchar(33)?</span> | 9. segment başlangıç değeri<span class="en">Segment 9 start value</span> |
| 99 | `SEGMENTS9_SEGEND`<span class="ty">varchar(33)?</span> | 9. segment bitiş değeri<span class="en">Segment 9 end value</span> |
| 100 | `SEGMENTS9_SEGLEN`<span class="ty">smallint?</span> | 9. segment uzunluğu<span class="en">Segment 9 length</span> |
| 101 | `SEGMENTS9_SEGATTRB`<span class="ty">smallint?</span> |  |
| 102 | `SEGMENTS9_FILLCH`<span class="ty">smallint?</span> | 9. segment dolgu karakteri<span class="en">Segment 9 fill character</span> |
| 103 | `SEGMENTS9_SEGFORM`<span class="ty">smallint?</span> |  |
| 104 | `SEGMENTS9_INCREM`<span class="ty">smallint?</span> |  |
| 105 | `SEGMENTS9_TXTLANG`<span class="ty">smallint?</span> |  |
| 106 | `SEGMENTS9_RESVD1`<span class="ty">int?</span> | 9. segment rezerve alan 1<span class="en">Segment 9 reserved field 1</span> |
| 107 | `SEGMENTS9_RESVD2`<span class="ty">int?</span> | 9. segment rezerve alan 2<span class="en">Segment 9 reserved field 2</span> |
| 108 | `SEGMENTS10_SEGSTART`<span class="ty">varchar(33)?</span> | 10. segment başlangıç değeri<span class="en">Segment 10 start value</span> |
| 109 | `SEGMENTS10_SEGEND`<span class="ty">varchar(33)?</span> | 10. segment bitiş değeri<span class="en">Segment 10 end value</span> |
| 110 | `SEGMENTS10_SEGLEN`<span class="ty">smallint?</span> | 10. segment uzunluğu<span class="en">Segment 10 length</span> |
| 111 | `SEGMENTS10_SEGATTRB`<span class="ty">smallint?</span> |  |
| 112 | `SEGMENTS10_FILLCH`<span class="ty">smallint?</span> | 10. segment dolgu karakteri<span class="en">Segment 10 fill character</span> |
| 113 | `SEGMENTS10_SEGFORM`<span class="ty">smallint?</span> |  |
| 114 | `SEGMENTS10_INCREM`<span class="ty">smallint?</span> |  |
| 115 | `SEGMENTS10_TXTLANG`<span class="ty">smallint?</span> |  |
| 116 | `SEGMENTS10_RESVD1`<span class="ty">int?</span> | 10. segment rezerve alan 1<span class="en">Segment 10 reserved field 1</span> |
| 117 | `SEGMENTS10_RESVD2`<span class="ty">int?</span> | 10. segment rezerve alan 2<span class="en">Segment 10 reserved field 2</span> |
| 118 | `SEGMENTS11_SEGSTART`<span class="ty">varchar(33)?</span> | 11. segment başlangıç değeri<span class="en">Segment 11 start value</span> |
| 119 | `SEGMENTS11_SEGEND`<span class="ty">varchar(33)?</span> | 11. segment bitiş değeri<span class="en">Segment 11 end value</span> |
| 120 | `SEGMENTS11_SEGLEN`<span class="ty">smallint?</span> | 11. segment uzunluğu<span class="en">Segment 11 length</span> |
| 121 | `SEGMENTS11_SEGATTRB`<span class="ty">smallint?</span> |  |
| 122 | `SEGMENTS11_FILLCH`<span class="ty">smallint?</span> | 11. segment dolgu karakteri<span class="en">Segment 11 fill character</span> |
| 123 | `SEGMENTS11_SEGFORM`<span class="ty">smallint?</span> |  |
| 124 | `SEGMENTS11_INCREM`<span class="ty">smallint?</span> |  |
| 125 | `SEGMENTS11_TXTLANG`<span class="ty">smallint?</span> |  |
| 126 | `SEGMENTS11_RESVD1`<span class="ty">int?</span> | 11. segment rezerve alan 1<span class="en">Segment 11 reserved field 1</span> |
| 127 | `SEGMENTS11_RESVD2`<span class="ty">int?</span> | 11. segment rezerve alan 2<span class="en">Segment 11 reserved field 2</span> |
| 128 | `SEGMENTS12_SEGSTART`<span class="ty">varchar(33)?</span> | 12. segment başlangıç değeri<span class="en">Segment 12 start value</span> |
| 129 | `SEGMENTS12_SEGEND`<span class="ty">varchar(33)?</span> | 12. segment bitiş değeri<span class="en">Segment 12 end value</span> |
| 130 | `SEGMENTS12_SEGLEN`<span class="ty">smallint?</span> | 12. segment uzunluğu<span class="en">Segment 12 length</span> |
| 131 | `SEGMENTS12_SEGATTRB`<span class="ty">smallint?</span> |  |
| 132 | `SEGMENTS12_FILLCH`<span class="ty">smallint?</span> | 12. segment dolgu karakteri<span class="en">Segment 12 fill character</span> |
| 133 | `SEGMENTS12_SEGFORM`<span class="ty">smallint?</span> |  |
| 134 | `SEGMENTS12_INCREM`<span class="ty">smallint?</span> |  |
| 135 | `SEGMENTS12_TXTLANG`<span class="ty">smallint?</span> |  |
| 136 | `SEGMENTS12_RESVD1`<span class="ty">int?</span> | 12. segment rezerve alan 1<span class="en">Segment 12 reserved field 1</span> |
| 137 | `SEGMENTS12_RESVD2`<span class="ty">int?</span> | 12. segment rezerve alan 2<span class="en">Segment 12 reserved field 2</span> |
| 138 | `SEGMENTS13_SEGSTART`<span class="ty">varchar(33)?</span> | 13. segment başlangıç değeri<span class="en">Segment 13 start value</span> |
| 139 | `SEGMENTS13_SEGEND`<span class="ty">varchar(33)?</span> | 13. segment bitiş değeri<span class="en">Segment 13 end value</span> |
| 140 | `SEGMENTS13_SEGLEN`<span class="ty">smallint?</span> | 13. segment uzunluğu<span class="en">Segment 13 length</span> |
| 141 | `SEGMENTS13_SEGATTRB`<span class="ty">smallint?</span> |  |
| 142 | `SEGMENTS13_FILLCH`<span class="ty">smallint?</span> | 13. segment dolgu karakteri<span class="en">Segment 13 fill character</span> |
| 143 | `SEGMENTS13_SEGFORM`<span class="ty">smallint?</span> |  |
| 144 | `SEGMENTS13_INCREM`<span class="ty">smallint?</span> |  |
| 145 | `SEGMENTS13_TXTLANG`<span class="ty">smallint?</span> |  |
| 146 | `SEGMENTS13_RESVD1`<span class="ty">int?</span> | 13. segment rezerve alan 1<span class="en">Segment 13 reserved field 1</span> |
| 147 | `SEGMENTS13_RESVD2`<span class="ty">int?</span> | 13. segment rezerve alan 2<span class="en">Segment 13 reserved field 2</span> |
| 148 | `SEGMENTS14_SEGSTART`<span class="ty">varchar(33)?</span> | 14. segment başlangıç değeri<span class="en">Segment 14 start value</span> |
| 149 | `SEGMENTS14_SEGEND`<span class="ty">varchar(33)?</span> | 14. segment bitiş değeri<span class="en">Segment 14 end value</span> |
| 150 | `SEGMENTS14_SEGLEN`<span class="ty">smallint?</span> | 14. segment uzunluğu<span class="en">Segment 14 length</span> |
| 151 | `SEGMENTS14_SEGATTRB`<span class="ty">smallint?</span> |  |
| 152 | `SEGMENTS14_FILLCH`<span class="ty">smallint?</span> | 14. segment dolgu karakteri<span class="en">Segment 14 fill character</span> |
| 153 | `SEGMENTS14_SEGFORM`<span class="ty">smallint?</span> |  |
| 154 | `SEGMENTS14_INCREM`<span class="ty">smallint?</span> |  |
| 155 | `SEGMENTS14_TXTLANG`<span class="ty">smallint?</span> |  |
| 156 | `SEGMENTS14_RESVD1`<span class="ty">int?</span> | 14. segment rezerve alan 1<span class="en">Segment 14 reserved field 1</span> |
| 157 | `SEGMENTS14_RESVD2`<span class="ty">int?</span> | 14. segment rezerve alan 2<span class="en">Segment 14 reserved field 2</span> |
| 158 | `SEGMENTS15_SEGSTART`<span class="ty">varchar(33)?</span> | 15. segment başlangıç değeri<span class="en">Segment 15 start value</span> |
| 159 | `SEGMENTS15_SEGEND`<span class="ty">varchar(33)?</span> | 15. segment bitiş değeri<span class="en">Segment 15 end value</span> |
| 160 | `SEGMENTS15_SEGLEN`<span class="ty">smallint?</span> | 15. segment uzunluğu<span class="en">Segment 15 length</span> |
| 161 | `SEGMENTS15_SEGATTRB`<span class="ty">smallint?</span> |  |
| 162 | `SEGMENTS15_FILLCH`<span class="ty">smallint?</span> | 15. segment dolgu karakteri<span class="en">Segment 15 fill character</span> |
| 163 | `SEGMENTS15_SEGFORM`<span class="ty">smallint?</span> |  |
| 164 | `SEGMENTS15_INCREM`<span class="ty">smallint?</span> |  |
| 165 | `SEGMENTS15_TXTLANG`<span class="ty">smallint?</span> |  |
| 166 | `SEGMENTS15_RESVD1`<span class="ty">int?</span> | 15. segment rezerve alan 1<span class="en">Segment 15 reserved field 1</span> |
| 167 | `SEGMENTS15_RESVD2`<span class="ty">int?</span> | 15. segment rezerve alan 2<span class="en">Segment 15 reserved field 2</span> |
| 168 | `SEGMENTS16_SEGSTART`<span class="ty">varchar(33)?</span> | 16. segment başlangıç değeri<span class="en">Segment 16 start value</span> |
| 169 | `SEGMENTS16_SEGEND`<span class="ty">varchar(33)?</span> | 16. segment bitiş değeri<span class="en">Segment 16 end value</span> |
| 170 | `SEGMENTS16_SEGLEN`<span class="ty">smallint?</span> | 16. segment uzunluğu<span class="en">Segment 16 length</span> |
| 171 | `SEGMENTS16_SEGATTRB`<span class="ty">smallint?</span> |  |
| 172 | `SEGMENTS16_FILLCH`<span class="ty">smallint?</span> | 16. segment dolgu karakteri<span class="en">Segment 16 fill character</span> |
| 173 | `SEGMENTS16_SEGFORM`<span class="ty">smallint?</span> |  |
| 174 | `SEGMENTS16_INCREM`<span class="ty">smallint?</span> |  |
| 175 | `SEGMENTS16_TXTLANG`<span class="ty">smallint?</span> |  |
| 176 | `SEGMENTS16_RESVD1`<span class="ty">int?</span> | 16. segment rezerve alan 1<span class="en">Segment 16 reserved field 1</span> |
| 177 | `SEGMENTS16_RESVD2`<span class="ty">int?</span> | 16. segment rezerve alan 2<span class="en">Segment 16 reserved field 2</span> |
| 178 | `WORKID`<span class="ty">int?</span> |  |
| 179 | `PLACEREF`<span class="ty">int?</span> |  |
| 180 | `SPECODE`<span class="ty">varchar(11)?</span> | Özel kod<span class="en">Special code</span> |
| 181 | `PLACECODE`<span class="ty">varchar(33)?</span> |  |
| 182 | `WORKAREA`<span class="ty">smallint?</span> |  |
| 183 | `TERMID`<span class="ty">int?</span> |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| LDOCNUM_I1 | evet | `LOGICALREF` |
| LDOCNUM_I2 |  | `DOCIDEN`, `APPMODULE`, `ROLEID`, `FIRMID`, `DIVISID`, `WHID`, `FACTID`, `GROUPID`, `USERID`, `EFFSDATE`, `EFFEDATE`, `TERMID` |
