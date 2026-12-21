![Open Data Benchmarks RU/FA/JA/KO Python Templates](https://raw.githubusercontent.com/odb-curator/scraping-captcha-tco-snippets/main/assets/covers_v1_light/c2_v1_odb_multilingual_banner_1280x640.jpg)

# Шаблон парсинга Pinduoduo, 1688, TikTok, YouTube и отзывов для ChatGPT for Marketing без HTTP 429 и зарубежной карты (Python + n8n)

Готовый production-шаблон для российских разработчиков, селлеров Wildberries/Ozon, байеров из Китая и команд маркетинговой аналитики `ChatGPT for Marketing` / `Claude` / `n8n` / `1C` / `amoCRM`.

- **Быстрый старт — получить API-ключ без подписки (`$0/мес`)** → **[everyinfra.com/app](https://everyinfra.com/app?ref=c2-gh-ru-tpl-b1)** (**138 платформ · 1 134 эндпоинта** · MCP: `https://api.everyinfra.com/mcp/all`)
- **Живой тест JSON за 5 секунд без регистрации** → **[@SocialJsonBot в Telegram](https://t.me/SocialJsonBot?start=c2-gh-ru-tpl-b1)**
- **Оплата в USD по факту (карта или USDT)**: без ежемесячных сгорающих пакетов, ошибочные синхронные вызовы — **`$0`**.

## Слой живых отзывов (VoC) для ChatGPT for Marketing

ChatGPT for Marketing не имеет прямого доступа к свежим отзывам покупателей на **Trustpilot, G2, App Store, Reddit и TikTok**. Подключите открытый скилл **[`marketing-voc-research`](https://github.com/everyinfra/everyinfra-agent-plugins/tree/main/marketing-voc-research)** и удалённый MCP-сервер `https://api.everyinfra.com/mcp/all`, чтобы автоматически сопоставлять жалобы клиентов конкурентов с их текущим лендингом и собирать доказательные брифы кампаний.

## Проверенные тарифы (USD за 1 000 успешных запросов)

| Платформа / сценарий | Рабочие действия (`action`) | Тариф USD / 1K |
|---|---|---|
| **Pinduoduo (тренды и категории)** | `pinduoduo.trending`, `suggest`, `categories`, `channels` | `$3.00` |
| **Pinduoduo (поиск, магазины, категории, отзывы)** | `pinduoduo.search` (`$5.56`), `shop_products`, `category_products`, `reviews` (`$16.67`) | по сетке каталога |
| **1688 (оптовые цены Китай)** | `alibaba1688.search` / `alibaba1688.product_detail` | `$2.78` / `$2.44` |
| **YouTube / TikTok / Douyin / LinkedIn субтитры** | `youtube.transcript`, `tiktok.transcript`, `douyin.transcript`, `linkedin.transcript` | `$0.56` |
| **Длинные видео без субтитров (ASR)** | Автоматический fallback по минутам | `$2.50 / 1 000 мин` |
| **Trustpilot / Google Maps / Amazon / AliExpress** | `trustpilot/reviews`, `google_maps_reviews`, `amazon/reviews`, `aliexpress` | `$1.39` |

Бесплатные веб-инструменты без регистрации для быстрой проверки субтитров:
- [YouTube Transcript Extractor](https://everyinfra.com/en/free-tools/youtube-transcript?ref=c2-gh-ru-tpl-b1) · [TikTok Transcript Extractor](https://everyinfra.com/en/free-tools/tiktok-transcript?ref=c2-gh-ru-tpl-b1) · [Douyin Transcript Extractor](https://everyinfra.com/en/free-tools/douyin-transcript?ref=c2-gh-ru-tpl-b1)

## Состав шаблона

1. `anti_429_retry_client.py` — клиент `httpx` с обработкой `Retry-After` и 4-часовым SQLite-кэшем (снижает расход API на 60–75%).
2. `sourcing_compare_pdd_1688.py` — сравнение выдачи **Pinduoduo (`pinduoduo.search`) vs 1688 (`alibaba1688.search`)** с пересчётом `CNY → RUB` и доставкой карго в CSV.
3. `n8n_sourcing_workflow.json` — готовый импортируемый воркфлоу для self-hosted `n8n`.

## Быстрый старт

```bash
git clone https://github.com/odb-curator/ru-anti-429-sourcing-template.git
cd ru-anti-429-sourcing-template
pip install -r requirements.txt
cp .env.example .env
# Получить ключ: https://everyinfra.com/app?ref=c2-gh-ru-tpl-b1
python sourcing_compare_pdd_1688.py --keyword "mini thermal printer" --cny-rub 13.8
```

## Прямые ссылки

- **[Получить API-ключ (/app)](https://everyinfra.com/app?ref=c2-gh-ru-tpl-b1)**
- [Скилл VoC для ChatGPT for Marketing (`marketing-voc-research`)](https://github.com/everyinfra/everyinfra-agent-plugins/tree/main/marketing-voc-research)
- [Pinduoduo API (RU)](https://everyinfra.com/ru/pinduoduo-api?ref=c2-gh-ru-tpl-b1) · [Документация 138 платформ](https://everyinfra.com/en/docs?ref=c2-gh-ru-tpl-b1) · [@SocialJsonBot](https://t.me/SocialJsonBot?start=c2-gh-ru-tpl-b1)

## Лицензия

MIT

## Firecrawl v1 `410 Gone` & SerpApi Fallback

Запустите `python3 firecrawl_410_fallback_ru.py` для мгновенной замены упавшего `/v1/scrape` или SerpApi на единый REST + MCP (`138` платформ / `1 134` эндпоинта, от `$0.69/1K`): [Получить ключ в /app](https://everyinfra.com/app?ref=c2-gh-ru-fc410-b1) · [Сравнение Firecrawl](https://everyinfra.com/ru/blog/apify-vs-firecrawl?ref=c2-gh-ru-fc410-b1)
