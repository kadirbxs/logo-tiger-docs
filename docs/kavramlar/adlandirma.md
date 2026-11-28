# Tablo Adlandırma

| Ön ek | Kapsam | Örnek | Açıklama |
|---|---|---|---|
| `L_` | Sistem | `L_CAPIFIRM` | Tüm firmalar için ortak sistem tabloları: firma ve dönem tanımları, kullanıcılar, parametreler. |
| `LG_XXX_` | Firma | `LG_XXX_ITEMS`, `LG_XXX_CLCARD` | Kart tabloları. `XXX` üç haneli firma numarasıdır. Kartlar dönemden bağımsızdır. |
| `LG_XXX_YY_` | Dönem | `LG_XXX_YY_STFICHE`, `LG_XXX_YY_STLINE` | Hareket ve fiş tabloları. `YY` iki haneli dönem numarasıdır. Her dönem kendi tablo setine sahiptir. |
| `LV_XXX_` / `LV_XXX_YY_` | Görünüm | — | Logo'nun oluşturduğu view'lar. |

## Başlık ve satır yapısı

Fişler bir **başlık** tablosu ve bir **satır** tablosundan oluşur. Örnekler:

- `STFICHE` (malzeme fişi başlığı) → `STLINE` (malzeme hareketleri)
- `CLFICHE` → `CLFLINE`
- `EMFICHE` → `EMFLINE`
- `BNFICHE` → `BNFLINE`

## LOGICALREF ve `*REF` alanları

- Her tablonun birincil anahtarı `LOGICALREF` alanıdır (int).
- Adı `REF` ile biten alanlar genellikle başka bir tablonun `LOGICALREF` alanına işaret eder. Örneğin `STLINE.STOCKREF` → `ITEMS.LOGICALREF`.
- Bu ilişkilerin hiçbiri SQL Server'da foreign key olarak tanımlı değildir. Tablo sayfalarındaki **İlişkiler** bölümü hedefleri gösterir.
