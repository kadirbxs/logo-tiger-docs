---
hide:
  - navigation
---

# DISPLINE

<p class="lede">İş emirleri<span class="en">Work orders</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_DISPLINE</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>192</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `PRODORDREF`<span class="ty">int?</span> | Üretim emri referansı<span class="en">Production order reference</span> |
| 3 | `BOMLEVEL`<span class="ty">smallint?</span> | Ürün reçetesi seviyesi<span class="en">Bill of material level</span> |
| 4 | `REVREF`<span class="ty">int?</span> | Ürün reçetesi revizyonu referansı<span class="en">Bill of material revision reference</span> |
| 5 | `LINENO_`<span class="ty">varchar(25)?</span> | Satır numarası<span class="en">Line number</span> |
| 6 | `ROUTLINEREF`<span class="ty">int?</span> | Üretim rota satırı referansı<span class="en">Production route line reference</span> |
| 7 | `OPERATIONREF`<span class="ty">int?</span> | İşlem referansı<span class="en">Operation reference</span> |
| 8 | `QCOPOK`<span class="ty">smallint?</span> | Kalite kontrol sonucu uygun<span class="en">Inspection result suitable</span> |
| 9 | `OPREQREF`<span class="ty">int?</span> | Operasyon ihtiyacı referansı<span class="en">Operation requirement reference</span> |
| 10 | `WSREF`<span class="ty">int?</span> | İş istasyonu referansı<span class="en">Workstation reference</span> |
| 11 | `WSDAILYOPTIME`<span class="ty">float?</span> | İş istasyonu günlük çalışma saati<span class="en">Workstation daily work hour</span> |
| 12 | `WSWORKINGDAYS`<span class="ty">smallint?</span> | İş istasyonu çalışma günleri<span class="en">Workstation working days</span> |
| 13 | `SCHEDULED`<span class="ty">smallint?</span> | Çizelgelenen<span class="en">Scheduled</span> |
| 14 | `RELEASED`<span class="ty">smallint?</span> | Serbest bırakılmış<span class="en">Released</span> |
| 15 | `SETUPTIME`<span class="ty">int?</span> | Kurulum süresi<span class="en">Setup duration</span> |
| 16 | `QUEUETIME`<span class="ty">int?</span> | Kuyruk süresi<span class="en">Duration in queue</span> |
| 17 | `RUNBATCH`<span class="ty">float?</span> | İşlem partisi<span class="en">Operation batch</span> |
| 18 | `RUNTIME`<span class="ty">int?</span> | İşlem süresi<span class="en">Operation duration</span> |
| 19 | `MOVEBATCH`<span class="ty">float?</span> | Taşıma partisi<span class="en">Transport batch</span> |
| 20 | `MOVETIME`<span class="ty">int?</span> | Taşıma süresi<span class="en">Transport duration</span> |
| 21 | `INSPTIME`<span class="ty">int?</span> | Kontrol zamanı<span class="en">Control time</span> |
| 22 | `HEADTIME`<span class="ty">int?</span> | Operasyon öncesi bekleme süresi<span class="en">Waiting duration before operation</span> |
| 23 | `TAILTIME`<span class="ty">int?</span> | Operasyon sonrası bekleme süresi<span class="en">Waiting duration after operation</span> |
| 24 | `OPBEGDATE`<span class="ty">datetime?</span> | Planlanan işlem başlangıç tarihi<span class="en">Planned operation start date</span> |
| 25 | `OPBEGTIME`<span class="ty">int?</span> | Planlanan işlem başlangıç zamanı<span class="en">Planned operation start time</span> |
| 26 | `OPDUEDATE`<span class="ty">datetime?</span> | Planlanan işlem bitiş tarihi<span class="en">Planned operation end date</span> |
| 27 | `OPDUETIME`<span class="ty">int?</span> | Planlanan işlem bitiş zamanı<span class="en">Planned operation end time</span> |
| 28 | `PLNDURATION`<span class="ty">float?</span> | Planlanan süre<span class="en">Planned duration</span> |
| 29 | `ACTBEGDATE`<span class="ty">datetime?</span> | Gerçekleşen işlem başlangıç tarihi<span class="en">Actual operation start date</span> |
| 30 | `ACTBEGTIME`<span class="ty">int?</span> | Gerçekleşen işlem başlangıç zamanı<span class="en">Actual operation start time</span> |
| 31 | `ACTDUEDATE`<span class="ty">datetime?</span> | Gerçekleşen işlem bitiş tarihi<span class="en">Actual operation end date</span> |
| 32 | `ACTDUETIME`<span class="ty">int?</span> | Gerçekleşen işlem bitiş zamanı<span class="en">Actual operation end time</span> |
| 33 | `ACTDURATION`<span class="ty">float?</span> | Gerçekleşen süre<span class="en">Actual duration</span> |
| 34 | `LINESTATUS`<span class="ty">smallint?</span> | Satır durumu<span class="en">Line status</span> |
| 35 | `STDMATERIALCOST`<span class="ty">float?</span> | Standart malzeme maliyeti<span class="en">Standard material cost</span> |
| 36 | `STDEQUIPTCOST`<span class="ty">float?</span> | Standart araç maliyeti<span class="en">Standard tool cost</span> |
| 37 | `STDWSCOST`<span class="ty">float?</span> | Standart iş istasyonu maliyeti<span class="en">Standard workstation cost</span> |
| 38 | `STDLABORCOST`<span class="ty">float?</span> | Standart işgücü maliyeti<span class="en">Standard labor cost</span> |
| 39 | `STDOVERHCOST`<span class="ty">float?</span> | Standart genel gider payı<span class="en">Standard overhead share</span> |
| 40 | `STDTOTALCOST`<span class="ty">float?</span> | Standart toplam maliyet<span class="en">Standard total cost</span> |
| 41 | `STDMATERIALRPCOST`<span class="ty">float?</span> | RD standart malzeme maliyeti<span class="en">Reporting currency standard material cost</span> |
| 42 | `STDEQUIPTRPCOST`<span class="ty">float?</span> | RD standart araç maliyeti<span class="en">Reporting currency standard tool cost</span> |
| 43 | `STDWSRPCOST`<span class="ty">float?</span> | RD standart iş istasyonu maliyeti<span class="en">Reporting currency standard workstation cost</span> |
| 44 | `STDLABORRPCOST`<span class="ty">float?</span> | RD standart işgücü maliyeti<span class="en">Reporting currency standard labor cost</span> |
| 45 | `STDOVERHRPCOST`<span class="ty">float?</span> | RD standart genel gider payı<span class="en">Reporting currency standard overhead share</span> |
| 46 | `STDTOTALRPCOST`<span class="ty">float?</span> | RD standart toplam maliyet<span class="en">Reporting currency standard total cost</span> |
| 47 | `ACTMATERIALCOST`<span class="ty">float?</span> | Gerçekleşen malzeme maliyeti<span class="en">Actual material cost</span> |
| 48 | `ACTEQUIPTCOST`<span class="ty">float?</span> | Gerçekleşen araç maliyeti<span class="en">Actual tool cost</span> |
| 49 | `ACTWSCOST`<span class="ty">float?</span> | Gerçekleşen iş istasyonu maliyeti<span class="en">Actual workstation cost</span> |
| 50 | `ACTLABORCOST`<span class="ty">float?</span> | Gerçekleşen çalışan maliyeti<span class="en">Actual labor cost</span> |
| 51 | `ACTOVERHCOST`<span class="ty">float?</span> | Gerçekleşen genel gider payı<span class="en">Actual overhead share</span> |
| 52 | `ACTTOTALCOST`<span class="ty">float?</span> | Gerçekleşen toplam maliyet<span class="en">Actual total cost</span> |
| 53 | `ACTMATERIALRPCOST`<span class="ty">float?</span> | Raporlama dövizi gerçekleşen malzeme maliyeti<span class="en">Reporting currency actual material cost</span> |
| 54 | `ACTEQUIPTRPCOST`<span class="ty">float?</span> | Raporlama dövizi gerçekleşen araç maliyeti<span class="en">Reporting currency actual tool cost</span> |
| 55 | `ACTWSRPCOST`<span class="ty">float?</span> | Gerçekleşen iş istasyonu maliyeti (raporlama dövizi)<span class="en">Actual workstation cost (reporting currency)</span> |
| 56 | `ACTLABORRPCOST`<span class="ty">float?</span> | Raporlama dövizi gerçekleşen işgücü maliyeti<span class="en">Reporting currency actual labor cost</span> |
| 57 | `ACTOVERHRPCOST`<span class="ty">float?</span> | Raporlama dövizi gerçekleşen genel gider payı<span class="en">Reporting currency actual overhead share</span> |
| 58 | `ACTTOTALRPCOST`<span class="ty">float?</span> | Raporlama dövizi gerçekleşen toplam maliyet<span class="en">Reporting currency actual total cost</span> |
| 59 | `STDOVHDFORMULA`<span class="ty">varchar(121)?</span> | Standart genel gider formülü<span class="en">Standard overhead formula</span> |
| 60 | `STDOVHDRPFORMULA`<span class="ty">varchar(121)?</span> | RD standart genel gider formülü<span class="en">Reporting currency standard overhead formula</span> |
| 61 | `ACTOVHDFORMULA`<span class="ty">varchar(121)?</span> | Gerçekleşen genel gider formülü<span class="en">Actual overhead formula</span> |
| 62 | `ACTOVHDRPFORMULA`<span class="ty">varchar(121)?</span> | Raporlama dövizi gerçekleşen genel gider formülü<span class="en">Reporting currency actual overhead formula</span> |
| 63 | `ITEMREF`<span class="ty">int?</span> | Malzeme kartı referansı<span class="en">Item card reference</span> |
| 64 | `OPWSBEGDATE`<span class="ty">datetime?</span> | İş istasyonu başlangıç tarihi<span class="en">Workstation start date</span> |
| 65 | `BOMMASTERREF`<span class="ty">int?</span> | Ürün reçetesi referansı<span class="en">Bill of material reference</span> |
| 66 | `STPDURATION`<span class="ty">float?</span> | Durma süresi<span class="en">Stop duration</span> |
| 67 | `STPCOSTDURATION`<span class="ty">float?</span> | Maliyeti etkileyen durma süresi<span class="en">Cost-affecting stop duration</span> |
| 68 | `DOCODE`<span class="ty">varchar(33)?</span> | Belge numarası<span class="en">Document number</span> |
| 69 | `SPECODE`<span class="ty">varchar(11)?</span> | Özel kod<span class="en">Special code</span> |
| 70 | `CYPHCODE`<span class="ty">varchar(11)?</span> | Yetki kodu<span class="en">Authorization code</span> |
| 71 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 72 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 73 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 74 | `WFSTATUS`<span class="ty">int?</span> | İş akışı durumu<span class="en">Workflow status</span> |
| 75 | `PRINTCNT`<span class="ty">smallint?</span> | Yazdırılma sayısı<span class="en">Print count</span> |
| 76 | `PROJECTREF`<span class="ty">int?</span> | Proje referansı<span class="en">Project reference</span> |
| 77 | `DOCOUNTING`<span class="ty">smallint?</span> |  |
| 78 | `VARIANTREF`<span class="ty">int?</span> | Varyant referansı<span class="en">Variant reference</span> |
| 79 | `UFRSMATERIALCOST`<span class="ty">float?</span> | UFRS malzeme maliyeti<span class="en">IFRS material cost</span> |
| 80 | `UFRSEQUIPTCOST`<span class="ty">float?</span> | UFRS araç maliyeti<span class="en">IFRS tool cost</span> |
| 81 | `UFRSWSCOST`<span class="ty">float?</span> | UFRS iş istasyonu maliyeti<span class="en">IFRS workstation cost</span> |
| 82 | `UFRSLABORCOST`<span class="ty">float?</span> | UFRS işgücü maliyeti<span class="en">IFRS labor cost</span> |
| 83 | `UFRSOVERHCOST`<span class="ty">float?</span> | UFRS genel gider payı<span class="en">IFRS overhead share</span> |
| 84 | `UFRSTOTALCOST`<span class="ty">float?</span> | UFRS toplam maliyet<span class="en">IFRS total cost</span> |
| 85 | `UFRSMATERIALRPCOST`<span class="ty">float?</span> | Raporlama dövizi cinsinden UFRS malzeme maliyeti<span class="en">IFRS material cost in reporting currency</span> |
| 86 | `UFRSEQUIPTRPCOST`<span class="ty">float?</span> | Raporlama dövizi cinsinden UFRS araç maliyeti<span class="en">IFRS tool cost in reporting currency</span> |
| 87 | `UFRSWSRPCOST`<span class="ty">float?</span> | Raporlama dövizi cinsinden UFRS iş istasyonu maliyeti<span class="en">IFRS workstation cost in reporting currency</span> |
| 88 | `UFRSLABORRPCOST`<span class="ty">float?</span> | Raporlama dövizi cinsinden UFRS işgücü maliyeti<span class="en">IFRS labor cost in reporting currency</span> |
| 89 | `UFRSOVERHRPCOST`<span class="ty">float?</span> | Raporlama dövizi cinsinden UFRS genel gider payı<span class="en">IFRS overhead share in reporting currency</span> |
| 90 | `UFRSTOTALRPCOST`<span class="ty">float?</span> | Raporlama dövizi cinsinden UFRS toplam maliyet<span class="en">IFRS total cost in reporting currency</span> |
| 91 | `STDOVERHCOSTG1`<span class="ty">float?</span> | Standart genel gider payı 1<span class="en">Standard overhead share 1</span> |
| 92 | `STDOVERHCOSTG2`<span class="ty">float?</span> | Standart genel gider payı 2<span class="en">Standard overhead share 2</span> |
| 93 | `STDOVERHCOSTG3`<span class="ty">float?</span> | Standart genel gider payı 3<span class="en">Standard overhead share 3</span> |
| 94 | `STDOVERHCOSTG4`<span class="ty">float?</span> | Standart genel gider payı 4<span class="en">Standard overhead share 4</span> |
| 95 | `STDOVERHCOSTG5`<span class="ty">float?</span> | Standart genel gider payı 5<span class="en">Standard overhead share 5</span> |
| 96 | `STDOVERHCOSTG6`<span class="ty">float?</span> | Standart genel gider payı 6<span class="en">Standard overhead share 6</span> |
| 97 | `STDOVERHCOSTG7`<span class="ty">float?</span> | Standart genel gider payı 7<span class="en">Standard overhead share 7</span> |
| 98 | `STDOVERHCOSTG8`<span class="ty">float?</span> | Standart genel gider payı 8<span class="en">Standard overhead share 8</span> |
| 99 | `STDOVERHCOSTG9`<span class="ty">float?</span> | Standart genel gider payı 9<span class="en">Standard overhead share 9</span> |
| 100 | `STDOVERHCOSTG10`<span class="ty">float?</span> | Standart genel gider payı 10<span class="en">Standard overhead share 10</span> |
| 101 | `STDOVERHRPCOSTG1`<span class="ty">float?</span> | Standart genel gider payı 1 (raporlama dövizi)<span class="en">Standard overhead share 1 (reporting currency)</span> |
| 102 | `STDOVERHRPCOSTG2`<span class="ty">float?</span> | Standart genel gider payı 2 (raporlama dövizi)<span class="en">Standard overhead share 2 (reporting currency)</span> |
| 103 | `STDOVERHRPCOSTG3`<span class="ty">float?</span> | Standart genel gider payı 3 (raporlama dövizi)<span class="en">Standard overhead share 3 (reporting currency)</span> |
| 104 | `STDOVERHRPCOSTG4`<span class="ty">float?</span> | Standart genel gider payı 4 (raporlama dövizi)<span class="en">Standard overhead share 4 (reporting currency)</span> |
| 105 | `STDOVERHRPCOSTG5`<span class="ty">float?</span> | Standart genel gider payı 5 (raporlama dövizi)<span class="en">Standard overhead share 5 (reporting currency)</span> |
| 106 | `STDOVERHRPCOSTG6`<span class="ty">float?</span> | Standart genel gider payı 6 (raporlama dövizi)<span class="en">Standard overhead share 6 (reporting currency)</span> |
| 107 | `STDOVERHRPCOSTG7`<span class="ty">float?</span> | Standart genel gider payı 7 (raporlama dövizi)<span class="en">Standard overhead share 7 (reporting currency)</span> |
| 108 | `STDOVERHRPCOSTG8`<span class="ty">float?</span> | Standart genel gider payı 8 (raporlama dövizi)<span class="en">Standard overhead share 8 (reporting currency)</span> |
| 109 | `STDOVERHRPCOSTG9`<span class="ty">float?</span> | Standart genel gider payı 9 (raporlama dövizi)<span class="en">Standard overhead share 9 (reporting currency)</span> |
| 110 | `STDOVERHRPCOSTG10`<span class="ty">float?</span> | Standart genel gider payı 10 (raporlama dövizi)<span class="en">Standard overhead share 10 (reporting currency)</span> |
| 111 | `ACTOVERHCOSTG1`<span class="ty">float?</span> |  |
| 112 | `ACTOVERHCOSTG2`<span class="ty">float?</span> |  |
| 113 | `ACTOVERHCOSTG3`<span class="ty">float?</span> |  |
| 114 | `ACTOVERHCOSTG4`<span class="ty">float?</span> |  |
| 115 | `ACTOVERHCOSTG5`<span class="ty">float?</span> |  |
| 116 | `ACTOVERHCOSTG6`<span class="ty">float?</span> |  |
| 117 | `ACTOVERHCOSTG7`<span class="ty">float?</span> |  |
| 118 | `ACTOVERHCOSTG8`<span class="ty">float?</span> |  |
| 119 | `ACTOVERHCOSTG9`<span class="ty">float?</span> |  |
| 120 | `ACTOVERHCOSTG10`<span class="ty">float?</span> |  |
| 121 | `ACTOVERHRPCOSTG1`<span class="ty">float?</span> |  |
| 122 | `ACTOVERHRPCOSTG2`<span class="ty">float?</span> |  |
| 123 | `ACTOVERHRPCOSTG3`<span class="ty">float?</span> |  |
| 124 | `ACTOVERHRPCOSTG4`<span class="ty">float?</span> |  |
| 125 | `ACTOVERHRPCOSTG5`<span class="ty">float?</span> |  |
| 126 | `ACTOVERHRPCOSTG6`<span class="ty">float?</span> |  |
| 127 | `ACTOVERHRPCOSTG7`<span class="ty">float?</span> |  |
| 128 | `ACTOVERHRPCOSTG8`<span class="ty">float?</span> |  |
| 129 | `ACTOVERHRPCOSTG9`<span class="ty">float?</span> |  |
| 130 | `ACTOVERHRPCOSTG10`<span class="ty">float?</span> |  |
| 131 | `UFRSOVERHCOSTG1`<span class="ty">float?</span> |  |
| 132 | `UFRSOVERHCOSTG2`<span class="ty">float?</span> |  |
| 133 | `UFRSOVERHCOSTG3`<span class="ty">float?</span> |  |
| 134 | `UFRSOVERHCOSTG4`<span class="ty">float?</span> |  |
| 135 | `UFRSOVERHCOSTG5`<span class="ty">float?</span> |  |
| 136 | `UFRSOVERHCOSTG6`<span class="ty">float?</span> |  |
| 137 | `UFRSOVERHCOSTG7`<span class="ty">float?</span> |  |
| 138 | `UFRSOVERHCOSTG8`<span class="ty">float?</span> |  |
| 139 | `UFRSOVERHCOSTG9`<span class="ty">float?</span> |  |
| 140 | `UFRSOVERHCOSTG10`<span class="ty">float?</span> |  |
| 141 | `UFRSOVERHRPCOSTG1`<span class="ty">float?</span> |  |
| 142 | `UFRSOVERHRPCOSTG2`<span class="ty">float?</span> |  |
| 143 | `UFRSOVERHRPCOSTG3`<span class="ty">float?</span> |  |
| 144 | `UFRSOVERHRPCOSTG4`<span class="ty">float?</span> |  |
| 145 | `UFRSOVERHRPCOSTG5`<span class="ty">float?</span> |  |
| 146 | `UFRSOVERHRPCOSTG6`<span class="ty">float?</span> |  |
| 147 | `UFRSOVERHRPCOSTG7`<span class="ty">float?</span> |  |
| 148 | `UFRSOVERHRPCOSTG8`<span class="ty">float?</span> |  |
| 149 | `UFRSOVERHRPCOSTG9`<span class="ty">float?</span> |  |
| 150 | `UFRSOVERHRPCOSTG10`<span class="ty">float?</span> |  |
| 151 | `ROLLUPMATERIALCOST`<span class="ty">float?</span> |  |
| 152 | `ROLLUPEQUIPTCOST`<span class="ty">float?</span> |  |
| 153 | `ROLLUPWSCOST`<span class="ty">float?</span> |  |
| 154 | `ROLLUPLABORCOST`<span class="ty">float?</span> |  |
| 155 | `ROLLUPOVERHCOST`<span class="ty">float?</span> |  |
| 156 | `ROLLUPTOTALCOST`<span class="ty">float?</span> |  |
| 157 | `ROLLUPMATERIALRPCOST`<span class="ty">float?</span> |  |
| 158 | `ROLLUPEQUIPTRPCOST`<span class="ty">float?</span> |  |
| 159 | `ROLLUPWSRPCOST`<span class="ty">float?</span> |  |
| 160 | `ROLLUPLABORRPCOST`<span class="ty">float?</span> |  |
| 161 | `ROLLUPOVERHRPCOST`<span class="ty">float?</span> |  |
| 162 | `ROLLUPTOTALRPCOST`<span class="ty">float?</span> |  |
| 163 | `ROLLUPOVERHCOSTG1`<span class="ty">float?</span> |  |
| 164 | `ROLLUPOVERHCOSTG2`<span class="ty">float?</span> |  |
| 165 | `ROLLUPOVERHCOSTG3`<span class="ty">float?</span> |  |
| 166 | `ROLLUPOVERHCOSTG4`<span class="ty">float?</span> |  |
| 167 | `ROLLUPOVERHCOSTG5`<span class="ty">float?</span> |  |
| 168 | `ROLLUPOVERHCOSTG6`<span class="ty">float?</span> |  |
| 169 | `ROLLUPOVERHCOSTG7`<span class="ty">float?</span> |  |
| 170 | `ROLLUPOVERHCOSTG8`<span class="ty">float?</span> |  |
| 171 | `ROLLUPOVERHCOSTG9`<span class="ty">float?</span> |  |
| 172 | `ROLLUPOVERHCOSTG10`<span class="ty">float?</span> |  |
| 173 | `ROLLUPOVERHRPCOSTG1`<span class="ty">float?</span> |  |
| 174 | `ROLLUPOVERHRPCOSTG2`<span class="ty">float?</span> |  |
| 175 | `ROLLUPOVERHRPCOSTG3`<span class="ty">float?</span> |  |
| 176 | `ROLLUPOVERHRPCOSTG4`<span class="ty">float?</span> |  |
| 177 | `ROLLUPOVERHRPCOSTG5`<span class="ty">float?</span> |  |
| 178 | `ROLLUPOVERHRPCOSTG6`<span class="ty">float?</span> |  |
| 179 | `ROLLUPOVERHRPCOSTG7`<span class="ty">float?</span> |  |
| 180 | `ROLLUPOVERHRPCOSTG8`<span class="ty">float?</span> |  |
| 181 | `ROLLUPOVERHRPCOSTG9`<span class="ty">float?</span> |  |
| 182 | `ROLLUPOVERHRPCOSTG10`<span class="ty">float?</span> |  |
| 183 | `GUID`<span class="ty">varchar(37)?</span> | Kaydın genel benzersiz kimliği<span class="en">Globally unique record identifier</span> |
| 184 | `WAITBATCH`<span class="ty">float?</span> |  |
| 185 | `WAITTIME`<span class="ty">int?</span> |  |
| 186 | `PRODORDTYP`<span class="ty">smallint?</span> |  |
| 187 | `CLIENTREF`<span class="ty">int?</span> | Cari hesap referansı<span class="en">Account reference</span> |
| 188 | `MANUELEDIT`<span class="ty">smallint?</span> |  |
| 189 | `REWORK`<span class="ty">smallint?</span> | Yeniden çalışılabilir<span class="en">Reworkable</span> |
| 190 | `PARTING`<span class="ty">smallint?</span> |  |
| 191 | `PRINTDATE`<span class="ty">datetime?</span> | Yazdırılma tarihi<span class="en">Print date</span> |
| 192 | `ENTRYTYPE`<span class="ty">smallint?</span> |  |

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `PRODORDREF` | [PRODORD](LG_XXX_PRODORD.md) | `LOGICALREF` |  |
| `REVREF` | [BOMREVSN](LG_XXX_BOMREVSN.md) | `LOGICALREF` |  |
| `ROUTLINEREF` | [RTNGLINE](LG_XXX_RTNGLINE.md) | `LOGICALREF` |  |
| `OPERATIONREF` | [OPERTION](LG_XXX_OPERTION.md) | `LOGICALREF` |  |
| `OPREQREF` | [OPRTREQ](LG_XXX_OPRTREQ.md) | `LOGICALREF` |  |
| `WSREF` | [WORKSTAT](LG_XXX_WORKSTAT.md) | `LOGICALREF` |  |
| `ITEMREF` | [ITEMS](LG_XXX_ITEMS.md) | `LOGICALREF` |  |
| `BOMMASTERREF` | [BOMASTER](LG_XXX_BOMASTER.md) | `LOGICALREF` |  |
| `PROJECTREF` | [PROJECT](LG_XXX_PROJECT.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_DISPLINE_I1 | evet | `LOGICALREF` |
| I021_DISPLINE_I2 |  | `PRODORDREF`, `LINENO_` |
| I021_DISPLINE_I3 |  | `WSREF` |
| I021_DISPLINE_I4 |  | `PRODORDREF`, `ROUTLINEREF` |
| I021_DISPLINE_I5 |  | `PRODORDREF`, `OPBEGDATE`, `OPBEGTIME`, `LINENO_` |
