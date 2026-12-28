# Миграция с Qovia XHS HTTP 410 и пайплайн комментариев Xiaohongshu (RedNote) для селлеров WB / Ozon (2026)

> **Актуальный каталог (2026-12-28)**: `179` платформ / `1 833` метода (`Data APIs 159/1 764 + SEO / GEO 20/69`) + `17` инструментов AI Search · Единый REST-шлюз `POST https://api.everyinfra.com/api/v1/social` · **Failed synchronous calls are not charged** (сбойные синхронные запросы не тарифицируются).

## Почему Qovia XHS отдаёт `HTTP 410` и как переехать за 5 минут

После очередного обновления подписи `x-s` на стороне Xiaohongshu сторонние обёртки (включая Qovia XHS) начали массово возвращать `410 Gone`. Для товарной аналитики WB/Ozon и поиска трендов в Китае достаточно трёх стабильных синхронных методов:

| Метод | Назначение | Режим | Цена (USD / 1 000 вызовов) |
|---|---|---|---|
| `xiaohongshu.search` | Поиск заметок по ключевым словам ниши | `sync` | **$5.56 / 1K** |
| `xiaohongshu.note` | Карточка заметки (текст, фото/видео, метрики) | `sync` | **$5.56 / 1K** |
| `xiaohongshu.comments` | Комментарии (дефолтная сортировка, возражения покупателей) | `sync` | **$5.56 / 1K** |
| `alibaba1688.search` | Поиск оптовой цены на фабриках 1688 | `sync` | **$2.78 / 1K** |
| `douyin.transcript` | Субтитры вирусных роликов Douyin | `sync` | **$0.56 / 1K** |

## Готовый Python-скрипт (`xhs_note_search_comments_sync.py`)

Авторизация по Bearer-ключу описана в [everyinfra.com/auth.md](https://everyinfra.com/auth.md):

```python
import os, httpx

API_KEY = os.environ["EVERYINFRA_API_KEY"]
SOCIAL_URL = "https://api.everyinfra.com/api/v1/social"

def call_xhs(action: str, params: dict) -> dict:
    r = httpx.post(
        SOCIAL_URL,
        headers={"Authorization": f"Bearer {API_KEY}", "Content-Type": "application/json"},
        json={"platform": "xiaohongshu", "action": action, "params": params},
        timeout=30.0,
    )
    r.raise_for_status()
    return r.json()

# 1. Поиск трендовых заметок -> 2. Карточка -> 3. Комментарии (сортировка по умолчанию)
search_res = call_xhs("search", {"keyword": "露营装备", "page": 1})
print("search keys:", list(search_res.keys())[:5])
```

## Полезные ссылки (без подписки, баланс в USD не сгорает)

- **Документация Xiaohongshu API (RU)**: https://everyinfra.com/ru/xiaohongshu-api?ref=c2-xhs-ru-comments-b2
- **Prepaid-ключ от $10 без регистрации (карты РФ / USDT без KYC)**: https://everyinfra.com/ru/prepaid?ref=c2-xhs-ru-comments-b2
- **Полный прайс 179 платформ (USD)**: https://everyinfra.com/ru/pricing?ref=c2-xhs-ru-comments-b2
- **Веб-версия гайда (GitHub Pages)**: https://odb-curator.github.io/scraping-captcha-tco-snippets/xhs-qovia-410-migration-ru-2026.html
- **Живой тест JSON в Telegram**: https://t.me/SocialJsonBot?start=c2-xhs-ru-comments-b2
