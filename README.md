# Tarih Arenası

Tarihin büyük isimleriyle oynanan, Türkçe seslendirmeli, arkadaşla çevrimiçi düello yapılabilen birleştirmeli kart savaşı.

`index.html` dosyasını tarayıcıda aç. Kurulum gerektirmez, telefonda da çalışır.

## Oynanış
- **Çağır:** Akçe harca, destendeki 5 kahramandan biri rastgele sahana iner. Her iki çağrıda bir fiyat 1 artar.
- **Birleştir:** Bir kahramanı sürükleyip aynı isim ve yıldızdaki eşinin üstüne bırak; yıldızı artar (en fazla 5★), yeteneği güçlenir.
- **Güçlendir:** Alttaki kahraman düğmeleriyle o kahramanın tüm kopyalarını maç boyunca güçlendir.
- **Fraksiyonlar:** Komutanlar, Bilginler, Ustalar, Bilgeler. Aynı fraksiyondan 2 ya da 3 farklı kahraman sahadaysa bonus açılır.
- Kahramanlar kendi sütunundaki en öndeki düşmana vurur; sütun boşsa kaleye. 3 dakika, son dakikada akçe iki kat.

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
