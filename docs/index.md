---
hide:
  - navigation
  - toc
---

<div class="form-sheet" markdown>

# Logo Tiger 3 veritabanı rehberi

<p class="lede">Logo Tiger 3'ün SQL Server veritabanındaki tablolar, alanlar ve fiş türü kodları. Rapor yazarken, entegrasyon kurarken ya da bir kaydın nereden geldiğini ararken açık tutun.</p>

<div class="doors">
<a href="fis-turleri/"><strong>Fiş türleri</strong><span>Bütün TRCODE, IOCODE, SIGN ve MODULENR kodları tek sayfada</span></a>
<a href="tablolar/"><strong>Tablolar</strong><span>Her tablonun alanları, tipleri, ilişkileri ve indexleri</span></a>
<a href="kavramlar/adlandirma/"><strong>Tablo adlandırma</strong><span>L_, LG_XXX_ ve LG_XXX_YY_ önekleri ne anlama gelir</span></a>
</div>

</div>

## Nasıl okunur

- **Tablo adları** firma ve dönem numarası olmadan yazılır: `LG_XXX_YY_STLINE` adında `XXX` üç haneli firma, `YY` iki haneli dönem numarasıdır (firma 1, dönem 1 için `001` ve `01`).
- **Fiş türü kodları** (TRCODE) her modülde ayrı numaralanır. Aynı 8 kodu irsaliyede toptan satış irsaliyesi, faturada toptan satış faturası demektir; cari hesap hareketinde ise aynı fatura 38 olarak görünür. Karşılıkların hepsi [Fiş türleri](fis-turleri.md) sayfasındaki belge zinciri tablosunda.
- **İlişkiler** veritabanında yabancı anahtar olarak tanımlı değildir. `...REF` ile biten alanlar, hedef tablonun `LOGICALREF` alanını gösterir.
