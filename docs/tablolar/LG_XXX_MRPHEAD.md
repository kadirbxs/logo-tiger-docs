---
hide:
  - navigation
---

# MRPHEAD

<p class="lede">MRP ve MPS başlıkları<span class="en">MRP and MPS headers</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_MRPHEAD</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>73</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `CODE`<span class="ty">varchar(25)?</span> | Kod<span class="en">Code</span> |
| 3 | `DEFINITION_`<span class="ty">varchar(51)?</span> | Açıklama<span class="en">Description</span> |
| 4 | `RUNTYPE`<span class="ty">smallint?</span> | Planlama türü<span class="en">Planning type</span> |
| 5 | `RUNDATE`<span class="ty">datetime?</span> | Planlama tarihi<span class="en">Planning date</span> |
| 6 | `USERNO`<span class="ty">smallint?</span> | Kullanıcı numarası<span class="en">User number</span> |
| 7 | `FACTNO`<span class="ty">smallint?</span> | Fabrika numarası<span class="en">Plant number</span> |
| 8 | `BEGDATE`<span class="ty">datetime?</span> | Başlangıç tarihi<span class="en">Beginning date</span> |
| 9 | `ENDDATE`<span class="ty">datetime?</span> | Bitiş tarihi<span class="en">End date</span> |
| 10 | `ACTIVE`<span class="ty">smallint?</span> | Kullanım durumu<span class="en">Usage status</span> |
| 11 | `DAYCNT`<span class="ty">smallint?</span> | Gün sayısı<span class="en">Number of days</span> |
| 12 | `WEEKCNT`<span class="ty">smallint?</span> | Hafta sayısı<span class="en">Number of weeks</span> |
| 13 | `MONTHCNT`<span class="ty">smallint?</span> | Ay sayısı<span class="en">Number of months</span> |
| 14 | `FROZCNT`<span class="ty">smallint?</span> | Sabitlenecek günler<span class="en">Days that will be fixed</span> |
| 15 | `CHANGEFROZ`<span class="ty">smallint?</span> | Kesinleşen günler değişim durumu<span class="en">Fixed days changing status</span> |
| 16 | `WKDYPAR`<span class="ty">smallint?</span> | Haftadan günlere dağıtım parametreleri<span class="en">From week to days distributing parameters</span> |
| 17 | `MODYPAR`<span class="ty">smallint?</span> | Aydan günlere dağıtım parametreleri<span class="en">From month to days distributing parameters</span> |
| 18 | `TMPINPAR`<span class="ty">smallint?</span> | Konsinye girişleri eklenecek<span class="en">Consignments received will be added</span> |
| 19 | `SALORDPAR`<span class="ty">smallint?</span> | İndirilecek alınan siparişler<span class="en">Sales orders will be reduced</span> |
| 20 | `PURORDPAR`<span class="ty">smallint?</span> | Verilen siparişler eklenecek<span class="en">Purchase orders will be added</span> |
| 21 | `PLNINPAR`<span class="ty">smallint?</span> | Planlanan girişler eklenecek<span class="en">Planned inputs will be added</span> |
| 22 | `PLNOUTPAR`<span class="ty">smallint?</span> | İndirilecek planlanan çıkışlar<span class="en">Planned outputs will be reduced</span> |
| 23 | `SALREZPAR`<span class="ty">smallint?</span> | Yalnızca rezerve satış siparişleri düşülür<span class="en">Only reserved sales orders are deducted</span> |
| 24 | `WHLIST1`<span class="ty">varchar(251)?</span> | Ambar listesi 1<span class="en">Warehouse list 1</span> |
| 25 | `WHLIST2`<span class="ty">varchar(251)?</span> | Ambar listesi 2<span class="en">Warehouse list 2</span> |
| 26 | `WHLIST3`<span class="ty">varchar(251)?</span> | Ambar listesi 3<span class="en">Warehouse list 3</span> |
| 27 | `WHLIST4`<span class="ty">varchar(251)?</span> | Ambar listesi 4<span class="en">Warehouse list 4</span> |
| 28 | `MPSFORSORD`<span class="ty">smallint?</span> | Siparişler için MPS<span class="en">MPS for orders</span> |
| 29 | `DEMFICHEPAR`<span class="ty">smallint?</span> | Talep fişleri silinecek<span class="en">Demand fiches will be deleted</span> |
| 30 | `DEPMPS`<span class="ty">smallint?</span> | Bağımlı/Bağımsız MRP<span class="en">Dependent / independent MRP</span> |
| 31 | `CHKRESOCC`<span class="ty">smallint?</span> | Kaynak kullanımı<span class="en">Resource usage</span> |
| 32 | `WHLIST5`<span class="ty">varchar(251)?</span> | Ambar listesi 5<span class="en">Warehouse list 5</span> |
| 33 | `WHLIST6`<span class="ty">varchar(251)?</span> | Ambar listesi 6<span class="en">Warehouse list 6</span> |
| 34 | `WHLIST7`<span class="ty">varchar(251)?</span> | Ambar listesi 7<span class="en">Warehouse list 7</span> |
| 35 | `WHLIST8`<span class="ty">varchar(251)?</span> | Ambar listesi 8<span class="en">Warehouse list 8</span> |
| 36 | `WHLIST9`<span class="ty">varchar(251)?</span> | Ambar listesi 9<span class="en">Warehouse list 9</span> |
| 37 | `WHLIST10`<span class="ty">varchar(251)?</span> | Ambar listesi 10<span class="en">Warehouse list 10</span> |
| 38 | `WHLIST11`<span class="ty">varchar(251)?</span> | Ambar listesi 11<span class="en">Warehouse list 11</span> |
| 39 | `WHLIST12`<span class="ty">varchar(251)?</span> | Ambar listesi 12<span class="en">Warehouse list 12</span> |
| 40 | `WHLIST13`<span class="ty">varchar(251)?</span> | Ambar listesi 13<span class="en">Warehouse list 13</span> |
| 41 | `WHLIST14`<span class="ty">varchar(251)?</span> | Ambar listesi 14<span class="en">Warehouse list 14</span> |
| 42 | `WHLIST15`<span class="ty">varchar(251)?</span> | Ambar listesi 15<span class="en">Warehouse list 15</span> |
| 43 | `WHLIST16`<span class="ty">varchar(251)?</span> | Ambar listesi 16<span class="en">Warehouse list 16</span> |
| 44 | `WHLIST17`<span class="ty">varchar(251)?</span> | Ambar listesi 17<span class="en">Warehouse list 17</span> |
| 45 | `WHLIST18`<span class="ty">varchar(251)?</span> | Ambar listesi 18<span class="en">Warehouse list 18</span> |
| 46 | `WHLIST19`<span class="ty">varchar(251)?</span> | Ambar listesi 19<span class="en">Warehouse list 19</span> |
| 47 | `WHLIST20`<span class="ty">varchar(251)?</span> | Ambar listesi 20<span class="en">Warehouse list 20</span> |
| 48 | `WHLIST21`<span class="ty">varchar(251)?</span> | Ambar listesi 21<span class="en">Warehouse list 21</span> |
| 49 | `WHLIST22`<span class="ty">varchar(251)?</span> | Ambar listesi 22<span class="en">Warehouse list 22</span> |
| 50 | `WHLIST23`<span class="ty">varchar(251)?</span> | Ambar listesi 23<span class="en">Warehouse list 23</span> |
| 51 | `WHLIST24`<span class="ty">varchar(251)?</span> | Ambar listesi 24<span class="en">Warehouse list 24</span> |
| 52 | `WHLIST25`<span class="ty">varchar(251)?</span> | Ambar listesi 25<span class="en">Warehouse list 25</span> |
| 53 | `WHLIST26`<span class="ty">varchar(251)?</span> | Ambar listesi 26<span class="en">Warehouse list 26</span> |
| 54 | `WHLIST27`<span class="ty">varchar(251)?</span> | Ambar listesi 27<span class="en">Warehouse list 27</span> |
| 55 | `WHLIST28`<span class="ty">varchar(251)?</span> | Ambar listesi 28<span class="en">Warehouse list 28</span> |
| 56 | `WHLIST29`<span class="ty">varchar(251)?</span> | Ambar listesi 29<span class="en">Warehouse list 29</span> |
| 57 | `WHLIST30`<span class="ty">varchar(251)?</span> | Ambar listesi 30<span class="en">Warehouse list 30</span> |
| 58 | `WHLIST31`<span class="ty">varchar(251)?</span> | Ambar listesi 31<span class="en">Warehouse list 31</span> |
| 59 | `WHLIST32`<span class="ty">varchar(251)?</span> | Ambar listesi 32<span class="en">Warehouse list 32</span> |
| 60 | `WHLIST33`<span class="ty">varchar(251)?</span> | Ambar listesi 33<span class="en">Warehouse list 33</span> |
| 61 | `WHLIST34`<span class="ty">varchar(251)?</span> | Ambar listesi 34<span class="en">Warehouse list 34</span> |
| 62 | `WHLIST35`<span class="ty">varchar(251)?</span> | Ambar listesi 35<span class="en">Warehouse list 35</span> |
| 63 | `WHLIST36`<span class="ty">varchar(251)?</span> | Ambar listesi 36<span class="en">Warehouse list 36</span> |
| 64 | `WHLIST37`<span class="ty">varchar(251)?</span> | Ambar listesi 37<span class="en">Warehouse list 37</span> |
| 65 | `WHLIST38`<span class="ty">varchar(251)?</span> | Ambar listesi 38<span class="en">Warehouse list 38</span> |
| 66 | `WHLIST39`<span class="ty">varchar(251)?</span> | Ambar listesi 39<span class="en">Warehouse list 39</span> |
| 67 | `WHLIST40`<span class="ty">varchar(251)?</span> | Ambar listesi 40<span class="en">Warehouse list 40</span> |
| 68 | `MEETPLNINPAR`<span class="ty">smallint?</span> |  |
| 69 | `BEGTIME`<span class="ty">int?</span> | Başlangıç saati<span class="en">Start time</span> |
| 70 | `MPSFORDEM`<span class="ty">smallint?</span> | Talepler için MPS<span class="en">MPS for demands</span> |
| 71 | `SAFETYSTOCKLEVEL`<span class="ty">smallint?</span> |  |
| 72 | `FORECASTFORDEM`<span class="ty">smallint?</span> |  |
| 73 | `PURORDPROPOSPAR`<span class="ty">smallint?</span> |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_MRPHEAD_I1 | evet | `LOGICALREF` |
| I021_MRPHEAD_I2 | evet | `RUNTYPE`, `CODE` |
| I021_MRPHEAD_I3 |  | `RUNTYPE`, `DEFINITION_` |
| I021_MRPHEAD_I4 |  | `RUNTYPE`, `FACTNO`, `RUNDATE` |
