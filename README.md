# Шаблон парсинга Pinduoduo, 1688, TikTok и YouTube без HTTP 429 и зарубежной карты (Python + n8n)

Готовый production-шаблон для российских разработчиков, селлеров Wildberries/Ozon, байеров из Китая и инженеров автоматизации `n8n` / `1C` / `amoCRM`.

- **Без HTTP 429 и ротации прокси-ферм**: единый JSON REST-шлюз с автоматическим `Retry-After` + локальным SQLite-кэшем (снижает расход API на 60–75%).
- **Без китайской SIM-карты и протухших cookie**: 15 синхронных методов **Pinduoduo**, **1688**, **AliExpress**, **TikTok**, **YouTube**, **Telegram**, **VK** и ещё 120+ платформ на одном ключе.
- **Без зарубежной банковской карты и корпоративного KYC**: `$0/мес` подписки, пополнение pay-as-you-go в USD (включая USDT), **ошибочные запросы не тарифицируются**.

> **Попробовать живой JSON за 5 секунд без регистрации** → [@SocialJsonBot в Telegram](https://t.me/SocialJsonBot?start=c2-gh-ru-tpl-b1)

## Проверенные тарифы (USD за 1 000 успешных запросов)

| Платформа / сценарий | Рабочие действия (`action`) | Тариф USD / 1K |
|---|---|---|
| **Pinduoduo (тренды и категории)** | `pinduoduo.trending`, `suggest`, `categories`, `channels` | `$3.00` |
| **Pinduoduo (поиск и карточка SKU)** | `pinduoduo.search`, `pinduoduo.product_detail` | `$5.56` |
| **Pinduoduo (субсидии и магазин)** | `pinduoduo.subsidy_check`, `pinduoduo.shop_info` | `$6.00` |
| **1688 (оптовые цены Китай)** | `alibaba1688.product_detail` / `alibaba1688.search` | `$2.44` / `$2.78` |
| **YouTube / TikTok / Douyin / LinkedIn субтитры** | `youtube.transcript`, `tiktok.transcript`, `douyin.transcript`, `linkedin.transcript` | `$0.56` |
| **Длинные видео без субтитров (ASR)** | Автоматический fallback по минутам | `$2.50 / 1 000 мин` |
| **AliExpress / Amazon / Google Maps отзывы** | `aliexpress.*`, `amazon.reviews`, `google_maps_reviews.*` | `$1.39` |

Бесплатные веб-инструменты без регистрации для быстрой проверки субтитров:
- [YouTube Transcript Extractor](https://everyinfra.com/en/free-tools/youtube-transcript?ref=c2-gh-ru-tpl-b1) · [TikTok Transcript Extractor](https://everyinfra.com/en/free-tools/tiktok-transcript?ref=c2-gh-ru-tpl-b1) · [Douyin Transcript Extractor](https://everyinfra.com/en/free-tools/douyin-transcript?ref=c2-gh-ru-tpl-b1)

## Состав шаблона

1. `anti_429_retry_client.py` — асинхронный клиент `httpx` с экспоненциальным backoff, обработкой `Retry-After` и 4-часовым SQLite-кэшем.
2. `sourcing_compare_pdd_1688.py` — скрипт сравнения цен закупки **Pinduoduo vs 1688** с пересчётом юаней (`CNY → RUB`) и расчётом себестоимости карго до Москвы/Южных Ворот в CSV.
3. `n8n_sourcing_workflow.json` — готовый импортируемый воркфлоу для self-hosted `n8n` (Schedule → HTTP Request → фильтр маржи → webhook 1C/Telegram).
4. `.env.example` & `requirements.txt` — запуск за 60 секунд.

## Быстрый старт

```bash
git clone https://github.com/odb-curator/ru-anti-429-sourcing-template.git
cd ru-anti-429-sourcing-template
pip install -r requirements.txt
cp .env.example .env
# Впишите EVERYINFRA_API_KEY в .env
python sourcing_compare_pdd_1688.py --keyword "mini thermal printer" --cny-rub 13.8
```

## Полезные ссылки (прямая документация)

- [Pinduoduo API (RU)](https://everyinfra.com/ru/pinduoduo-api?ref=c2-gh-ru-tpl-b1)
- [Документация 126 платформ (RU)](https://everyinfra.com/ru/docs?ref=c2-gh-ru-tpl-b1)
- [Прозрачный прайс в USD (RU)](https://everyinfra.com/ru/pricing?ref=c2-gh-ru-tpl-b1)
- [Живой тест JSON в Telegram: @SocialJsonBot](https://t.me/SocialJsonBot?start=c2-gh-ru-tpl-b1)

## Лицензия

MIT
