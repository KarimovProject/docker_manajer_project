# 🤖 Sentinel Docker Control: Full-Stack Infrastructure Hub

**Sentinel Docker Control** — bu Docker infratuzilmasini masofadan turib boshqarish, monitoring qilish va tizimni kritik yuklamalarda sinash (stress-test) uchun yaratilgan kompleks DevOps loyihasidir. Loyiha **Django REST Framework** bazasida qurilgan bo'lib, **Telegram Bot** orqali kompyuteringiz yoki serveringiz resurslarini to'liq nazorat qilish imkonini beradi.

[Image of microservices architecture with docker containers, load balancer, and monitoring tools]

---

## ✨ Asosiy Imkoniyatlar

* 📦 **Konteynerlar Boshqaruvi**: Ishlayotgan Docker konteynerlari ro'yxatini real vaqtda olish, yangi test konteynerlarini yaratish va barchasini bir tugma bilan to'xtatish.
* 🔥 **CPU Stress Test**: Tizim barqarorligini tekshirish uchun **Intel Core Ultra 7** protsessorining 16 ta yadrosini 100% yuklama bilan ishlatuvchi avtomatlashtirilgan modul.
* 📈 **Tizim Monitoringi**: Protsessor (CPU) va tezkor xotira (RAM) iste'molini bot orqali istalgan joydan turib kuzatish.
* 🔄 **Smart UX**: Telegram bot ichida "Orqaga" (Back) tugmalari bilan ta'minlangan qulay va intuitiv navigatsiya tizimi.
* 🛠 **Scalable Architecture**: Kelajakda mikroservislar va murakkabroq monitoring vositalari (Prometheus/Grafana) bilan kengaytirish imkoniyati.

---

## 🛠 Texnologiyalar Steki

| Qatlam | Texnologiya |
| :--- | :--- |
| **Backend API** | Python 3.11+, Django 6.0+, DRF |
| **Orchestration** | Docker, Docker SDK for Python |
| **Monitoring** | psutil, alexeiled/stress-ng |
| **Interface** | Telegram Bot API (python-telegram-bot) |
| **OS** | Arch Linux / Windows (Docker Desktop) |

---

## 🚀 O'rnatish va Ishga tushirish

#### docker_manajer_project
