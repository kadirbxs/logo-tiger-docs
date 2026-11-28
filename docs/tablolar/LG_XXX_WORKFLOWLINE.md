---
hide:
  - navigation
---

# WORKFLOWLINE

<p class="lede">İş akış kartı satırları<span class="en">Workflow card lines</span></p>

<dl class="facts">
<div><dt>Tam ad</dt><dd>LG_XXX_WORKFLOWLINE</dd></div>
<div><dt>Kapsam</dt><dd>Firma</dd></div>
<div><dt>Alan</dt><dd>28</dd></div>
</dl>

## Alanlar

*Tipin sonundaki `?`, alanın boş (NULL) geçilebildiğini gösterir.*

| # | Alan | Açıklama |
|---:|---|---|
| 1 | `LOGICALREF`<span class="pk">PK</span><span class="ty">int</span> | Kayıt numarası (birincil anahtar)<span class="en">Record ID (primary key)</span> |
| 2 | `WFCARDREF`<span class="ty">int?</span> | İş akışı kartı referansı<span class="en">Workflow card reference</span> |
| 3 | `LINENR`<span class="ty">smallint?</span> | Satır numarası<span class="en">Line number</span> |
| 4 | `LEVEL_`<span class="ty">smallint?</span> | Seviye<span class="en">Level</span> |
| 5 | `USERNR`<span class="ty">smallint?</span> | Kullanıcı numarası<span class="en">User number</span> |
| 6 | `ROLEREF`<span class="ty">int?</span> | İş akışı rolü referansı<span class="en">Workflow role reference</span> |
| 7 | `INFORM`<span class="ty">smallint?</span> | Bilgilendirilecek<span class="en">Notify</span> |
| 8 | `TASKTIMEAMNT`<span class="ty">float?</span> | Görev süresi<span class="en">Task duration</span> |
| 9 | `TASKTIMEUNIT`<span class="ty">smallint?</span> | Zaman birimi<span class="en">Time unit</span> |
| 10 | `DELAYSTATUS`<span class="ty">smallint?</span> | Gecikme durumu<span class="en">Delay status</span> |
| 11 | `SENDWARN`<span class="ty">smallint?</span> | Uyar<span class="en">Warn</span> |
| 12 | `WARNTYPE`<span class="ty">smallint?</span> | Uyarı tipi<span class="en">Warning type</span> |
| 13 | `WARNUSERNR`<span class="ty">smallint?</span> | Uyarılacak kullanıcı numarası<span class="en">Number of the user to be warned</span> |
| 14 | `WARNROLEREF`<span class="ty">int?</span> | Uyarılacak rol referansı<span class="en">Reference of the role to be warned</span> |
| 15 | `CONDITION`<span class="ty">varchar(251)?</span> | Koşul<span class="en">Condition</span> |
| 16 | `TASKTYPE`<span class="ty">smallint?</span> | Görev tipi<span class="en">Task type</span> |
| 17 | `TASKDEF`<span class="ty">varchar(251)?</span> | Görev tanımı<span class="en">Task definition</span> |
| 18 | `PROCESSTYPE`<span class="ty">smallint?</span> | Hareket türü<span class="en">Transaction type</span> |
| 19 | `REMINDER`<span class="ty">smallint?</span> | Hatırlatıcı var<span class="en">Reminder enabled</span> |
| 20 | `BMAILTO`<span class="ty">varchar(251)?</span> |  |
| 21 | `BMAILCC`<span class="ty">varchar(251)?</span> |  |
| 22 | `BMAILBCC`<span class="ty">varchar(251)?</span> |  |
| 23 | `SMS`<span class="ty">smallint?</span> |  |
| 24 | `MSGTEMPREF`<span class="ty">int?</span> | Mesaj şablonu referansı<span class="en">Message template reference</span> |
| 25 | `EMAIL`<span class="ty">smallint?</span> |  |
| 26 | `IMPORTANCE`<span class="ty">smallint?</span> | Önem derecesi<span class="en">Importance</span> |
| 27 | `NOTIFICATION`<span class="ty">smallint?</span> |  |
| 28 | `MOBILE`<span class="ty">smallint?</span> |  |

## İlişkiler

| Alan | Hedef tablo | Hedef alan | Koşul |
|---|---|---|---|
| `WFCARDREF` | [WORKFLOWCARD](LG_XXX_WORKFLOWCARD.md) | `LOGICALREF` |  |
| `ROLEREF` | [WFLOWROLE](LG_XXX_WFLOWROLE.md) | `LOGICALREF` |  |
| `WARNROLEREF` | [WFLOWROLE](LG_XXX_WFLOWROLE.md) | `LOGICALREF` |  |

## Indexler

| Ad | Benzersiz | Anahtar sütunlar |
|---|---|---|
| I021_WORKFLOWLINE_I1 | evet | `LOGICALREF` |
