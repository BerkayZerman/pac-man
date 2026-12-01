# Mimari Karar Kayıtları (ADR)

## ADR-001 — `pygame-ce` kullanımı

- **Durum:** Kabul edildi
- **Bağlam:** Sistemde Python 3.15.2 kurulu; standart `pygame` bu sürümde kurulamadı.
- **Karar:** `requirements.txt` içinde `pygame-ce` kullanıldı. Kod yine `import pygame` ile yazıldı.
- **Sonuç:** Yeni Python sürümleriyle uyumlu, API açısından pygame ile aynı deneyim.

## ADR-002 — Harici varlık yok

- **Durum:** Kabul edildi
- **Bağlam:** Kullanıcı görsellerin ve seslerin kodla üretilmesini istedi.
- **Karar:** Tüm çizimler `pygame.draw`, tüm sesler bellek içinde üretilen PCM verisiyle yapıldı.
- **Sonuç:** Kurulumda ek indirme yok; proje tek başına çalışır.

## ADR-003 — Izgara tabanlı hareket

- **Durum:** Kabul edildi
- **Bağlam:** Klasik Pac-Man hissi ve güvenilir çarpışma gerekiyordu.
- **Karar:** Varlıklar piksel cinsinden ilerler ama yön değişimi yalnızca kare merkezinde yapılır.
- **Sonuç:** Köşe kestirme olmaz; hayalet AI'ı aynı karar noktasında çalışır.

## ADR-004 — Kapı sayısı ve anahtar eşiği

- **Durum:** Kabul edildi
- **Bağlam:** Klasik mekaniğe ek bir bulmaca istenildi.
- **Karar:** Haritada 3 anahtar, 2 kapı; eşik 3 anahtar olarak seçildi. Kapılar üst ve alt geçitleri açar.
- **Sonuç:** Oyunun normal akışı kapılara bağımlı değil; kapılar bonus kısayol sağlar.

## ADR-005 — Bağlam mühendisliği paketi

- **Durum:** Kabul edildi
- **Bağlam:** Ajanın sohbete bağımlı kalmadan tutarlı kod üretmesi hedeflendi.
- **Karar:** Kısa `AGENTS.md`, tek kaynak `spec.md`, mimari/ADR/roadmap/glossary dosyaları, `instructions` ile otomatik yükleme ve özel komut/ajan eklendi.
- **Sonuç:** Her faz aynı bağlamla başlar; uyum `/spec-check` ve reviewer ile doğrulanır.
