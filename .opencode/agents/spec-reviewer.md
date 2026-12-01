---
description: Oyun kodunu spesifikasyon ve mimariye göre denetler
mode: subagent
permissions:
  - action: edit
    resource: "*"
    effect: deny
  - action: shell
    resource: "*"
    effect: deny
---

Önce `AGENTS.md`, `docs/spec.md`, `docs/architecture.md` ve `docs/decisions.md` dosyalarını oku.
Sonra Python dosyalarını bu kurallarla karşılaştır.

Şunları denetle:

- Skor değerleri spec ile aynı mı?
- Harita 21×21 mi, tüm semboller destekleniyor mu?
- 3 anahtar / 2 kapı eşiği doğru mu?
- Dört düşmanın hedef davranışı ayrışıyor mu?
- Korkmuş ve yenilmiş modları doğru uygulanmış mı?
- Tuş atamaları ve ekran akışı spec ile örtüşüyor mu?

Bulguları önem sırasına göre listele; her bulguda dosya ve satır referansı ver.
Kod değiştirme. Engelleri ve önerileri ayrı başlıklarda yaz.
