# Oyun Spesifikasyonu — Neon Kaçış

Bu dosya oyunun **tek doğruluk kaynağıdır**. Kurallar burada tanımlanır; kod yorumlarında tekrar edilmez.

## Amaç

Oyuncu, neon uzay temalı 21×21 labirentteki tüm bonları yemelidir. Dört düşmandan kaçmalı, güç bonlarıyla onları kovalamalı, anahtarları toplayıp kapıları açmalıdır.

## Harita sembolleri

| Sembol | Anlamı |
| --- | --- |
| `#` | Duvar (geçilemez) |
| `.` | Bon (10 puan) |
| `O` | Güç bonu (50 puan) |
| `K` | Anahtar (100 puan) |
| `D` | Kapı (3 anahtar toplanınca açılır) |
| `P` | Oyuncu başlangıcı |
| `1`–`4` | Düşman başlangıçları (sırasıyla kırmızı, pembe, mavi, turuncu) |

Başlangıç işaretleri oyun sırasında `.` olarak okunur. Haritanın her satırı 21 karakterdir ve tüm bonlara oyuncu spawn noktasından ulaşılabilir.

## Skor tablosu

| Olay | Puan |
| --- | --- |
| Bon | 10 |
| Güç bonu | 50 |
| Anahtar | 100 |
| Korkmuş düşman yeme | 200 × 2^(sıradaki zincir), en fazla 1600 |
| Seviye tamamlama | 1000 × seviye |

## Can ve seviye

- Oyuncu 3 canla başlar.
- Düşmana çarpınca 1 can kaybedilir; seviye içindeki konumlar sıfırlanır, skor korunur.
- Tüm bonlar yenince seviye tamamlanır, bir sonraki seviyede hız artar, güç bonu süresi kısalır.
- Canlar bitince oyun biter; `Enter` ile yeniden başlanır.

## Düşmanlar

| Düşman | Hedef davranışı |
| --- | --- |
| Kırmızı | Oyuncunun bulunduğu kareye doğrudan gider |
| Pembe | Oyuncunun 4 kare ilerisindeki tahmini konuma pusu kurar |
| Mavi | Kırmızının konumuna göre oyuncunun simetrik karşılığını hedefler; bu nedenle öngörülemeyen, kaotik bir rota izler |
| Turuncu | Oyuncu uzaktaysa kovalar, yakınsa köşesine dolanır |

Kural: kare merkezinde yön seçilir; mümkünse geri dönüş yapılmaz. Güç bonu aktifken evde veya çıkışta olanlar dâhil tüm düşmanlar mavi/beyaz flaş verir, rastgele yön seçer ve yenebilir. Yenilen düşman "eaten" modunda hayalet evine döner, oradan tekrar çıkar.

## Kapı / anahtar mekaniği

- Haritada 3 anahtar ve 2 kapı vardır.
- 3 anahtar toplanınca kapılar açılır; üst ve alt geçitler birleşir.
- Kapılar açılmadan önce duvar gibi davranır.
- Anahtarlar seviye tamamlamak için zorunlu değildir; kapılar bonus kısayol sağlar.

## Kontroller

- `Ok tuşları` / `WASD`: yön
- `P` / `Esc`: duraklat
- `Enter`: başla / sonraki seviye / yeniden dene (menüde `Space`, duraklat ekranında `Enter` de aynı işlevi görür)
- `Q`: çıkış

## Ekranlar

1. Menü
2. Oyun
3. Duraklatıldı
4. Seviye tamamlandı
5. Oyun bitti

## Görsel ve ses

- Arka plan: koyu uzay + yıldız alanı; duvarlar neon mavi çerçeveli.
- Oyuncu: animasyonlu ağız açan sarı daire.
- Düşmanlar: renkli gövde + gözler; korkmuş modda mavi/beyaz flaş, yenilmiş modda sadece gözler.
- Sesler: `struct` ile bellek içinde üretilen 16-bit mono PCM kısa tonlar; harici dosya yok.

## Kabul kriterleri

- Spesifikasyondaki tüm skor değerleri ve tuşlar kodla birebir örtüşür.
- 3 seviye boyunca hatasız oynanabilir.
- `/spec-check` ve `spec-reviewer` engelleyici bulgu vermez.
