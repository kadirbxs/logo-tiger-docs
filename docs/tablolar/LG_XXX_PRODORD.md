---
hide:
  - navigation
---

# PRODORD

<p class="lede">Üretim emirleri<span class="en">Production orders</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_PRODORD</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>226</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `FICHETYPE`<span class="ty">smallint?</span> | Fiş türü<span class="en">Voucher type</span> |
| 3 | `FICHENO`<span class="ty">varchar(17)?</span> | Fiş numarası<span class="en">Voucher number</span> |
| 4 | `DATE_`<span class="ty">datetime?</span> | Tarih<span class="en">Date</span> |
| 5 | `GENEXP1`<span class="ty">varchar(51)?</span> | Genel açıklama 1<span class="en">General explanation 1</span> |
| 6 | `GENEXP2`<span class="ty">varchar(51)?</span> | Genel açıklama 2<span class="en">General explanation 2</span> |
| 7 | `GENEXP3`<span class="ty">varchar(51)?</span> | Genel açıklama 3<span class="en">General explanation 3</span> |
| 8 | `GENEXP4`<span class="ty">varchar(51)?</span> | Genel açıklama 4<span class="en">General explanation 4</span> |
| 9 | `GENEXP5`<span class="ty">varchar(51)?</span> | Genel açıklama 5<span class="en">General explanation 5</span> |
| 10 | `GENEXP6`<span class="ty">varchar(51)?</span> | Genel açıklama 6<span class="en">General explanation 6</span> |
| 11 | `RELEASED`<span class="ty">smallint?</span> | Serbest bırakılmış<span class="en">Released</span> |
| 12 | `CANCELLED`<span class="ty">smallint?</span> | İptal edildi<span class="en">Cancelled</span> |
| 13 | `PRIORITY`<span class="ty">smallint?</span> | Öncelik<span class="en">Priority</span> |
| 14 | `METHOD`<span class="ty">smallint?</span> | Metod<span class="en">Method</span> |
| 15 | `SCHEDULED`<span class="ty">smallint?</span> | Çizelgelenen<span class="en">Scheduled</span> |
| 16 | `PARTIALDEL`<span class="ty">smallint?</span> | Ambardan parçalı malzeme çekişi<span class="en">Partial material withdrawal from warehouse</span> |
| 17 | `DIFFWHOUSEUSE`<span class="ty">smallint?</span> |  |
| 18 | `AUTOMTRISSUE`<span class="ty">smallint?</span> | Otomatik malzeme çekişi<span class="en">Automatic material withdrawal</span> |
| 19 | `REWORK`<span class="ty">smallint?</span> | Yeniden çalışılabilir<span class="en">Reworkable</span> |
| 20 | `ROUTINGREF`<span class="ty">int?</span> | Üretim rotası referansı<span class="en">Production route reference</span> |
| 21 | `MASTERREF`<span class="ty">int?</span> | Ürün reçetesi referansı<span class="en">Bill of material reference</span> |
| 22 | `REVREF`<span class="ty">int?</span> | Ürün reçetesi revizyonu referansı<span class="en">Bill of material revision reference</span> |
| 23 | `FACTORYNR`<span class="ty">smallint?</span> | Fabrika numarası<span class="en">Factory number</span> |
| 24 | `SPECODE`<span class="ty">varchar(11)?</span> | Özel kod<span class="en">Special code</span> |
| 25 | `CYPHCODE`<span class="ty">varchar(11)?</span> | Yetki kodu<span class="en">Authorization code</span> |
| 26 | `CLIENTREF`<span class="ty">int?</span> | Cari hesap referansı<span class="en">Account receivable / payable reference</span> |
| 27 | `ACCOUNTREF`<span class="ty">int?</span> | Muhasebe hesabı referansı<span class="en">GL account reference</span> |
| 28 | `CENTERREF`<span class="ty">int?</span> | Masraf merkezi referansı<span class="en">Cost center reference</span> |
| 29 | `ITEMREF`<span class="ty">int?</span> | Malzeme kartı referansı<span class="en">Item card reference</span> |
| 30 | `UOMREF`<span class="ty">int?</span> | Birim referansı<span class="en">Unit reference</span> |
| 31 | `USETREF`<span class="ty">int?</span> | Birim seti referansı<span class="en">Unit set reference</span> |
| 32 | `UINFO1`<span class="ty">float?</span> | Çevrim katsayısı<span class="en">Conversion factor</span> |
| 33 | `UINFO2`<span class="ty">float?</span> | Çevrim katsayısı<span class="en">Conversion factor</span> |
| 34 | `UINFO3`<span class="ty">float?</span> | Boyut katsayısı<span class="en">Dimension factor</span> |
| 35 | `UINFO4`<span class="ty">float?</span> | Boyut katsayısı<span class="en">Dimension factor</span> |
| 36 | `UINFO5`<span class="ty">float?</span> | Boyut katsayısı<span class="en">Dimension factor</span> |
| 37 | `UINFO6`<span class="ty">float?</span> | Boyut katsayısı<span class="en">Dimension factor</span> |
| 38 | `UINFO7`<span class="ty">float?</span> | Boyut katsayısı<span class="en">Dimension factor</span> |
| 39 | `UINFO8`<span class="ty">float?</span> | Boyut katsayısı<span class="en">Dimension factor</span> |
| 40 | `PLNAMOUNT`<span class="ty">float?</span> | Planlanan miktar<span class="en">Planned quantity</span> |
| 41 | `ACTAMOUNT`<span class="ty">float?</span> | Gerçekleşen miktar<span class="en">Actual quantity</span> |
| 42 | `BEGDATE`<span class="ty">datetime?</span> | Başlangıç tarihi<span class="en">Start date</span> |
| 43 | `ENDDATE`<span class="ty">datetime?</span> | Bitiş tarihi<span class="en">End date</span> |
| 44 | `DUEDATE`<span class="ty">datetime?</span> | Vade<span class="en">Due date</span> |
| 45 | `STOPDATE`<span class="ty">datetime?</span> | Durma tarihi<span class="en">Stop date</span> |
| 46 | `STARTDATE`<span class="ty">datetime?</span> | Yeniden başlama tarihi<span class="en">Restart date</span> |
| 47 | `PLNBEGDATE`<span class="ty">datetime?</span> | Planlanan başlangıç tarihi<span class="en">Planned start date</span> |
| 48 | `PLNENDDATE`<span class="ty">datetime?</span> | Planlanan bitiş tarihi<span class="en">Planned end date</span> |
| 49 | `PLNDURATION`<span class="ty">float?</span> | Planlanan süre<span class="en">Planned duration</span> |
| 50 | `ACTBEGDATE`<span class="ty">datetime?</span> | Gerçekleşen başlangıç zamanı<span class="en">Actual start date</span> |
| 51 | `ACTENDDATE`<span class="ty">datetime?</span> | Gerçekleşen bitiş tarihi<span class="en">Actual end date</span> |
| 52 | `ACTDURATION`<span class="ty">float?</span> | Gerçekleşen süre<span class="en">Actual duration</span> |
| 53 | `STATUS`<span class="ty">smallint?</span> | Durumu<span class="en">Status</span> |
| 54 | `STDMATERIALCOST`<span class="ty">float?</span> | Standart malzeme maliyeti<span class="en">Standard material cost</span> |
| 55 | `STDEQUIPTCOST`<span class="ty">float?</span> | Standart araç maliyeti<span class="en">Standard tool cost</span> |
| 56 | `STDWSCOST`<span class="ty">float?</span> | Standart iş istasyonu maliyeti<span class="en">Standard workstation cost</span> |
| 57 | `STDLABORCOST`<span class="ty">float?</span> | Standart işgücü maliyeti<span class="en">Standard labor cost</span> |
| 58 | `STDOVERHCOST`<span class="ty">float?</span> | Standart genel gider payı<span class="en">Standard overhead share</span> |
| 59 | `STDTOTALCOST`<span class="ty">float?</span> | Standart toplam maliyet<span class="en">Standard total cost</span> |
| 60 | `STDMATERIALRPCOST`<span class="ty">float?</span> | RD standart malzeme maliyeti<span class="en">Reporting currency standard material cost</span> |
| 61 | `STDEQUIPTRPCOST`<span class="ty">float?</span> | RD standart araç maliyeti<span class="en">Reporting currency standard tool cost</span> |
| 62 | `STDWSRPCOST`<span class="ty">float?</span> | RD standart iş istasyonu maliyeti<span class="en">Reporting currency standard workstation cost</span> |
| 63 | `STDLABORRPCOST`<span class="ty">float?</span> | RD standart işgücü maliyeti<span class="en">Reporting currency standard labor cost</span> |
| 64 | `STDOVERHRPCOST`<span class="ty">float?</span> | RD standart genel gider payı<span class="en">Reporting currency standard overhead share</span> |
| 65 | `STDTOTALRPCOST`<span class="ty">float?</span> | RD standart toplam maliyet<span class="en">Reporting currency standard total cost</span> |
| 66 | `ACTMATERIALCOST`<span class="ty">float?</span> | Gerçekleşen malzeme maliyeti<span class="en">Actual material cost</span> |
| 67 | `ACTEQUIPTCOST`<span class="ty">float?</span> | Gerçekleşen araç maliyeti<span class="en">Actual tool cost</span> |
| 68 | `ACTWSCOST`<span class="ty">float?</span> | Gerçekleşen iş istasyonu maliyeti<span class="en">Actual workstation cost</span> |
| 69 | `ACTLABORCOST`<span class="ty">float?</span> | Gerçekleşen çalışan maliyeti<span class="en">Actual labor cost</span> |
| 70 | `ACTOVERHCOST`<span class="ty">float?</span> | Gerçekleşen genel gider payı<span class="en">Actual overhead share</span> |
| 71 | `ACTTOTALCOST`<span class="ty">float?</span> | Gerçekleşen toplam maliyet<span class="en">Actual total cost</span> |
| 72 | `ACTMATERIALRPCOST`<span class="ty">float?</span> | Raporlama dövizi gerçekleşen malzeme maliyeti<span class="en">Reporting currency actual material cost</span> |
| 73 | `ACTEQUIPTRPCOST`<span class="ty">float?</span> | Raporlama dövizi gerçekleşen araç maliyeti<span class="en">Reporting currency actual tool cost</span> |
| 74 | `ACTWSRPCOST`<span class="ty">float?</span> | Gerçekleşen iş istasyonu maliyeti (raporlama dövizi)<span class="en">Actual workstation cost (reporting currency)</span> |
| 75 | `ACTLABORRPCOST`<span class="ty">float?</span> | Raporlama dövizi gerçekleşen işgücü maliyeti<span class="en">Reporting currency actual labor cost</span> |
| 76 | `ACTOVERHRPCOST`<span class="ty">float?</span> | Raporlama dövizi gerçekleşen genel gider payı<span class="en">Reporting currency actual overhead share</span> |
| 77 | `ACTTOTALRPCOST`<span class="ty">float?</span> | Raporlama dövizi gerçekleşen toplam maliyet<span class="en">Reporting currency actual total cost</span> |
| 78 | `APPROVED`<span class="ty">smallint?</span> | Onay bilgisi<span class="en">Approval info</span> |
| 79 | `ACTIVE`<span class="ty">smallint?</span> | Kullanım durumu<span class="en">Usage status</span> |
| 80 | `CAPIBLOCK_CREATEDBY`<span class="ty">smallint?</span> | Kaydı oluşturan kullanıcı<span class="en">User who created the record</span> |
| 81 | `CAPIBLOCK_CREADEDDATE`<span class="ty">datetime?</span> | Oluşturma tarihi<span class="en">Creation date</span> |
| 82 | `CAPIBLOCK_CREATEDHOUR`<span class="ty">smallint?</span> | Oluşturma saati<span class="en">Creation hour</span> |
| 83 | `CAPIBLOCK_CREATEDMIN`<span class="ty">smallint?</span> | Oluşturma dakikası<span class="en">Creation minute</span> |
| 84 | `CAPIBLOCK_CREATEDSEC`<span class="ty">smallint?</span> | Oluşturma saniyesi<span class="en">Creation second</span> |
| 85 | `CAPIBLOCK_MODIFIEDBY`<span class="ty">smallint?</span> | Kaydı son değiştiren kullanıcı<span class="en">User who last modified the record</span> |
| 86 | `CAPIBLOCK_MODIFIEDDATE`<span class="ty">datetime?</span> | Son değişiklik tarihi<span class="en">Last modification date</span> |
| 87 | `CAPIBLOCK_MODIFIEDHOUR`<span class="ty">smallint?</span> | Son değişiklik saati<span class="en">Last modification hour</span> |
| 88 | `CAPIBLOCK_MODIFIEDMIN`<span class="ty">smallint?</span> | Son değişiklik dakikası<span class="en">Last modification minute</span> |
| 89 | `CAPIBLOCK_MODIFIEDSEC`<span class="ty">smallint?</span> | Son değişiklik saniyesi<span class="en">Last modification second</span> |
| 90 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 91 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 92 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 93 | `WFSTATUS`<span class="ty">int?</span> | İş akışı durumu<span class="en">Workflow status</span> |
| 94 | `NEEDRELEASE`<span class="ty">smallint?</span> | Serbest bırakma durumu gerekli<span class="en">Need release status</span> |
| 95 | `NEEDPROCURE`<span class="ty">smallint?</span> | Tedarik durumu gerekli<span class="en">Need procure status</span> |
| 96 | `PROCURED`<span class="ty">smallint?</span> | Temin edilen<span class="en">Procured</span> |
| 97 | `BEGTIME`<span class="ty">int?</span> | Başlangıç zamanı<span class="en">Beginning time</span> |
| 98 | `ENDTIME`<span class="ty">int?</span> | Bitiş saati<span class="en">End time</span> |
| 99 | `PLNBEGTIME`<span class="ty">int?</span> | Planlanan başlangıç zamanı<span class="en">Planned beginning time</span> |
| 100 | `PLNENDTIME`<span class="ty">int?</span> | Planlanan bitiş zamanı<span class="en">Planned end time</span> |
| 101 | `ACTBEGTIME`<span class="ty">int?</span> | Gerçekleşen başlama zamanı<span class="en">Actual beginning time</span> |
| 102 | `ACTENDTIME`<span class="ty">int?</span> | Gerçekleşen bitiş zamanı<span class="en">Actual end time</span> |
| 103 | `PRINTCNT`<span class="ty">smallint?</span> | Yazdırılma sayısı<span class="en">Print count</span> |
| 104 | `STDACCOUNTED`<span class="ty">smallint?</span> | Planlanan fişler (muhasebeleşen)<span class="en">Planned vouchers are accounted</span> |
| 105 | `ACTACCOUNTED`<span class="ty">smallint?</span> |  |
| 106 | `GROSSUINFO1`<span class="ty">float?</span> | Bürüt çevrim katsayısı 1<span class="en">Gross conversion factor 1</span> |
| 107 | `GROSSUINFO2`<span class="ty">float?</span> | Bürüt çevrim katsayısı 2<span class="en">Gross conversion factor 2</span> |
| 108 | `TEXTINC`<span class="ty">smallint?</span> | Ek açıklama (metin) var<span class="en">Has attached text</span> |
| 109 | `CHKRESCAP`<span class="ty">smallint?</span> | Kaynak kullanımı dikkate alınsın<span class="en">Consider resource usage</span> |
| 110 | `PROJECTREF`<span class="ty">int?</span> | Proje referansı<span class="en">Project reference</span> |
| 111 | `ADVICEWS`<span class="ty">smallint?</span> |  |
| 112 | `DUETIME`<span class="ty">int?</span> | Vade saati<span class="en">Due time</span> |
| 113 | `APPROVE`<span class="ty">smallint?</span> | Onay durumu<span class="en">Approval status</span> |
| 114 | `APPROVEDATE`<span class="ty">datetime?</span> | Onay tarihi<span class="en">Approval date</span> |
| 115 | `UFRSMATERIALCOST`<span class="ty">float?</span> | UFRS malzeme maliyeti<span class="en">IFRS material cost</span> |
| 116 | `UFRSEQUIPTCOST`<span class="ty">float?</span> | UFRS araç maliyeti<span class="en">IFRS tool cost</span> |
| 117 | `UFRSWSCOST`<span class="ty">float?</span> | UFRS iş istasyonu maliyeti<span class="en">IFRS workstation cost</span> |
| 118 | `UFRSLABORCOST`<span class="ty">float?</span> | UFRS işgücü maliyeti<span class="en">IFRS labor cost</span> |
| 119 | `UFRSOVERHCOST`<span class="ty">float?</span> | UFRS genel gider payı<span class="en">IFRS overhead share</span> |
| 120 | `UFRSTOTALCOST`<span class="ty">float?</span> | UFRS toplam maliyet<span class="en">IFRS total cost</span> |
| 121 | `UFRSMATERIALRPCOST`<span class="ty">float?</span> | Raporlama dövizi cinsinden UFRS malzeme maliyeti<span class="en">IFRS material cost in reporting currency</span> |
| 122 | `UFRSEQUIPTRPCOST`<span class="ty">float?</span> | Raporlama dövizi cinsinden UFRS araç maliyeti<span class="en">IFRS tool cost in reporting currency</span> |
| 123 | `UFRSWSRPCOST`<span class="ty">float?</span> | Raporlama dövizi cinsinden UFRS iş istasyonu maliyeti<span class="en">IFRS workstation cost in reporting currency</span> |
| 124 | `UFRSLABORRPCOST`<span class="ty">float?</span> | Raporlama dövizi cinsinden UFRS işgücü maliyeti<span class="en">IFRS labor cost in reporting currency</span> |
| 125 | `UFRSOVERHRPCOST`<span class="ty">float?</span> | Raporlama dövizi cinsinden UFRS genel gider payı<span class="en">IFRS overhead share in reporting currency</span> |
| 126 | `UFRSTOTALRPCOST`<span class="ty">float?</span> | Raporlama dövizi cinsinden UFRS toplam maliyet<span class="en">IFRS total cost in reporting currency</span> |
| 127 | `UFRSACCOUNTED`<span class="ty">smallint?</span> | UFRS muhasebeleştirildi<span class="en">Posted to accounting (IFRS)</span> |
| 128 | `STDOVERHCOSTG1`<span class="ty">float?</span> | Standart genel gider payı 1<span class="en">Standard overhead share 1</span> |
| 129 | `STDOVERHCOSTG2`<span class="ty">float?</span> | Standart genel gider payı 2<span class="en">Standard overhead share 2</span> |
| 130 | `STDOVERHCOSTG3`<span class="ty">float?</span> | Standart genel gider payı 3<span class="en">Standard overhead share 3</span> |
| 131 | `STDOVERHCOSTG4`<span class="ty">float?</span> | Standart genel gider payı 4<span class="en">Standard overhead share 4</span> |
| 132 | `STDOVERHCOSTG5`<span class="ty">float?</span> | Standart genel gider payı 5<span class="en">Standard overhead share 5</span> |
| 133 | `STDOVERHCOSTG6`<span class="ty">float?</span> | Standart genel gider payı 6<span class="en">Standard overhead share 6</span> |
| 134 | `STDOVERHCOSTG7`<span class="ty">float?</span> | Standart genel gider payı 7<span class="en">Standard overhead share 7</span> |
| 135 | `STDOVERHCOSTG8`<span class="ty">float?</span> | Standart genel gider payı 8<span class="en">Standard overhead share 8</span> |
| 136 | `STDOVERHCOSTG9`<span class="ty">float?</span> | Standart genel gider payı 9<span class="en">Standard overhead share 9</span> |
| 137 | `STDOVERHCOSTG10`<span class="ty">float?</span> | Standart genel gider payı 10<span class="en">Standard overhead share 10</span> |
| 138 | `STDOVERHRPCOSTG1`<span class="ty">float?</span> | Standart genel gider payı 1 (raporlama dövizi)<span class="en">Standard overhead share 1 (reporting currency)</span> |
| 139 | `STDOVERHRPCOSTG2`<span class="ty">float?</span> | Standart genel gider payı 2 (raporlama dövizi)<span class="en">Standard overhead share 2 (reporting currency)</span> |
| 140 | `STDOVERHRPCOSTG3`<span class="ty">float?</span> | Standart genel gider payı 3 (raporlama dövizi)<span class="en">Standard overhead share 3 (reporting currency)</span> |
| 141 | `STDOVERHRPCOSTG4`<span class="ty">float?</span> | Standart genel gider payı 4 (raporlama dövizi)<span class="en">Standard overhead share 4 (reporting currency)</span> |
| 142 | `STDOVERHRPCOSTG5`<span class="ty">float?</span> | Standart genel gider payı 5 (raporlama dövizi)<span class="en">Standard overhead share 5 (reporting currency)</span> |
| 143 | `STDOVERHRPCOSTG6`<span class="ty">float?</span> | Standart genel gider payı 6 (raporlama dövizi)<span class="en">Standard overhead share 6 (reporting currency)</span> |
| 144 | `STDOVERHRPCOSTG7`<span class="ty">float?</span> | Standart genel gider payı 7 (raporlama dövizi)<span class="en">Standard overhead share 7 (reporting currency)</span> |
| 145 | `STDOVERHRPCOSTG8`<span class="ty">float?</span> | Standart genel gider payı 8 (raporlama dövizi)<span class="en">Standard overhead share 8 (reporting currency)</span> |
| 146 | `STDOVERHRPCOSTG9`<span class="ty">float?</span> | Standart genel gider payı 9 (raporlama dövizi)<span class="en">Standard overhead share 9 (reporting currency)</span> |
| 147 | `STDOVERHRPCOSTG10`<span class="ty">float?</span> | Standart genel gider payı 10 (raporlama dövizi)<span class="en">Standard overhead share 10 (reporting currency)</span> |
| 148 | `ACTOVERHCOSTG1`<span class="ty">float?</span> |  |
| 149 | `ACTOVERHCOSTG2`<span class="ty">float?</span> |  |
| 150 | `ACTOVERHCOSTG3`<span class="ty">float?</span> |  |
| 151 | `ACTOVERHCOSTG4`<span class="ty">float?</span> |  |
| 152 | `ACTOVERHCOSTG5`<span class="ty">float?</span> |  |
| 153 | `ACTOVERHCOSTG6`<span class="ty">float?</span> |  |
| 154 | `ACTOVERHCOSTG7`<span class="ty">float?</span> |  |
| 155 | `ACTOVERHCOSTG8`<span class="ty">float?</span> |  |
| 156 | `ACTOVERHCOSTG9`<span class="ty">float?</span> |  |
| 157 | `ACTOVERHCOSTG10`<span class="ty">float?</span> |  |
| 158 | `ACTOVERHRPCOSTG1`<span class="ty">float?</span> |  |
| 159 | `ACTOVERHRPCOSTG2`<span class="ty">float?</span> |  |
| 160 | `ACTOVERHRPCOSTG3`<span class="ty">float?</span> |  |
| 161 | `ACTOVERHRPCOSTG4`<span class="ty">float?</span> |  |
| 162 | `ACTOVERHRPCOSTG5`<span class="ty">float?</span> |  |
| 163 | `ACTOVERHRPCOSTG6`<span class="ty">float?</span> |  |
| 164 | `ACTOVERHRPCOSTG7`<span class="ty">float?</span> |  |
| 165 | `ACTOVERHRPCOSTG8`<span class="ty">float?</span> |  |
| 166 | `ACTOVERHRPCOSTG9`<span class="ty">float?</span> |  |
| 167 | `ACTOVERHRPCOSTG10`<span class="ty">float?</span> |  |
| 168 | `UFRSOVERHCOSTG1`<span class="ty">float?</span> |  |
| 169 | `UFRSOVERHCOSTG2`<span class="ty">float?</span> |  |
| 170 | `UFRSOVERHCOSTG3`<span class="ty">float?</span> |  |
| 171 | `UFRSOVERHCOSTG4`<span class="ty">float?</span> |  |
| 172 | `UFRSOVERHCOSTG5`<span class="ty">float?</span> |  |
| 173 | `UFRSOVERHCOSTG6`<span class="ty">float?</span> |  |
| 174 | `UFRSOVERHCOSTG7`<span class="ty">float?</span> |  |
| 175 | `UFRSOVERHCOSTG8`<span class="ty">float?</span> |  |
| 176 | `UFRSOVERHCOSTG9`<span class="ty">float?</span> |  |
| 177 | `UFRSOVERHCOSTG10`<span class="ty">float?</span> |  |
| 178 | `UFRSOVERHRPCOSTG1`<span class="ty">float?</span> |  |
| 179 | `UFRSOVERHRPCOSTG2`<span class="ty">float?</span> |  |
| 180 | `UFRSOVERHRPCOSTG3`<span class="ty">float?</span> |  |
| 181 | `UFRSOVERHRPCOSTG4`<span class="ty">float?</span> |  |
| 182 | `UFRSOVERHRPCOSTG5`<span class="ty">float?</span> |  |
| 183 | `UFRSOVERHRPCOSTG6`<span class="ty">float?</span> |  |
| 184 | `UFRSOVERHRPCOSTG7`<span class="ty">float?</span> |  |
| 185 | `UFRSOVERHRPCOSTG8`<span class="ty">float?</span> |  |
| 186 | `UFRSOVERHRPCOSTG9`<span class="ty">float?</span> |  |
| 187 | `UFRSOVERHRPCOSTG10`<span class="ty">float?</span> |  |
| 188 | `ROLLUPMATERIALCOST`<span class="ty">float?</span> |  |
| 189 | `ROLLUPEQUIPTCOST`<span class="ty">float?</span> |  |
| 190 | `ROLLUPWSCOST`<span class="ty">float?</span> |  |
| 191 | `ROLLUPLABORCOST`<span class="ty">float?</span> |  |
| 192 | `ROLLUPOVERHCOST`<span class="ty">float?</span> |  |
| 193 | `ROLLUPTOTALCOST`<span class="ty">float?</span> |  |
| 194 | `ROLLUPMATERIALRPCOST`<span class="ty">float?</span> |  |
| 195 | `ROLLUPEQUIPTRPCOST`<span class="ty">float?</span> |  |
| 196 | `ROLLUPWSRPCOST`<span class="ty">float?</span> |  |
| 197 | `ROLLUPLABORRPCOST`<span class="ty">float?</span> |  |
| 198 | `ROLLUPOVERHRPCOST`<span class="ty">float?</span> |  |
| 199 | `ROLLUPTOTALRPCOST`<span class="ty">float?</span> |  |
| 200 | `ROLLUPOVERHCOSTG1`<span class="ty">float?</span> |  |
| 201 | `ROLLUPOVERHCOSTG2`<span class="ty">float?</span> |  |
| 202 | `ROLLUPOVERHCOSTG3`<span class="ty">float?</span> |  |
| 203 | `ROLLUPOVERHCOSTG4`<span class="ty">float?</span> |  |
| 204 | `ROLLUPOVERHCOSTG5`<span class="ty">float?</span> |  |
| 205 | `ROLLUPOVERHCOSTG6`<span class="ty">float?</span> |  |
| 206 | `ROLLUPOVERHCOSTG7`<span class="ty">float?</span> |  |
| 207 | `ROLLUPOVERHCOSTG8`<span class="ty">float?</span> |  |
| 208 | `ROLLUPOVERHCOSTG9`<span class="ty">float?</span> |  |
| 209 | `ROLLUPOVERHCOSTG10`<span class="ty">float?</span> |  |
| 210 | `ROLLUPOVERHRPCOSTG1`<span class="ty">float?</span> |  |
| 211 | `ROLLUPOVERHRPCOSTG2`<span class="ty">float?</span> |  |
| 212 | `ROLLUPOVERHRPCOSTG3`<span class="ty">float?</span> |  |
| 213 | `ROLLUPOVERHRPCOSTG4`<span class="ty">float?</span> |  |
| 214 | `ROLLUPOVERHRPCOSTG5`<span class="ty">float?</span> |  |
| 215 | `ROLLUPOVERHRPCOSTG6`<span class="ty">float?</span> |  |
| 216 | `ROLLUPOVERHRPCOSTG7`<span class="ty">float?</span> |  |
| 217 | `ROLLUPOVERHRPCOSTG8`<span class="ty">float?</span> |  |
| 218 | `ROLLUPOVERHRPCOSTG9`<span class="ty">float?</span> |  |
| 219 | `ROLLUPOVERHRPCOSTG10`<span class="ty">float?</span> |  |
| 220 | `DOPLNRESERVE`<span class="ty">smallint?</span> |  |
| 221 | `ACTCOSTCALCULATED`<span class="ty">smallint?</span> | Gerçekleşen maliyet hesaplandı<span class="en">Actual cost calculated</span> |
| 222 | `HASPARALLELWSLOAD`<span class="ty">smallint?</span> |  |
| 223 | `GUID`<span class="ty">varchar(37)?</span> | Kaydın genel benzersiz kimliği<span class="en">Globally unique record identifier</span> |
| 224 | `CREATEWHFICHE`<span class="ty">smallint?</span> |  |
| 225 | `PRINTDATE`<span class="ty">datetime?</span> | Yazdırılma tarihi<span class="en">Print date</span> |
| 226 | `DOSLPLNRESERVE`<span class="ty">smallint?</span> |  |

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `ROUTINGREF` | [ROUTING](LG_XXX_ROUTING.md) | `LOGICALREF` |  |
| `MASTERREF` | [BOMASTER](LG_XXX_BOMASTER.md) | `LOGICALREF` |  |
| `REVREF` | [BOMREVSN](LG_XXX_BOMREVSN.md) | `LOGICALREF` |  |
| `CLIENTREF` | [CLCARD](LG_XXX_CLCARD.md) | `LOGICALREF` |  |
| `ACCOUNTREF` | [EMUHACC](LG_XXX_EMUHACC.md) | `LOGICALREF` |  |
| `CENTERREF` | [EMCENTER](LG_XXX_EMCENTER.md) | `LOGICALREF` |  |
| `ITEMREF` | [ITEMS](LG_XXX_ITEMS.md) | `LOGICALREF` |  |
| `UOMREF` | [UNITSETL](LG_XXX_UNITSETL.md) | `LOGICALREF` |  |
| `USETREF` | [UNITSETF](LG_XXX_UNITSETF.md) | `LOGICALREF` |  |
| `PROJECTREF` | [PROJECT](LG_XXX_PROJECT.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_PRODORD_I1 | evet | `LOGICALREF` |
| I021_PRODORD_I2 | evet | `FICHENO`, `FICHETYPE` |
| I021_PRODORD_I3 | evet | `DATE_`, `FICHENO`, `FICHETYPE` |
| I021_PRODORD_I4 |  | `RELEASED` |
| I021_PRODORD_I5 |  | `ITEMREF` |
| I021_PRODORD_I6 |  | `REVREF` |
