---
hide:
  - navigation
---

# CLRNUMS

<p class="lede">Cari hesap risk toplamları<span class="en">Account risk totals</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_YY_CLRNUMS</dd></div>
<div><dt>Kapsam</dt><dd>Dönem</dd></div>
<div><dt>Alan</dt><dd>114</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `CLCARDREF`<span class="ty">int?</span> | Cari hesap referansı<span class="en">Account receivable / payable reference</span> |
| 3 | `RISKTYPE`<span class="ty">smallint?</span> | Risk türü<span class="en">Risk type</span> |
| 4 | `RISKOVER`<span class="ty">smallint?</span> | Risk limiti aşıldığında yapılacak işlem<span class="en">Action when risk limit is exceeded</span> |
| 5 | `PS`<span class="ty">float?</span> | Protestolu senetler<span class="en">Protested promissory notes</span> |
| 6 | `KC`<span class="ty">float?</span> | Karşılıksız çekler<span class="en">Bounced cheques</span> |
| 7 | `RISKTOTAL`<span class="ty">float?</span> | Risk toplamı<span class="en">Risk total</span> |
| 8 | `DESPRISKTOTAL`<span class="ty">float?</span> | İrsaliye risk toplamı<span class="en">Dispatch risk total</span> |
| 9 | `RISKLIMIT`<span class="ty">float?</span> | Risk limiti<span class="en">Risk limit</span> |
| 10 | `RISKBALANCED`<span class="ty">float?</span> | Sevkedilen (ayarlanan) risk<span class="en">Delivered credit</span> |
| 11 | `CEKRISKFACTOR`<span class="ty">float?</span> | Çek risk faktörü<span class="en">Cheque risk factor</span> |
| 12 | `SENETRISKFACTOR`<span class="ty">float?</span> | Senet risk faktörü<span class="en">Promissory note risk factor</span> |
| 13 | `CEK0_DEBIT`<span class="ty">float?</span> | Çek (borç)<span class="en">Check debit</span> |
| 14 | `CEK0_CREDIT`<span class="ty">float?</span> | Çek (alacak)<span class="en">Check credit</span> |
| 15 | `CEK1_DEBIT`<span class="ty">float?</span> | Çek (borç)<span class="en">Check debit</span> |
| 16 | `CEK1_CREDIT`<span class="ty">float?</span> | Çek (alacak)<span class="en">Check credit</span> |
| 17 | `SENET0_DEBIT`<span class="ty">float?</span> | Senet - borç<span class="en">P.Note debit</span> |
| 18 | `SENET0_CREDIT`<span class="ty">float?</span> | Senet - alacak<span class="en">P.Note credit</span> |
| 19 | `SENET1_DEBIT`<span class="ty">float?</span> | Senet - borç<span class="en">P.Note debit</span> |
| 20 | `SENET1_CREDIT`<span class="ty">float?</span> | Senet - alacak<span class="en">P.Note credit</span> |
| 21 | `CEKCURR0_DEBIT`<span class="ty">float?</span> | Çek (borç)<span class="en">Check debit</span> |
| 22 | `CEKCURR0_CREDIT`<span class="ty">float?</span> | Çek (alacak)<span class="en">Check credit</span> |
| 23 | `CEKCURR1_DEBIT`<span class="ty">float?</span> | Çek (borç)<span class="en">Check debit</span> |
| 24 | `CEKCURR1_CREDIT`<span class="ty">float?</span> | Çek (alacak)<span class="en">Check credit</span> |
| 25 | `SENETCURR0_DEBIT`<span class="ty">float?</span> | Senet - borç<span class="en">P.Note debit</span> |
| 26 | `SENETCURR0_CREDIT`<span class="ty">float?</span> | Senet - alacak<span class="en">P.Note credit</span> |
| 27 | `SENETCURR1_DEBIT`<span class="ty">float?</span> | Senet - borç<span class="en">P.Note debit</span> |
| 28 | `SENETCURR1_CREDIT`<span class="ty">float?</span> | Senet - alacak<span class="en">P.Note credit</span> |
| 29 | `ORDRISKOVER`<span class="ty">smallint?</span> | Sipariş risk limiti aşıldığında yapılacak işlem<span class="en">Action when order risk limit is exceeded</span> |
| 30 | `DESPRISKOVER`<span class="ty">smallint?</span> | İrsaliye risk limiti aşıldığında yapılacak işlem<span class="en">Action when dispatch risk limit is exceeded</span> |
| 31 | `USEREPRISK`<span class="ty">smallint?</span> | Risk takibinde raporlama dövizi kullanılır<span class="en">Use reporting currency for risk tracking</span> |
| 32 | `REPRISKTOTAL`<span class="ty">float?</span> | Risk toplamı (raporlama dövizi)<span class="en">Risk total (reporting currency)</span> |
| 33 | `REPDESPRISKTOTAL`<span class="ty">float?</span> | İrsaliye risk toplamı (raporlama dövizi)<span class="en">Dispatch risk total (reporting currency)</span> |
| 34 | `REPRISKLIMIT`<span class="ty">float?</span> | Risk limiti (raporlama dövizi)<span class="en">Risk limit (reporting currency)</span> |
| 35 | `REPRISKBALANCED`<span class="ty">float?</span> | RD ayarlanmış risk<span class="en">Reporting currency delivered credit</span> |
| 36 | `REPPS`<span class="ty">float?</span> | Protestolu senetler (raporlama dövizi)<span class="en">Protested promissory notes (reporting currency)</span> |
| 37 | `REPKC`<span class="ty">float?</span> | Karşılıksız çekler (raporlama dövizi)<span class="en">Bounced cheques (reporting currency)</span> |
| 38 | `ORDRISKTOTAL`<span class="ty">float?</span> | Sipariş risk toplamı<span class="en">Order risk total</span> |
| 39 | `ORDRISKTOTALSUGG`<span class="ty">float?</span> | Öneri siparişler risk toplamı<span class="en">Suggested orders risk total</span> |
| 40 | `REPORDRISKTOTAL`<span class="ty">float?</span> | Sipariş risk toplamı (raporlama dövizi)<span class="en">Order credit total (reporting currency)</span> |
| 41 | `REPORDRISKTOTALSUGG`<span class="ty">float?</span> | Sipariş risk toplamı (öneri, raporlama dövizi)<span class="en">Order credit total (suggestion, reporting currency)</span> |
| 42 | `RISKTYPES1`<span class="ty">smallint?</span> |  |
| 43 | `RISKTYPES2`<span class="ty">smallint?</span> |  |
| 44 | `RISKTYPES3`<span class="ty">smallint?</span> |  |
| 45 | `RISKTYPES4`<span class="ty">smallint?</span> |  |
| 46 | `RISKTYPES5`<span class="ty">smallint?</span> |  |
| 47 | `RISKTYPES6`<span class="ty">smallint?</span> |  |
| 48 | `RISKTYPES7`<span class="ty">smallint?</span> |  |
| 49 | `RISKTYPES8`<span class="ty">smallint?</span> |  |
| 50 | `RISKTYPES9`<span class="ty">smallint?</span> |  |
| 51 | `RISKTYPES10`<span class="ty">smallint?</span> |  |
| 52 | `RISKTYPES11`<span class="ty">smallint?</span> |  |
| 53 | `RISKTYPES12`<span class="ty">smallint?</span> |  |
| 54 | `RISKTYPES13`<span class="ty">smallint?</span> |  |
| 55 | `RISKTYPES14`<span class="ty">smallint?</span> |  |
| 56 | `RISKTYPES15`<span class="ty">smallint?</span> |  |
| 57 | `CSTCEKRISKFACTOR`<span class="ty">float?</span> | Müşteri çekleri risk faktörü<span class="en">Customer cheques risk factor</span> |
| 58 | `CSTSENETRISKFACTOR`<span class="ty">float?</span> | Müşteri senetleri risk faktörü<span class="en">Customer promissory notes risk factor</span> |
| 59 | `RISKGRPCONTROL`<span class="ty">smallint?</span> |  |
| 60 | `ACCRISKOVER`<span class="ty">smallint?</span> | Hesap riski limiti aşımında yapılacak işlem<span class="en">Action when account risk limit is exceeded</span> |
| 61 | `CSTCSRISKOVER`<span class="ty">smallint?</span> | Müşteri çek/senetleri risk limiti aşıldığında yapılacak işlem<span class="en">Action when customer cheques/notes risk limit is exceeded</span> |
| 62 | `MYCSRISKOVER`<span class="ty">smallint?</span> | Kendi çek/senetlerimiz risk limiti aşıldığında yapılacak işlem<span class="en">Action when own cheques/notes risk limit is exceeded</span> |
| 63 | `RISKCTRLTYPE`<span class="ty">smallint?</span> |  |
| 64 | `ACCRISKTOTAL`<span class="ty">float?</span> | Hesap riski toplamı<span class="en">Account risk total</span> |
| 65 | `REPACCRISKTOTAL`<span class="ty">float?</span> | Açık hesap risk toplamı (raporlama dövizi)<span class="en">Open account credit total (reporting currency)</span> |
| 66 | `CSTCSRISKTOTAL`<span class="ty">float?</span> | Müşteri çek/senet risk toplamı<span class="en">Customer cheque/note risk total</span> |
| 67 | `REPCSTCSRISKTOTAL`<span class="ty">float?</span> | Müşteri çek/senet risk toplamı (raporlama dövizi)<span class="en">Customer check/note credit total (reporting currency)</span> |
| 68 | `MYCSRISKTOTAL`<span class="ty">float?</span> | Kendi çek/senetlerimiz risk toplamı<span class="en">Own cheques/notes risk total</span> |
| 69 | `REPMYCSRISKTOTAL`<span class="ty">float?</span> | Kendi çek/senet risk toplamı (raporlama dövizi)<span class="en">Own check/note credit total (reporting currency)</span> |
| 70 | `ACCRISKLIMIT`<span class="ty">float?</span> | Hesap riski limiti<span class="en">Account risk limit</span> |
| 71 | `REPACCRISKLIMIT`<span class="ty">float?</span> | Açık hesap risk limiti (raporlama dövizi)<span class="en">Open account credit limit (reporting currency)</span> |
| 72 | `CSTCSRISKLIMIT`<span class="ty">float?</span> | Müşteri çek/senet risk limiti<span class="en">Customer cheque/note risk limit</span> |
| 73 | `REPCSTCSRISKLIMIT`<span class="ty">float?</span> | Müşteri çek/senet risk limiti (raporlama dövizi)<span class="en">Customer check/note credit limit (reporting currency)</span> |
| 74 | `MYCSRISKLIMIT`<span class="ty">float?</span> | Kendi çek/senetlerimiz risk limiti<span class="en">Own cheques/notes risk limit</span> |
| 75 | `REPMYCSRISKLIMIT`<span class="ty">float?</span> | Kendi çek/senet risk limiti (raporlama dövizi)<span class="en">Own check/note credit limit (reporting currency)</span> |
| 76 | `DESPRISKLIMIT`<span class="ty">float?</span> | İrsaliye risk limiti<span class="en">Dispatch risk limit</span> |
| 77 | `REPDESPRISKLIMIT`<span class="ty">float?</span> | İrsaliye risk limiti (raporlama dövizi)<span class="en">Dispatch credit limit (reporting currency)</span> |
| 78 | `ORDRISKLIMIT`<span class="ty">float?</span> | Sipariş risk limiti<span class="en">Order risk limit</span> |
| 79 | `REPORDRISKLIMIT`<span class="ty">float?</span> | Sipariş risk limiti (raporlama dövizi)<span class="en">Order credit limit (reporting currency)</span> |
| 80 | `ORDRISKLIMITSUGG`<span class="ty">float?</span> | Öneri siparişler risk limiti<span class="en">Suggested orders risk limit</span> |
| 81 | `REPORDRISKLIMITSUGG`<span class="ty">float?</span> | Öneri siparişler risk limiti (raporlama dövizi)<span class="en">Suggested orders risk limit (reporting currency)</span> |
| 82 | `ACCRSKBLNCED`<span class="ty">float?</span> |  |
| 83 | `REPACCRSKBLNCED`<span class="ty">float?</span> |  |
| 84 | `CSTCSRSKBLNCED`<span class="ty">float?</span> |  |
| 85 | `REPCSTCSRSKBLNCED`<span class="ty">float?</span> |  |
| 86 | `MYCSRSKBLNCED`<span class="ty">float?</span> |  |
| 87 | `REPMYCSRSKBLNCED`<span class="ty">float?</span> |  |
| 88 | `DESPRSKBLNCED`<span class="ty">float?</span> |  |
| 89 | `REPDESPRSKBLNCED`<span class="ty">float?</span> |  |
| 90 | `ORDRSKBLNCED`<span class="ty">float?</span> |  |
| 91 | `REPORDRSKBLNCED`<span class="ty">float?</span> |  |
| 92 | `ORDRSKBLNCEDSUG`<span class="ty">float?</span> |  |
| 93 | `REPORDRSKBLNCEDSUG`<span class="ty">float?</span> |  |
| 94 | `ORDRISKOVERSUGG`<span class="ty">smallint?</span> | Öneri siparişler risk limiti aşıldığında yapılacak işlem<span class="en">Action when suggested orders risk limit is exceeded</span> |
| 95 | `CSDOWNSRISK`<span class="ty">smallint?</span> |  |
| 96 | `CSTCSCIRORISKOVER`<span class="ty">smallint?</span> | Ciro edilen müşteri çek/senetleri risk limiti aşıldığında yapılacak işlem<span class="en">Action when endorsed customer cheques/notes risk limit is exceeded</span> |
| 97 | `CSTCIROCEKRISKFAC`<span class="ty">float?</span> | Ciro edilen müşteri çekleri risk faktörü<span class="en">Endorsed customer cheques risk factor</span> |
| 98 | `CSTCIROSENETRISKFAC`<span class="ty">float?</span> | Ciro edilen müşteri senetleri risk faktörü<span class="en">Endorsed customer promissory notes risk factor</span> |
| 99 | `CSCIRODOWNSRISK`<span class="ty">smallint?</span> |  |
| 100 | `CSTCSCIRORISKLIMIT`<span class="ty">float?</span> | Ciro edilen müşteri çek/senet risk limiti<span class="en">Endorsed customer cheque/note risk limit</span> |
| 101 | `REPCSTCSCIRORISKLIM`<span class="ty">float?</span> | Ciro edilen müşteri çek/senet risk limiti (raporlama dövizi)<span class="en">Endorsed customer check/note credit limit (reporting currency)</span> |
| 102 | `CSTCSCIRORSKBLNCED`<span class="ty">float?</span> |  |
| 103 | `REPCSTCSCIRORSKBLN`<span class="ty">float?</span> |  |
| 104 | `CSTCSOWNRISKTOTAL`<span class="ty">float?</span> |  |
| 105 | `REPCSTCSOWNRISKTOT`<span class="ty">float?</span> |  |
| 106 | `CSTCSCIRORISKTOTAL`<span class="ty">float?</span> | Ciro edilen müşteri çek/senet risk toplamı<span class="en">Endorsed customer cheque/note risk total</span> |
| 107 | `REPCSTCSCIRORISKTOT`<span class="ty">float?</span> | Ciro edilen müşteri çek/senet risk toplamı (raporlama dövizi)<span class="en">Endorsed customer check/note credit total (reporting currency)</span> |
| 108 | `DESPRISKOVERSUG`<span class="ty">smallint?</span> |  |
| 109 | `DESPRISKLIMITSUG`<span class="ty">float?</span> |  |
| 110 | `REPDESPRISKLIMITSUG`<span class="ty">float?</span> |  |
| 111 | `DESPRISKTOTALSUG`<span class="ty">float?</span> |  |
| 112 | `REPDESPRISKTOTALSUG`<span class="ty">float?</span> |  |
| 113 | `DESPRSKBLNCEDSUG`<span class="ty">float?</span> |  |
| 114 | `REPDESPRSKBLNCEDSUG`<span class="ty">float?</span> |  |

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `CLCARDREF` | [CLCARD](LG_XXX_CLCARD.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_06_CLRNUMS_I1 | evet | `LOGICALREF` |
| I021_06_CLRNUMS_I2 | evet | `CLCARDREF` |
