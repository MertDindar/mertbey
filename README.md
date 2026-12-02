# Tarih Arenası

Tarihin büyük isimleriyle oynanan, Türkçe seslendirmeli, 3D arenada oynanan, arkadaşla çevrimiçi düello yapılabilen, tur tabanlı birleştirmeli kart savaşı (Three.js).

`index.html` dosyasını tarayıcıda aç. Kurulum gerektirmez, telefonda da çalışır.

## Oynanış
- **Hazırlık turu:** 3 altınla "Çağır": destendeki 5 kahramandan biri rastgele kareye iner. Kahramanları sürükleyip yerleştir.
- **Birleştir:** Aynı kahraman ve yıldızdaki ikisini üst üste bırak; yıldız artar (en fazla 5★).
- **Güçlendirme alanı:** Her kahramanın alan şekli var (sıra, sütun, artı, çapraz, çevre); birleştirince alandaki dostlar kalıcı güç kazanır.
- **Hazine sandıkları:** Alan sandığa değerse sayısı düşer; 0 olunca 5 altın verir.
- **Sat:** Kahramanı alttaki satış alanına sürükle.
- **Savaş turu:** Ordular yürür ve çarpışır, yetenekler enerjiyle çalışır. Turu kaybeden 1 can kaybeder; 5 canı biten kaybeder.
- **Fraksiyonlar:** Komutanlar, Bilginler, Ustalar, Bilgeler; aynı fraksiyondan 2-3 farklı kahraman bonus açar.

## 3D modeller
Karakterler şimdilik kodla çizilmiş oyuncak figürlerdir. `MODEL_URLS` içine GLB adresleri eklenirse (ör. TripoSR ile üretilmiş) o karakterler otomatik olarak bu modellerle değiştirilir.

## Çok oyunculu
Claude Artifact olarak açıldığında "Arkadaşınla Düello" ile oda kurulur, 4 haneli kodla katılınır. Oda sahibi oyunu yönetir, rakip hamlelerini gönderir; sonradan gelenler izleyici olur. Bu mod yalnızca Claude hesabıyla giriş yapmış, artifact'ın paylaşıldığı kişilerde çalışır; `index.html` tek başına açıldığında yalnızca bilgisayara karşı oynanır.

## Kahramanlar
| Kahraman | Rol | Yetenek |
|---|---|---|
| Atatürk | Komutan | Aynı sıraya +%30 saldırı, sahaya inince ordu +%25 |
| Nikola Tesla | Zincir | Yıldırım 2 düşmana sıçrar |
| Albert Einstein | Yavaşlatıcı | Hedefin zamanını büker |
| Hz. Süleyman | Koruyucu | 7 sn'de bir tüm orduyu iyileştirir, kalkan verir (yüzü çizilmez, yüzükle temsil edilir; replikleri anlatıcı söyler) |
| Fatih Sultan Mehmet | Kuşatma | Kaleye 2.2 kat hasar |
| Mimar Sinan | Kale | %35 hasar emer, yanlarına kalkan örer |
| Piri Reis | Topçu | Yan sütunlara da vurur |
| İbn-i Sina | Şifacı | En yaralı müttefiki iyileştirir |
| Marie Curie | Zehir | Üst üste binen radyasyon hasarı |
| Nasreddin Hoca | Şans | %22 ihtimalle 3 kat vuruş |
| Hezarfen Ahmet Çelebi | Uçan | Her zaman doğrudan kaleye vurur |
| Cahit Arf | Büyüyen | Her vuruşta saldırısı artar |

## Sesler
Replikler tarayıcının Web Speech API'siyle **tr-TR** dilinde okunur. Cihazda Türkçe ses paketi yoksa replikler ekranda yazı olarak çıkar.
Ses efektleri Web Audio ile kodda üretilir, dış dosya yoktur.

`tarih-arenasi.html`, Claude Artifact olarak yayınlanan kaynak dosyadır. `index.html` de aynı oyundur, tam HTML belgesi olarak sarılmıştır.

## Emeği geçenler
- Karakter gövdesi, kıyafet parçaları ve animasyonlar: [KayKit](https://kaylousberg.com) (Kay Lousberg) ve [NoLimitNexus/game-models](https://github.com/NoLimitNexus/game-models), CC0. `kit.json` bu dosyaların seçilmiş ve küçültülmüş halini içerir; `index.html` ile aynı klasörde durmalıdır.
- Atatürk, Einstein, Tesla, Curie ve Fatih'in başları, Wikimedia Commons'taki kamu malı portrelerden TripoSR (Stability AI ve Tripo AI, MIT lisansı) ile üretildi. Kaynaklar: `Ataturk1930s.jpg`, `Albert Einstein Head.jpg`, `Tesla circa 1890.jpeg`, `Marie Curie c1920.jpg`, `Portrait of Mehmed II by Gentile Bellini (Cropped).png`.
