# Veri çıkarma kılavuzu (uzak makinede)

`run_extract.ps1` Logo Tiger 3 veritabanında **yalnızca SELECT** sorguları çalıştırır. Kurulum gerektirmez; Windows PowerShell 5.1 yeterlidir.

## Ne alır, ne almaz?

| Alır | Almaz |
|---|---|
| Tablo, kolon, tip ve index yapısı | Cari, malzeme ya da kullanıcı isimleri |
| Kod kolonlarının farklı değerleri (TRCODE=1, 2…) | Tutarlar ve fiyatlar |
| Kova halinde sayılar (`1-9`, `100K+`…) | Açıklamalar, notlar, kod metinleri |
| Kolon doluluk yüzdeleri | Sunucu adı ve kullanıcı bilgisi |

- Sorgular `READ UNCOMMITTED` ile çalışır, yani tabloları kilitlemez.
- Büyük veritabanlarında 2. ve 3. adımlar tabloları tarar. Bu yüzden mesai dışında çalıştırmanız önerilir.

## Adımlar

1. `run_extract.ps1` dosyasını uzak makineye kopyalayın.
2. PowerShell'i açıp script'in bulunduğu klasöre gidin.
3. **Önce hızlı test** yapın. Bu adım yalnızca şemayı alır ve birkaç saniye sürer:
   ```powershell
   powershell -ExecutionPolicy Bypass -File .\run_extract.ps1 -Server "SUNUCU\INSTANCE" -Database "VERITABANI" -Firm 1 -Period 1 -SchemaOnly
   ```
   SQL kullanıcısıyla bağlanacaksanız `-SqlUser "kullanici"` ekleyin. Parola güvenli bir pencereyle sorulur.
4. Test başarılıysa **tam çıkarımı** çalıştırın (`-SchemaOnly` olmadan):
   ```powershell
   powershell -ExecutionPolicy Bypass -File .\run_extract.ps1 -Server "SUNUCU\INSTANCE" -Database "VERITABANI" -Firm 1 -Period 1
   ```
5. Oluşan `out\` klasörünü bu bilgisayardaki `extract\raw\` klasörüne kopyalayın. İçinde şu dosyalar olmalı:
    - `01_schema.json`
    - `02a_enum_combos.json`
    - `02b_enum_auto.json`
    - `04_column_usage.json`

**Firma ve dönem seçimi:** En çok hareketin olduğu, güncel ve aktif firma/dönemi seçin. Böylece kod değerlerinin kapsamı en geniş olur.

**Dikkat:** `extract/raw/` klasörü `.gitignore` içindedir, yani hiçbir zaman GitHub'a gönderilmez.
