# Mimari

## Modüller

| Dosya | Sorumluluk |
| --- | --- |
| `constants.py` | Renkler, tile boyutu, hızlar, skor sabitleri, yön vektörleri |
| `board.py` | Harita verisi, geçilebilirlik, bon tüketimi, kapı durumu, çizim |
| `entities.py` | `GridEntity` ve `Pacman` — ızgara tabanlı hareket ve ağız animasyonu |
| `enemies.py` | `Ghost` — dört kişilik AI, korkmuş/eaten/house/leaving durumları |
| `audio.py` | Bellekte WAV üretimi ve efekt sözlüğü |
| `game.py` | Oyun durum makinesi, skor, can, çarpışma, HUD, ekranlar |
| `main.py` | Pygame başlatma, sabit döngü, olay aktarımı |

Bağımlılık yönü tek yönlüdür: `main → game → entities/enemies → board → constants`. `board` başka oyun modülüne bağımlı değildir.

## Koordinat sistemi

- Izgara 21×21, her kare 32 piksel; oyun alanı 672×672.
- HUD üstte 64 piksel; pencere 672×736.
- Varlıkların `x`, `y` konumu piksel cinsindendir ve kare merkezini gösterir.
- Kare indeksi `(col, row) = (int(x / TILE), int(y / TILE))`.

## Hareket modeli

1. Oyuncu tuşu veya AI, `desired` yönünü yazar.
2. Varlık kare merkezine yaklaşınca konum tam merkeze sabitlenir.
3. Merkezde `desired` geçilebilirsa `direction` değişir; değilse mevcut yön korunur.
4. Bir sonraki adımda hedef kare duvarsa hareket durur; aksi hâlde `hız × dt` kadar ilerlenir.
5. Böylece köşe kestirme olmaz, dönüşler yalnızca merkezde gerçekleşir.

Bu akış `entities.py` içindeki `GridEntity.update()` fonksiyonunda uygulanır; hayaletler aynı fonksiyonu `direction` seçimi için kullanır.

## Hayalet AI karar noktası

- Yön seçimi yalnızca kare merkezinde yapılır.
- Aday yönler: geçilebilir kareler; geri dönüş yönü, başka seçenek varsa elenir.
- `frightened`: adaylar arasından rastgele seçim.
- `chase`: hedef kareye öklid uzaklığı en küçük olan aday.
- `eaten`: hedef hayalet evi `(10, 10)`, ulaşınca `leaving` durumuna geçer.
- `leaving`: hedef çıkış `(10, 8)`, ulaşınca aktif moda (`chase` veya `frightened`) döner.
- `house`: başlangıç gecikmesi boyunca evde yukarı-aşağı salınır.
- Güç bonu aktifken `house` ve `leaving` durumları da `frightened` moduna geçer; hedef korunur, hız ve çizim korkmuş olur.

## Veri akışı

```text
main.loop
  → game.handle_events()   (tuşlar → oyuncu.desired, durum değişimi)
  → game.update(dt)        (varlıklar, bonlar, çarpışma, power süresi)
      → board.consume()    (bon/anahtar olayı)
      → board.open_doors() (3 anahtar)
  → game.draw()            (board → varlıklar → HUD → ekran katmanları)
```

## Çarpışma

- Oyuncu ile hayalet arasındaki mesafe `TILE × 0.7` değerinden küçükse çarpışma.
- `frightened` → puan zinciri, hayalet `eaten` olur.
- `eaten` → yok sayılır.
- Diğer durumlar → can kaybı.

## Ses

`audio.py`, `struct` ile 16-bit mono PCM bayt dizisi üretir; `pygame.mixer` 44100 Hz, -16, mono olarak başlatılır. `Sound(buffer=...)` doğrudan bu baytları kullanır.

## Genişletme notu

Yeni bir özellik eklenirse önce `docs/spec.md` güncellenir, karar `docs/decisions.md` yazılır, ardından kod değiştirilir. Mimariyi değiştiren kararlar bu dosyaya işlenir.
