![Open Data Benchmarks RU/FA/JA/KO Python Templates](https://raw.githubusercontent.com/odb-curator/scraping-captcha-tco-snippets/main/assets/covers_v1_light/c2_v1_odb_multilingual_banner_1280x640.jpg)

# Шаблон парсинга Pinduoduo, 1688 (`alibaba1688`), TikTok, YouTube и отзывов без HTTP 429 и зарубежной карты (Python + n8n)

Готовый production-шаблон для российских разработчиков, селлеров Wildberries/Ozon, байеров из Китая и команд маркетинговой аналитики (`Claude` / `ChatGPT` / `n8n` / `1C` / `amoCRM`).

- **⚡ Без регистрации — оплатите `$10` и получите API-ключ за секунды** → **[everyinfra.com/ru/prepaid](https://everyinfra.com/ru/prepaid?ref=c2-pf-gh-ru)** (поддержка российских карт и криптовалюты USDT напрямую без зарубежной карты и KYC · инструкция: [everyinfra.com/auth.md](https://everyinfra.com/auth.md))
- **Быстрый старт — получить API-ключ без подписки (`$0/мес`)** → **[everyinfra.com/ru/prepaid](https://everyinfra.com/ru/prepaid?ref=c2-gh-ru-tpl-b1)** (**184 платформ · 1 595 эндпоинтов · 11 категорий (включая `Jobs & hiring` и `Business & government`) · 17 AI-инструментов поиска (`/api/v1/search`) и 69 эндпоинтов SEO / GEO (`/market/search-seo`)** · MCP: `https://api.everyinfra.com/mcp/all`)
- **Гайд по получению ключа и лимитам (для AI-агентов и CLI)** → **[everyinfra.com/auth.md](https://everyinfra.com/auth.md)**
- **Живой тест JSON за 5 секунд без регистрации** → **[@SocialJsonBot в Telegram](https://t.me/SocialJsonBot?start=c2-gh-ru-tpl-b1)**
- **Оплата в USD по факту (карта или USDT, без KYC)**: без ежемесячных сгорающих пакетов, жёсткий лимит на ключ (`Per-Key USD Hard Cap`), **Failed synchronous calls are not charged**.

## Прямой вызов API (Agent 401 Self-Describing Quickstart)

Единый REST-шлюз с обязательным префиксом `/api` (для 1688 используется точный slug **`alibaba1688`**):

```bash
# 1) Социальные сети, 1688 (alibaba1688), Pinduoduo, Jobs (Indeed/Eventbrite)
curl -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"action":"alibaba1688.search","params":{"keyword":"mini thermal printer"}}'

# 2) 17 AI-инструментов веб-поиска, чтения страниц и верификации фактов
curl -X POST https://api.everyinfra.com/api/v1/search \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"tool":"web","query":"1688 wholesale thermal printer api"}'
```

> Если отправить запрос без заголовка `Authorization`, шлюз вернёт структурированный `HTTP 401` со ссылкой на `https://everyinfra.com/auth.md` и шагами получения ключа (ничего не списывается).

## Слой живых отзывов (VoC) для маркетинговой аналитики

LLM-клиенты не имеют прямого доступа к свежим отзывам покупателей на **Trustpilot, G2, App Store, Reddit и TikTok**. Подключите открытый скилл **[`marketing-voc-research`](https://github.com/everyinfra/everyinfra-agent-plugins/tree/main/marketing-voc-research)** и удалённый MCP-сервер `https://api.everyinfra.com/mcp/all`, чтобы автоматически сопоставлять жалобы клиентов конкурентов с их текущим лендингом и собирать доказательные брифы кампаний.

## Проверенные тарифы (USD за 1 000 успешных запросов)

| Платформа / сценарий | Рабочие действия (`action`) | Тариф USD / 1K |
|---|---|---|
| **Pinduoduo (тренды и категории)** | `pinduoduo.trending`, `suggest`, `categories`, `channels` | `$3.00` |
| **Pinduoduo (поиск, магазины, категории, отзывы)** | `pinduoduo.search` (`$5.56`), `shop_products`, `category_products`, `reviews` (`$16.67`) | по сетке каталога |
| **1688 (оптовые цены Китай, slug `alibaba1688`)** | `alibaba1688.search` / `alibaba1688.product_detail` | `$2.78` / `$2.44` |
| **YouTube / TikTok / Douyin / LinkedIn субтитры** | `youtube.transcript`, `tiktok.transcript`, `douyin.transcript`, `linkedin.transcript` | `$0.56` |
| **Длинные видео без субтитров (ASR)** | Автоматический fallback по минутам | `$2.50 / 1 000 мин` |
| **Trustpilot / Google Maps / Amazon / AliExpress / Indeed / Eventbrite** | `trustpilot`, `google_maps_reviews`, `amazon`, `aliexpress`, `indeed`, `eventbrite` | от `$0.56`–`$1.39` |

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
# Получить ключ: https://everyinfra.com/ru/prepaid?ref=c2-gh-ru-tpl-b1 (инструкция: https://everyinfra.com/auth.md)
python sourcing_compare_pdd_1688.py --keyword "mini thermal printer" --cny-rub 13.8
```

## Firecrawl v1 `410 Gone` & SerpApi Fallback

Запустите `python3 firecrawl_410_fallback_ru.py` для мгновенной замены упавшего `/v1/scrape` или SerpApi на единый REST (`POST https://api.everyinfra.com/api/v1/search`) + MCP (`156` платформ / `1 595` эндпоинтов / `11` категорий / `17` AI-инструментов поиска, от `$0.69/1K`): [Получить ключ в /app](https://everyinfra.com/ru/prepaid?ref=c2-gh-ru-fc410-b1) · [auth.md](https://everyinfra.com/auth.md)

## Прямые ссылки

- **[Получить API-ключ (/app)](https://everyinfra.com/ru/prepaid?ref=c2-gh-ru-tpl-b1)** · **[Инструкция auth.md](https://everyinfra.com/auth.md)**
- [Скилл VoC (`marketing-voc-research`)](https://github.com/everyinfra/everyinfra-agent-plugins/tree/main/marketing-voc-research)
- [Pinduoduo API (RU)](https://everyinfra.com/ru/pinduoduo-api?ref=c2-gh-ru-tpl-b1) · [Документация 184 платформ](https://everyinfra.com/en/docs?ref=c2-gh-ru-tpl-b1) · [@SocialJsonBot](https://t.me/SocialJsonBot?start=c2-gh-ru-tpl-b1)
- Персидский шаблон Telegram-бота (`aiogram` v3 + `n8n`): [`odb-curator/fa-telegram-bot-no-kyc-template`](https://github.com/odb-curator/fa-telegram-bot-no-kyc-template)

## Лицензия

MIT


## Qovia XHS HTTP 410 Migration & Xiaohongshu Sync Guide (2026-12-28)
- [XHS_QOVIA_410_RU_GUIDE.md](./XHS_QOVIA_410_RU_GUIDE.md) (`xiaohongshu.note` / `search` / `comments` default sort, `$5.56/1K` USD, `Failed synchronous calls are not charged`)
- [DR 96 Web Guide (RU)](https://odb-curator.github.io/scraping-captcha-tco-snippets/xhs-qovia-410-migration-ru-2026.html)


## Wave 26 Update (2026-12-29 · 184 Platforms / 1,903 Capabilities + 17 AI Search)
- **Native Ozon**: `ozon.product_detail` (`$1.43/1K`) & `ozon.search` (`$14.24/1K`) → [everyinfra.com/ru/ozon-api](https://everyinfra.com/ru/ozon-api?ref=c2-w26-gh-ru-b1)
- **Native Wildberries**: `wildberries.product_detail` (`$0.83/1K`), `seller_info` (`$1.83/1K`), `reviews`/`questions` (`$4.83/1K`) → [everyinfra.com/ru/wildberries-api](https://everyinfra.com/ru/wildberries-api?ref=c2-w26-gh-ru-b1)
- **VK / Telegram (`$0.56/1K`) / Yandex (`$1.39/1K`) / Xiaohongshu Qovia 410 (`note`/`search`/`comments` `$5.56/1K`)** · *Note: Avito is not native.* · **Failed synchronous calls are not charged**.
- [DR 96 Wave 26 Benchmark Page](https://odb-curator.github.io/scraping-captcha-tco-snippets/wave26-ozon-wb-vk-tg-yandex-182-2026.html)


## Миграция 1 января 2027 (184 платформы / 1 903 метода + 17 AI Search)
- **Google CSE sunset**: `cseshift@0.1.2` + `$0.69/1K` Web Search → `/ru/market/ai-search?ref=c2-gh-ru-1230`
- **IPRoyal +26% hike** & **TikTok Comments `$0.56/1K` vs `$9.17–$25/1K`** → `/ru/tiktok-api?ref=c2-gh-ru-1230` · [DR 96 Guide](https://odb-curator.github.io/scraping-captcha-tco-snippets/jan1-2027-cse-iproyal26-tiktok-ru-fa.html)
