# Neon Kaçış — Python Pac-Man

Neon uzay temalı, kapı/anahtar mekanikli, dört farklı yapay zekâlı düşmanı olan özgün bir Pac-Man oyunu. Tüm görseller ve sesler kodla üretilir; harici dosya gerekmez.

## Kurulum

```powershell
python -m venv .venv
.venv\Scripts\pip install -r requirements.txt
```

## Çalıştırma

```powershell
.venv\Scripts\python main.py
```

## Kontroller

| Tuş | İşlev |
| --- | --- |
| Ok tuşları / WASD | Yön değiştir |
| `P` veya `Esc` | Duraklat / devam et |
| `Enter` | Başla, sonraki seviye, yeniden dene |
| `Q` | Oyundan çık |

## Oyun kuralları

- 21×21 labirentteki tüm bonları ye. Dört güç bonu düşmanları geçici olarak korkutur.
- Korkmuş düşmanları yiyerek puan zinciri (combo) yap: 200, 400, 800, 1600.
- Üç anahtar topla; üst ve alt geçitlerdeki iki kapı açılır ve yeni yollar oluşur.
- Dört düşmanın farklı davranışı vardır: kovalayan, pusu kuran, kaotik ve dolanan.
- Seviye ilerledikçe hız artar, güç bonu süresi kısalır. Üç canın tükenince oyun biter.

## Bağlam mühendisliği

Proje, ajanların sohbet bağımlı olmadan çalışabilmesi için katmanlı bir bağlam paketi içerir:

- `AGENTS.md` — kısa proje kuralları
- `docs/spec.md` — oyunun tek doğruluk kaynağı
- `docs/architecture.md` — modül sınırları ve hareket modeli
- `docs/decisions.md` — tasarım kararları (ADR)
- `docs/roadmap.md` — faz kartları ve doğrulama kriterleri
- `docs/glossary.md` — terimler sözlüğü
- `opencode.jsonc` — bağlam dosyalarını otomatik yükler
- `.opencode/commands/` — `/phase` ve `/spec-check` komutları
- `.opencode/agents/spec-reviewer.md` — salt okunur uyum denetçisi

İş akışı: spesi oku → faz kartını uygula → `/spec-check` → oyunu çalıştır → roadmap'i işaretle.

## Dosya yapısı

```text
constants.py   Renkler, boyutlar, hızlar, skorlar
board.py       Harita, çizim, bon/anahtar/kapı mantığı
entities.py    Oyuncu ve ızgara hareketi
enemies.py     Dört düşmanın yapay zekâsı
audio.py       Kodla üretilen ses efektleri
game.py        Oyun durumu, ekranlar, çarpışmalar
main.py        Pygame döngüsü
```
