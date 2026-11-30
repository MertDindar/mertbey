# Tarih Arenası

Tarihin büyük isimleriyle oynanan, Türkçe seslendirmeli, gerçek zamanlı birleştirmeli kart savaşı.

`index.html` dosyasını tarayıcıda aç. Kurulum gerektirmez, telefonda da çalışır.

## Oynanış
- Alttan kart seç, kendi sahandaki boş kareye koy. Kartlar **akçe** harcar, akçe zamanla dolar.
- Aynı kahramandan aynı yıldızda iki tane varsa birine, sonra diğerine dokun: birleşir, yıldızı artar (en fazla 5★).
- Kahramanlar kendi sütunlarındaki en öndeki düşmana vurur; sütun boşsa kaleye vurur.
- 3 dakika. Son 60 saniyede akçe iki kat hızlı dolar. Kalesi önce yıkılan kaybeder.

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
