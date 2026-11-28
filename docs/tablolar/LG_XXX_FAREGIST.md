---
hide:
  - navigation
---

# FAREGIST

<p class="lede">Sabit kıymet kayıtları<span class="en">Fixed asset records</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_FAREGIST</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>157</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `REGCODE`<span class="ty">varchar(17)?</span> | Kayıt kodu<span class="en">Record code</span> |
| 3 | `BRANCH`<span class="ty">smallint?</span> | İşyeri numarası<span class="en">Division (branch) number</span> |
| 4 | `DEPARTMENT`<span class="ty">smallint?</span> | Bölüm numarası<span class="en">Department number</span> |
| 5 | `TRANSFER`<span class="ty">smallint?</span> | Devir / yeni kayıt<span class="en">Carrying over / new record</span> |
| 6 | `CRDREF`<span class="ty">int?</span> | Kart referansı<span class="en">Card reference</span> |
| 7 | `FICHEREF`<span class="ty">int?</span> | Hareket referansı (malzeme fişi / irsaliye)<span class="en">Transaction reference (material voucher / Receipt-Dispatch)</span> |
| 8 | `DATEIN`<span class="ty">datetime?</span> | Alım tarihi<span class="en">Purchase date</span> |
| 9 | `DATEOFDEPR`<span class="ty">datetime?</span> | Amortisman başlangıcı<span class="en">Depreciation start</span> |
| 10 | `QUANTITY`<span class="ty">float?</span> | Miktar<span class="en">Quantity</span> |
| 11 | `TOTOUT`<span class="ty">float?</span> | İndirilen miktar<span class="en">Decreased quantity</span> |
| 12 | `INVALUE`<span class="ty">float?</span> | Giriş maliyeti<span class="en">Input cost</span> |
| 13 | `VATAMOUNT`<span class="ty">float?</span> | İndirilecek KDV<span class="en">Deferred VAT</span> |
| 14 | `VATDUR`<span class="ty">smallint?</span> | KDV süresi<span class="en">VAT duration</span> |
| 15 | `DEPRRATE`<span class="ty">float?</span> | Amortisman oranı<span class="en">Depreciation rate</span> |
| 16 | `DEPRDUR`<span class="ty">smallint?</span> | Amortisman periyodu<span class="en">Depreciation period</span> |
| 17 | `DEPRTYPE`<span class="ty">smallint?</span> | Amortisman türü<span class="en">Depreciation type</span> |
| 18 | `REVFLAG`<span class="ty">smallint?</span> | Değerleme işareti<span class="en">Revaluation flag</span> |
| 19 | `REVDEPFLAG`<span class="ty">smallint?</span> | Değerleme amortisman işareti<span class="en">Revaluation depreciation flag</span> |
| 20 | `PARTDEP`<span class="ty">smallint?</span> | Parçalı amortisman<span class="en">Partial depreciation</span> |
| 21 | `CANCELLED`<span class="ty">smallint?</span> | İptal edildi<span class="en">Cancelled</span> |
| 22 | `REPORTRATE`<span class="ty">float?</span> | Raporlama dövizi kuru<span class="en">Reporting currency rate</span> |
| 23 | `INVALUEX`<span class="ty">float?</span> | Giriş maliyeti (RD)<span class="en">Input cost (reporting currency)</span> |
| 24 | `EXPTOTAL`<span class="ty">float?</span> | Toplam masraf<span class="en">Total expense</span> |
| 25 | `ACCUMDEPR`<span class="ty">float?</span> | Toplam amortisman<span class="en">Total depreciation</span> |
| 26 | `ACCUMREVAL`<span class="ty">float?</span> | Toplam yeniden değerleme<span class="en">Total revaluation</span> |
| 27 | `EXPTOTALX`<span class="ty">float?</span> | Toplam masraf (RD)<span class="en">Total expense (reporting currency)</span> |
| 28 | `ACCUMDEPRX`<span class="ty">float?</span> | Birikmiş amortisman (raporlama dövizi)<span class="en">Accumulated depreciation (reporting currency)</span> |
| 29 | `ACCUMREVALX`<span class="ty">float?</span> | Birikmiş yeniden değerleme (raporlama dövizi)<span class="en">Accumulated revaluation (reporting currency)</span> |
| 30 | `DEPRTYPE2`<span class="ty">smallint?</span> | Alternatif amortisman türü<span class="en">Alternative depreciation type</span> |
| 31 | `DEPRRATE2`<span class="ty">float?</span> | Alternatif amortisman oranı<span class="en">Alternative depreciation rate</span> |
| 32 | `DEPRDUR2`<span class="ty">smallint?</span> | Alternatif amortisman periyodu<span class="en">Alternative depreciation period</span> |
| 33 | `REVALFLAG2`<span class="ty">smallint?</span> | Alternatif yeniden değerleme işareti<span class="en">Alternative revaluation flag</span> |
| 34 | `REVDEPRFLAG2`<span class="ty">smallint?</span> | Alternatif amortisman değerleme işareti<span class="en">Alternative revaluation depreciation flag</span> |
| 35 | `BEGREVAL`<span class="ty">float?</span> | Kayıtlı sabit kıymet değerleme<span class="en">Registered fixed asset revaluation</span> |
| 36 | `BEGDEPR`<span class="ty">float?</span> | Kayıtlı sabit kıymet amortismanı<span class="en">Registered fixed asset depreciation</span> |
| 37 | `BEGREVDEPR`<span class="ty">float?</span> | Kayıtlı sabit kıymet değerleme amortismanı<span class="en">Registered fixed asset revaluation depreciation</span> |
| 38 | `BEGREVALX`<span class="ty">float?</span> | Kayıtlı sabit kıymet değerleme (RD)<span class="en">Registered fixed asset revalution (reporting currency)</span> |
| 39 | `BEGDEPRX`<span class="ty">float?</span> | Kayıtlı sabit kıymet amortismanı (RD)<span class="en">Registered fixed asset depreciation (reporting currency)</span> |
| 40 | `BEGREVDEPRX`<span class="ty">float?</span> | Kayıtlı sabit kıymet değerleme amortismanı (RD)<span class="en">Registered fixed asset revalution depreciation (reporting currency)</span> |
| 41 | `OPVALS_BEGREVAL`<span class="ty">float?</span> | Kayıtlı sabit kıymet değerleme (açılışta)<span class="en">Registered fixed asset revaluation (at opening)</span> |
| 42 | `OPVALS_BEGDEPR`<span class="ty">float?</span> | Kayıtlı sabit kıymet amortismanı (açılışta)<span class="en">Registered fixed asset depreciation (at opening)</span> |
| 43 | `OPVALS_BEGREVDEPR`<span class="ty">float?</span> | Kayıtlı sabit kıymet değerleme amortismanı (açılışta)<span class="en">Registered fixed asset revaluation depreciation (at opening)</span> |
| 44 | `OPVALSX_BEGREVAL`<span class="ty">float?</span> | Kayıtlı sabit kıymet değerleme (açılışta, RD)<span class="en">Registered fixed asset revaluation (at opening, reporting currency)</span> |
| 45 | `OPVALSX_BEGDEPR`<span class="ty">float?</span> | Kayıtlı sabit kıymet amortismanı (açılışta, RD)<span class="en">Registered fixed asset depreciation (at opening, reporting currency)</span> |
| 46 | `OPVALSX_BEGREVDEPR`<span class="ty">float?</span> | Kayıtlı sabit kıymet değerleme amortismanı (açılışta, RD)<span class="en">Registered fixed asset revaluation depreciation (at opening, reporting currency)</span> |
| 47 | `DATEOFDEPR2`<span class="ty">int?</span> | Amortisman başlangıcı 2<span class="en">Depreciation start 2</span> |
| 48 | `PARTDEP2`<span class="ty">smallint?</span> | Parçalı amortisman 2<span class="en">Partial depreciation 2</span> |
| 49 | `SITEID`<span class="ty">smallint?</span> | Kaydın oluşturulduğu site (dağıtık veri aktarımı)<span class="en">Site where the record was created (distributed data exchange)</span> |
| 50 | `RECSTATUS`<span class="ty">smallint?</span> | Kayıt aktarım durumu (dağıtık veri aktarımı)<span class="en">Record transfer status (distributed data exchange)</span> |
| 51 | `ORGLOGICREF`<span class="ty">int?</span> | Kaynak sitedeki orijinal kayıt numarası<span class="en">Original record ID at the source site</span> |
| 52 | `DEPRTYPE3`<span class="ty">smallint?</span> | Enflasyon muhasebesi amortisman türü<span class="en">Inflation accounting depreciation type</span> |
| 53 | `DEPRRATE3`<span class="ty">float?</span> | Enflasyon muhasebesi amortisman oranı<span class="en">Inflation accounting depreciation rate</span> |
| 54 | `DEPRDUR3`<span class="ty">smallint?</span> | Enflasyon muhasebesi amortisman periyodu<span class="en">Inflation accounting depreciation period</span> |
| 55 | `PARTDEP3`<span class="ty">smallint?</span> | Enflasyon muhasebesi parçalı amortisman<span class="en">Inflation accounting partial depreciation</span> |
| 56 | `DATEOFDEPR3`<span class="ty">datetime?</span> | Enflasyon muhasebesi amortisman tarihi<span class="en">Inflation accounting depreciation date</span> |
| 57 | `OPVALSINF_BEGREVAL`<span class="ty">float?</span> | Enflasyon muhasebesi sabit kıymet değerleme (devir)<span class="en">Inflation accounting fixed asset revaluation (at opening)</span> |
| 58 | `OPVALSINF_BEGDEPR`<span class="ty">float?</span> | Enflasyon düzeltmeli devreden birikmiş amortisman<span class="en">Inflation-adjusted carried-over accumulated depreciation</span> |
| 59 | `OPVALSINF_BEGREVDEPR`<span class="ty">float?</span> | Enflasyon muhasebesi sabit kıymet değerleme amortismanı (devir)<span class="en">Inflation accounting registered fixed asset revaluation depreciation (at opening)</span> |
| 60 | `OPVALSINFX_BEGREVAL`<span class="ty">float?</span> | Enflasyon muhasebesi sabit kıymet değerleme (devir, RD)<span class="en">Inflation accounting registered fixed asset revaluation (at opening, reporting currency)</span> |
| 61 | `OPVALSINFX_BEGDEPR`<span class="ty">float?</span> | Enflasyon muhasebesi sabit kıymet amortismanı (devir, RD)<span class="en">Inflation accounting registered fixed asset depreciation (at opening, reporting currency)</span> |
| 62 | `OPVALSINFX_BEGREVDEPR`<span class="ty">float?</span> | Enflasyon muhasebesi sabit kıymet değerleme amortismanı (devir, RD)<span class="en">Inflation accounting registered fixed asset revaluation depreciation (at opening, reporting currency)</span> |
| 63 | `DIFFPRICE`<span class="ty">float?</span> | Fiyat farkı<span class="en">Price difference</span> |
| 64 | `DIFFREPPRICE`<span class="ty">float?</span> | Fiyat farkı (RD)<span class="en">Price difference (rep. curr)</span> |
| 65 | `INFIDX`<span class="ty">float?</span> | Enflasyon endeksi<span class="en">Inflation index</span> |
| 66 | `INVDISCINCL`<span class="ty">smallint?</span> | Yatırım indirimine tabi<span class="en">Subject to investment allowance</span> |
| 67 | `INVDISCRATE`<span class="ty">float?</span> | Yatırım indirim oranı<span class="en">Investment discount rate</span> |
| 68 | `ANNUALDISTVAL`<span class="ty">smallint?</span> | Yıllara yaygın maliyet kullanılacak<span class="en">Yearly costing will be used</span> |
| 69 | `INFLBASEDVALUE`<span class="ty">float?</span> | Enflasyon düzeltmesine esas tutar<span class="en">Inflation adjustment base amount</span> |
| 70 | `REGDEFINITION`<span class="ty">varchar(51)?</span> | Sabit kıymet kaydı açıklaması<span class="en">Fixed asset record definition</span> |
| 71 | `DEPRTYPE4`<span class="ty">smallint?</span> | Enflasyon muhasebesi amortisman türü<span class="en">Inflation accounting depreciation type</span> |
| 72 | `DEPRRATE4`<span class="ty">float?</span> | Enflasyon muhasebesi amortisman oranı<span class="en">Inflation accounting depreciation rate</span> |
| 73 | `DEPRDUR4`<span class="ty">smallint?</span> | Enflasyon muhasebesi amortisman periyodu<span class="en">Inflation accounting depreciation period</span> |
| 74 | `PARTDEP4`<span class="ty">smallint?</span> | Enflasyon muhasebesi parçalı amortisman<span class="en">Inflation accounting partial depreciation</span> |
| 75 | `DATEOFDEPR4`<span class="ty">datetime?</span> | Enflasyon muhasebesi amortisman tarihi<span class="en">Inflation accounting depreciation date</span> |
| 76 | `OPVALSINF2_BEGREVAL`<span class="ty">float?</span> | Enflasyon muhasebesi sabit kıymet değerleme (devir)<span class="en">Inflation accounting fixed asset revaluation (at opening)</span> |
| 77 | `OPVALSINF2_BEGDEPR`<span class="ty">float?</span> | Enflasyon muhasebesi sabit kıymet amortismanı (devir)<span class="en">Inflation accounting registered fixed asset depreciation (at opening)</span> |
| 78 | `OPVALSINF2_BEGREVDEPR`<span class="ty">float?</span> | Enflasyon muhasebesi sabit kıymet değerleme amortismanı (devir)<span class="en">Inflation accounting registered fixed asset revaluation depreciation (at opening)</span> |
| 79 | `OPVALSINFX2_BEGREVAL`<span class="ty">float?</span> | Enflasyon muhasebesi sabit kıymet değerleme (devir, RD)<span class="en">Inflation accounting registered fixed asset revaluation (at opening, reporting currency)</span> |
| 80 | `OPVALSINFX2_BEGDEPR`<span class="ty">float?</span> | Enflasyon muhasebesi sabit kıymet amortismanı (devir, RD)<span class="en">Inflation accounting registered fixed asset depreciation (at opening, reporting currency)</span> |
| 81 | `OPVALSINFX2_BEGREVDEPR`<span class="ty">float?</span> | Enflasyon muhasebesi sabit kıymet değerleme amortismanı (devir, RD)<span class="en">Inflation accounting registered fixed asset revaluation depreciation (at opening, reporting currency)</span> |
| 82 | `INFIDX2`<span class="ty">float?</span> | Enflasyon endeksi 2<span class="en">Inflation index 2</span> |
| 83 | `ANNUALDISTVAL2`<span class="ty">smallint?</span> | Yıllara yaygın maliyet kullanılacak<span class="en">Yearly costing will be used</span> |
| 84 | `INFLBASEDVALUE2`<span class="ty">float?</span> | Enflasyon düzeltmesine esas tutar 2<span class="en">Inflation adjustment base amount 2</span> |
| 85 | `DATEACTIVE`<span class="ty">datetime?</span> | Aktif tarihi<span class="en">Active date</span> |
| 86 | `TAXEXPRATE2`<span class="ty">float?</span> |  |
| 87 | `TAXACCFLAG`<span class="ty">smallint?</span> |  |
| 88 | `ACCFICHEREF`<span class="ty">int?</span> | Muhasebe fişi referansı<span class="en">Accounting voucher reference</span> |
| 89 | `REGTYPCOD`<span class="ty">varchar(25)?</span> |  |
| 90 | `REGTYPDEF`<span class="ty">varchar(51)?</span> |  |
| 91 | `REGEXPENSCOD`<span class="ty">varchar(25)?</span> |  |
| 92 | `REGEXPENSDEF`<span class="ty">varchar(51)?</span> |  |
| 93 | `DEPRSTPREASN`<span class="ty">smallint?</span> | Amortisman durdurma nedeni<span class="en">Depreciation stop reason</span> |
| 94 | `DEPRSTPDATE`<span class="ty">datetime?</span> | Amortisman durdurma tarihi<span class="en">Depreciation stop date</span> |
| 95 | `PRODCAPACITY`<span class="ty">float?</span> |  |
| 96 | `CAPACITYUNIT`<span class="ty">varchar(51)?</span> | Kapasite birimi<span class="en">Capacity unit</span> |
| 97 | `TAXEXPTYP2`<span class="ty">smallint?</span> |  |
| 98 | `CURRTYPE`<span class="ty">smallint?</span> | Döviz türü<span class="en">Currency type</span> |
| 99 | `CYPHCODE`<span class="ty">varchar(11)?</span> | Yetki kodu<span class="en">Authorization code</span> |
| 100 | `APPROVE`<span class="ty">smallint?</span> | Onay durumu<span class="en">Approval status</span> |
| 101 | `APPROVEDATE`<span class="ty">datetime?</span> | Onay tarihi<span class="en">Approval date</span> |
| 102 | `DATEOFDEPR5`<span class="ty">int?</span> |  |
| 103 | `DEPRRATE5`<span class="ty">float?</span> |  |
| 104 | `DEPRDUR5`<span class="ty">smallint?</span> |  |
| 105 | `DEPRTYPE5`<span class="ty">smallint?</span> |  |
| 106 | `REVALFLAG5`<span class="ty">smallint?</span> |  |
| 107 | `REVDEPRFLAG5`<span class="ty">smallint?</span> |  |
| 108 | `PARTDEP5`<span class="ty">smallint?</span> |  |
| 109 | `OPVALSINF3_BEGREVAL`<span class="ty">float?</span> |  |
| 110 | `OPVALSINF3_BEGDEPR`<span class="ty">float?</span> |  |
| 111 | `OPVALSINF3_BEGREVDEPR`<span class="ty">float?</span> |  |
| 112 | `OPVALSINFX3_BEGREVAL`<span class="ty">float?</span> |  |
| 113 | `OPVALSINFX3_BEGDEPR`<span class="ty">float?</span> |  |
| 114 | `OPVALSINFX3_BEGREVDEPR`<span class="ty">float?</span> |  |
| 115 | `DEPRDURTYPE2`<span class="ty">smallint?</span> |  |
| 116 | `CAPIBLOCK_CREATEDBY`<span class="ty">smallint?</span> | Kaydı oluşturan kullanıcı<span class="en">User who created the record</span> |
| 117 | `CAPIBLOCK_CREADEDDATE`<span class="ty">datetime?</span> | Oluşturma tarihi<span class="en">Creation date</span> |
| 118 | `CAPIBLOCK_CREATEDHOUR`<span class="ty">smallint?</span> | Oluşturma saati<span class="en">Creation hour</span> |
| 119 | `CAPIBLOCK_CREATEDMIN`<span class="ty">smallint?</span> | Oluşturma dakikası<span class="en">Creation minute</span> |
| 120 | `CAPIBLOCK_CREATEDSEC`<span class="ty">smallint?</span> | Oluşturma saniyesi<span class="en">Creation second</span> |
| 121 | `CAPIBLOCK_MODIFIEDBY`<span class="ty">smallint?</span> | Kaydı son değiştiren kullanıcı<span class="en">User who last modified the record</span> |
| 122 | `CAPIBLOCK_MODIFIEDDATE`<span class="ty">datetime?</span> | Son değişiklik tarihi<span class="en">Last modification date</span> |
| 123 | `CAPIBLOCK_MODIFIEDHOUR`<span class="ty">smallint?</span> | Son değişiklik saati<span class="en">Last modification hour</span> |
| 124 | `CAPIBLOCK_MODIFIEDMIN`<span class="ty">smallint?</span> | Son değişiklik dakikası<span class="en">Last modification minute</span> |
| 125 | `CAPIBLOCK_MODIFIEDSEC`<span class="ty">smallint?</span> | Son değişiklik saniyesi<span class="en">Last modification second</span> |
| 126 | `PROJECTREF`<span class="ty">int?</span> | Proje referansı<span class="en">Project reference</span> |
| 127 | `DEPRDURTYPE5`<span class="ty">smallint?</span> |  |
| 128 | `TFRSVALUE`<span class="ty">float?</span> | TFRS değeri<span class="en">TFRS (IFRS) value</span> |
| 129 | `SOURCEINDEX`<span class="ty">smallint?</span> | Ambar numarası<span class="en">Warehouse number</span> |
| 130 | `GUID`<span class="ty">varchar(37)?</span> | Kaydın genel benzersiz kimliği<span class="en">Globally unique record identifier</span> |
| 131 | `CENTERREF`<span class="ty">int?</span> | Masraf merkezi referansı<span class="en">Cost center reference</span> |
| 132 | `FAUSEFULLIFECODE`<span class="ty">varchar(11)?</span> | Faydalı ömür kodu<span class="en">Useful life code</span> |
| 133 | `FAUSEFULLIFECODE2`<span class="ty">varchar(11)?</span> | Faydalı ömür kodu 2<span class="en">Useful life code 2</span> |
| 134 | `FAUSEFULLIFECODE3`<span class="ty">varchar(11)?</span> | Faydalı ömür kodu 3<span class="en">Useful life code 3</span> |
| 135 | `FAUSEFULLIFECODE4`<span class="ty">varchar(11)?</span> | Faydalı ömür kodu 4<span class="en">Useful life code 4</span> |
| 136 | `FAUSEFULLIFECODE5`<span class="ty">varchar(11)?</span> | Faydalı ömür kodu 5<span class="en">Useful life code 5</span> |
| 137 | `TOTREVAMOUNT`<span class="ty">float?</span> | Toplam yeniden değerleme tutarı<span class="en">Total revaluation amount</span> |
| 138 | `TOTREVAMOUNTX`<span class="ty">float?</span> |  |
| 139 | `FIGSCOSTOP`<span class="ty">float?</span> |  |
| 140 | `FIGSCOSTOPX`<span class="ty">float?</span> |  |
| 141 | `MAINTBEGDATE`<span class="ty">datetime?</span> | Bakım başlangıç tarihi<span class="en">Maintenance start date</span> |
| 142 | `MAINTTYPE`<span class="ty">smallint?</span> | Bakım türü<span class="en">Maintenance type</span> |
| 143 | `MAINTLIFEASRATIO`<span class="ty">smallint?</span> |  |
| 144 | `OTVAMOUNT`<span class="ty">float?</span> | ÖTV tutarı<span class="en">Special consumption tax (ÖTV) amount</span> |
| 145 | `MAINTPERUNIT`<span class="ty">smallint?</span> |  |
| 146 | `MAINTPERIOD`<span class="ty">float?</span> |  |
| 147 | `MAINTLIFE`<span class="ty">float?</span> |  |
| 148 | `MAINTUSAGELIFE`<span class="ty">float?</span> |  |
| 149 | `MAINTLIFETRACKTYPE`<span class="ty">smallint?</span> |  |
| 150 | `WSREF`<span class="ty">int?</span> | İş istasyonu referansı<span class="en">Workstation reference</span> |
| 151 | `MAINTLIFETYPE`<span class="ty">smallint?</span> |  |
| 152 | `MAINTNUMBER`<span class="ty">int?</span> |  |
| 153 | `MAINTFACTOR`<span class="ty">smallint?</span> |  |
| 154 | `SPECODE`<span class="ty">varchar(11)?</span> | Özel kod<span class="en">Special code</span> |
| 155 | `FIGSTOTCOSTX`<span class="ty">float?</span> |  |
| 156 | `FIGSTOTCOST`<span class="ty">float?</span> |  |
| 157 | `BEGSKIPCNT`<span class="ty">smallint?</span> |  |

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `CRDREF` | [ITEMS](LG_XXX_ITEMS.md) | `LOGICALREF` |  |
| `FICHEREF` | [STFICHE](LG_XXX_YY_STFICHE.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_FAREGIST_I1 | evet | `LOGICALREF` |
| I021_FAREGIST_I2 |  | `CRDREF`, `DATEIN` |
| I021_FAREGIST_I3 | evet | `REGCODE` |
