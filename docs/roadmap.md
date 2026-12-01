# Yol Haritası — Faz Kartları

Her kart şu sırayla uygulanır: **bağlamı oku → çıktıyı üret → doğrula → kartı işaretle**.

## [x] Faz 0 — Bağlam iskeleti

- **Bağlam:** Kullanıcı tercihleri (pygame, özgün tasarım, kodla çizim, tam bağlam paketi, Türkçe doküman)
- **Çıktı:** `AGENTS.md`, `opencode.jsonc`, `docs/*`, `.opencode/commands/*`, `.opencode/agents/*`
- **Doğrulama:** `/spec-check` komutu ve reviewer ajanı mevcut
- **Kriter:** Ajan kod yazmadan önce spec ve mimariyi otomatik okuyor

## [x] Faz 1 — Ortam

- **Bağlam:** ADR-001
- **Çıktı:** `requirements.txt`, sanal ortam, `pygame-ce` kurulumu
- **Doğrulama:** `python -c "import pygame; print(pygame.version.ver)"`
- **Kriter:** Import hatasız, sürüm yazdırılıyor

## [x] Faz 2 — Harita ve çizim

- **Bağlam:** `spec.md` harita sembolleri, ADR-004
- **Çıktı:** `constants.py`, `board.py`
- **Doğrulama:** 21 satır × 21 karakter; tüm bonlara ulaşılabilir
- **Kriter:** Pencerede neon labirent, bonlar, anahtarlar ve kapılar görünüyor

## [x] Faz 3 — Oyuncu hareketi

- **Bağlam:** `architecture.md` hareket modeli
- **Çıktı:** `entities.py`
- **Doğrulama:** Ok/WASD ile yön, duvarlarda durma, merkezde dönüş
- **Kriter:** Köşe kestirme yok, kontrol pürüzsüz

## [x] Faz 4 — Bon, anahtar, kapı, skor

- **Bağlam:** `spec.md` skor tablosu, ADR-004
- **Çıktı:** `game.py` içinde tüketim ve skor akışı
- **Doğrulama:** 10/50/100 puan artışları; 3 anahtarda kapı açılışı
- **Kriter:** Skor doğru, kapılar geçilebilir

## [x] Faz 5 — Düşmanlar ve AI

- **Bağlam:** `spec.md` düşman tablosu, `architecture.md` AI bölümü
- **Çıktı:** `enemies.py`
- **Doğrulama:** Dört farklı hedef davranışı, korkmuş ve eaten modları
- **Kriter:** Düşmanlar sıkışmadan geziniyor, yenebiliyor ve eve dönüyor

## [x] Faz 6 — Oyun akışı ve ekranlar

- **Bağlam:** `spec.md` ekranlar ve can kuralları
- **Çıktı:** `game.py`, `main.py`
- **Doğrulama:** Menü → oyun → duraklat → seviye/game over → yeniden başla
- **Kriter:** Baştan sona oynanabilir döngü

## [x] Faz 7 — Ses ve son doğrulama

- **Bağlam:** `spec.md` görsel/ses bölümü, ADR-002
- **Çıktı:** `audio.py`, ince ayarlar
- **Doğrulama:** Tüm efektler çalıyor, `/spec-check` temiz
- **Kriter:** 3 seviye hatasız, reviewer engelleyici bulgu yok
