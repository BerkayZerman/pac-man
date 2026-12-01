# Proje Kuralları — Neon Kaçış (Pac-Man)

Bu klasörde çalışan ajanlar için kalıcı kurallar.

## Bağlamı oku

- Kod yazmadan önce `docs/spec.md` ve `docs/architecture.md` dosyalarını oku.
- Yeni bir faz uyguluyorsan `docs/roadmap.md` içindeki ilgili faz kartını da oku.
- Bilgiyi bir yere tekrar yazma: kurallar `spec.md`, kararlar `decisions.md`, mimari `architecture.md`, terimler `glossary.md`.

## Komutlar

- Kurulum: `python -m venv .venv`, ardından `.venv\Scripts\pip install -r requirements.txt`
- Çalıştırma: `.venv\Scripts\python main.py`
- `/phase N`: ilgili fazı bağlamdan uygula
- `/spec-check`: spec ile kodun uyumunu kontrol et

## Kod kuralları

- Python 3.15 ve `pygame-ce` kullan; kodda `import pygame` yazılır.
- Görsel ve sesler harici dosya olmadan kodla üretilir; `assets/` klasörü yoktur.
- Modül sınırları: `board` harita, `entities` oyuncu, `enemies` hayaletler, `audio` ses, `game` akış, `main` döngü.
- Değişken ve fonksiyon isimleri İngilizce; dokümantasyon Türkçedir.
- Yeni bir tasarım kararı verirsen `docs/decisions.md` dosyasına ADR olarak ekle.
- Harita değişikliklerinde tüm satırlar 21 karakter olmalı ve tüm bonlara ulaşılabilmelidir.

## Doğrulama

- Her kod değişikliğinden sonra oyunu çalıştırıp ilgili faz doğrulamasını yap.
- `/spec-check` komutu ve `spec-reviewer` ajanı engelleyici bulgu vermemelidir.
