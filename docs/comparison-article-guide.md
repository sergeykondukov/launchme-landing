# Как написать статью «LaunchMe vs X» — инструкция для исполнителя (ИИ)

Создано: 11 декабря 2026. Описывает процесс, по которому сделаны статьи Droppy, NotchNook, Boring Notch, Alcove, DynamicLake, Atoll и uBar.

Читай этот файл целиком до начала работы. Здесь сказано, что брать готовым, что писать самому, как расставлять акценты, как готовить SEO и как перевести статью на 17 языков так, чтобы переводы не потерялись в продакшене.

---

## 0. Жёсткие правила (нарушение = переделка)

1. **Не делай того, о чём не просили.** Одна задача — одна статья (или пакет статей, если так сказано). Не правь чужие страницы «заодно».
2. **Не коммить и не пушь**, пока владелец явно не попросит. Пушит владелец сам, всегда.
3. **Не трогай `blog/macbook-pro-dynamic-island-vs-launchme.html`**, если тебя прямо не попросили. В нём бывают чужие незакоммиченные правки.
4. **Только версия LaunchMe с сайта** (launchmeapp.com). Версию из App Store не упоминаем вообще: никаких «только в Direct», «нет в App Store».
5. **Никогда не советуй «оставить Spotlight для поиска».** Поиск в лаунчере (приложения, файлы, калькулятор, Clipboard, Emoji — бесплатно) и Notch Search поверх любого окна (Pro) его заменяют.
6. **Факты о конкуренте — только из прочитанных источников.** Сначала официальный сайт, документация, release notes или changelog, README на GitHub. Потом 2–3 свежих обзора. Чего не нашёл — того у конкурента нет (красное «No»). Не выдумывай и не додумывай.
7. **Не рекламируй конкурента.** Нельзя писать «X — одно из самых известных / лучших приложений». Можно «X — вариант, если вам нужно только …», но всегда с выводом, что LaunchMe даёт больше. Статья показывает LaunchMe в лучшем свете.
8. **Правильно описывай Free и Pro у LaunchMe** (источник — `docs/launchme-features.md`):
   - **бесплатно:** лаунчер, поиск, Clipboard, **базовый** Dock (без виджетов и Spaces);
   - **Pro:** виджеты (в лаунчере, Dock и Notch), Dock Spaces, палитры, пресеты, обои, Spaces, музыкальный плеер;
   - **Notch / Dynamic Island — целиком Pro.**

   Нельзя писать «LaunchMe даёт бесплатный Dock с виджетами». Правильно: «базовый Dock бесплатный, Pro добавляет виджеты, Dock Spaces и т. д.».
9. **Цены LaunchMe в тексте не пишем.** Пишем «Current prices are on the [Pricing page](/pricing/)». Цены конкурента пишем точно, с источником.
10. **Не запускай `publish.py --into-site .` в основном репозитории.** Только в копии (см. раздел 7).

---

## 1. Что уже готово и откуда это брать

| Что | Где | Как использовать |
|---|---|---|
| Список конкурентов, приоритеты, сайты | `docs/competitors.md` | Бери следующую 🆕 статью по порядку этапов. Slug — из колонки «Статья». |
| SEO-правила и пул фраз | `docs/seo-keywords.md` | Раздел 1 — правила. Раздел 2 — фразы по категориям (Dock, Notch, Launchpad, Business). Раздел 3.4 — шаблон SEO-плана. |
| Все фичи LaunchMe с Free / Pro | `docs/launchme-features.md` | Единственный источник правды о LaunchMe. Таблицу по нему строит скрипт. |
| Английские подписи фич для таблицы | `docs/comparisons/features-en.json` | Не трогать без необходимости. |
| Генератор таблицы | `scripts/build-comparison-table.py` | `python3 scripts/build-comparison-table.py <slug>` |
| Колонки конкурентов (примеры) | `docs/comparisons/<slug>.json` | Копируй ближайший по категории: Notch — `alcove.json`, `notchnook.json`; Dock — `ubar.json`; бесплатный open source — `atoll.json`, `boring-notch.json`. |
| Готовые статьи-образцы | `blog/launchme-vs-*.html` | Notch-конкурент: копируй `blog/launchme-vs-alcove.html`. Платный: `notchnook`, `dynamiclake`. Бесплатный: `atoll`, `boring-notch`. Dock: `blog/launchme-vs-ubar.html`. |
| Переводы строк таблицы на все языки | `docs/comparisons/i18n/<locale>.json` | Уже переведены. Переводить нужно только текст статьи и строки «Only in X». |
| Словари переводов | `localization/messages/<locale>.json` | Сюда попадают переводы. Перед переводом смотри, как похожие фразы переведены в соседних статьях. |
| Глоссарий и правила вёрстки | `localization/glossary.json`, `localization/STYLE_GUIDE.md` | Названия продуктов и фич не переводятся. В русском — «иконка», не «значок». |
| Картинки | `images/dock/`, `images/blog/island/`, `images/music_page/posters/`, `images/blog/compares/` | Используй существующие (см. раздел 4.4). |

---

## 2. Шаг 1 — исследование конкурента

1. Открой официальный сайт, страницу цен, документацию, release notes или changelog, GitHub (README и releases).
2. Прочитай 2–3 обзора (ссылки на подборки — в конце `docs/competitors.md`). Учти, что многие подборки пишут сами разработчики конкурентов.
3. Запиши:
   - разработчик;
   - текущая версия;
   - минимальная версия macOS;
   - Apple silicon / Intel;
   - модель оплаты: free / trial N дней / цена разово или подписка / на сколько Mac / где продаётся;
   - open source или нет, лицензия, нотаризация;
   - полный список функций, каждая со ссылкой на источник.
4. Раздели функции на три группы:
   - **совпадают с фичами LaunchMe** — пойдут в `values` с id фичи из `launchme-features.md`;
   - **частично совпадают** — `"state": "partial"` и пояснение в `text`;
   - **есть только у конкурента** — пойдут в `extra` («Only in X»). У LaunchMe там стоит «Will be added soon».
5. Если факт подтверждён только бетой, так и пиши: «в beta 2.8» (пример — Boring Notch).

---

## 3. Шаг 2 — JSON конкурента и таблица

Создай `docs/comparisons/<slug>.json` по образцу `ubar.json` или `alcove.json`:

```json
{
  "_about": "Competitor column for blog/launchme-vs-<slug>.html: <Name> <version> by <Dev>, as described on <site> on <YYYY-MM-DD>. <Pricing model>. Any LaunchMe feature not listed in 'values' is shown as a red No. Build: python3 scripts/build-comparison-table.py <slug>",
  "name": "<Name>",
  "column": "<Name>",
  "article": "blog/launchme-vs-<slug>.html",
  "sources": { "site": "https://…", "docs": "https://…", "notes": "https://…" },
  "sections": [ { "title": "Notch and Dynamic Island", "groups": ["C1", "C2"] } ],
  "exclude": [],
  "values": {
    "C12": { "state": "yes", "source": "site", "plan": "Pro", "text": "Short note" }
  },
  "extra": {
    "group": "Only in <Name>",
    "rows": [
      { "label": "Feature", "desc": "One line", "competitor": { "state": "yes", "plan": "Pro" }, "launchme": "Will be added soon", "source": "site" }
    ]
  }
}
```

Правила:
- **`plan`:** если у конкурента нет бесплатного плана (только триал или покупка), у всех его фич `"plan": "Pro"`. Если приложение бесплатное — `"Free"`. Если freemium — как на самом деле.
- **`sections`:** первой идёт категория конкурента. Для Notch-приложения — Notch, затем Launcher, Dock, Music, Business, Platform. Для Dock-приложения — Dock первым. Скопируй порядок из похожей статьи.
- **`source`:** ключ из `sources`. Каждое «yes» и «partial» должно иметь источник.
- **Одна строка — одна фича.** Не объединяй «Add to Notch / Add to Dock».
- **`text`** — короткая конкретика («Word by word», «macOS 14.6 or later»), без оценок.

Сборка: `python3 scripts/build-comparison-table.py <slug>`. Скрипт:
- вставляет таблицу между `<!-- comparison-table:start/end -->`;
- вставляет строку-счётчик между `<!-- comparison-summary:start/end -->`;
- синхронизирует FAQPage в JSON-LD с видимым FAQ.

Поэтому запускай его **после** того, как написал FAQ, и перезапускай после каждой правки FAQ или JSON. Таблицу руками не редактируй.

---

## 4. Шаг 3 — статья

### 4.1. Файл и шапка

Скопируй образец в `blog/launchme-vs-<slug>.html` и замени всё про старого конкурента. Проверь поиском, что старое имя нигде не осталось.

В `<head>` обнови:
- `<title>` — `LaunchMe vs X: <основная категория> for Mac | LaunchMe`. Notch-конкурент: «Notch App, Dock and Launcher» или «Dynamic Island, Dock and Launcher». Dock-конкурент: «Dock Replacement and Launcher». Укладывайся примерно в 60–65 символов.
- `meta description` — 140–160 символов. Содержит основную фразу и главное отличие: «X is …. LaunchMe is the notch, a Dock, a full-screen launcher and a music player in one app. Every feature compared.»
- `meta keywords` — основная фраза плюс 4–6 дополнительных.
- `canonical`, `og:url` — `https://launchmeapp.com/blog/launchme-vs-<slug>.html`.
- `og:title`, `og:description`, `og:image`, `og:image:alt`, `twitter:*`.
- `article:published_time` и `article:modified_time` — сегодняшняя дата.
- **JSON-LD:**
  - `Article`: headline, description, `datePublished`/`dateModified`, image, автор Sergey Newton, `about` с двумя `SoftwareApplication` (LaunchMe и конкурент с его URL);
  - `BreadcrumbList`;
  - `FAQPage` — его заполняет скрипт.
- **Порядок скриптов в `<head>`:** любые дополнительные `<script>`/`<link>` ставь **до** строк cookie-consent. Иначе CI-сборка переставит их, хеш страницы не совпадёт, и **все переводы молча пропадут** из продакшена.

### 4.2. Структура тела

Держи структуру образца — она одинакова во всех статьях и нужна для GEO.

1. Картинка-герой и `figcaption`: «LaunchMe vs X: a <что такое X>, or a whole Mac workspace?»
2. H1 (совпадает с title без « | LaunchMe»), строка автора, `<time>` с датой и «N min read».
3. **Short answer** (`section.blog-answer`) — два абзаца:
   - `<strong>X</strong> is …` — 1–2 предложения: что это, цена, модель;
   - `<strong>LaunchMe</strong> also turns the notch into a Dynamic Island…` — что LaunchMe делает то же и сильно больше. Затем остальное (лаунчер, Dock, музыка), фраза про Free/Pro по правилу 0.8. Конец: «If you want the whole Mac to feel like yours, not just the notch, choose LaunchMe.»
4. `blog-intro` и оглавление (`blog-toc`).
5. `#what-is` — **What is X?**: разработчик, версия macOS, «According to <источники>, X includes:» и список фич. Абзац про цену — с `<strong>`.
6. `#comparison` — **X vs LaunchMe: full comparison table**: summary, легенда (Pro-чип «requires LaunchMe Pro», чем отмечены фичи конкурента, откуда данные), таблица.
   - После таблицы — **What X does well** (3–4 сухих факта, без восторгов).
   - Потом **Where X falls short** (4–5 пунктов, чего нет).
7. `#beyond-notch` — **One app for the whole Mac**: «X stays in the notch. LaunchMe makes your whole Mac feel new. Four apps in one…»
8. Разделы про то, чего у конкурента нет или меньше. В каждом первая фраза — что есть у X, дальше — что даёт LaunchMe:
   - `#launcher` (Launchpad is back, в основе бесплатно);
   - `#dock`;
   - `#widgets` (виджеты, обои, Spaces — кастомизация обязательна);
   - `#music` (full-screen player всегда в один клик).
9. `#notch` — **The notch, side by side**: «Everything X does is in the notch, and LaunchMe Notch covers the same everyday things and more. Both have … LaunchMe adds:» и список. Для Dock-конкурента наоборот: `#dock` идёт первым и подробно, а `#notch` — коротко.
10. `#business` — бизнес-виджеты (Stripe, Paddle, Polar, Dodo Payments, RevenueCat) и продажи в Notch.
11. `#pricing`:
    - точная цена конкурента;
    - сравнение по ценности: «X is cheaper, but you only get …» или «X Pro and a year of LaunchMe Pro cost about the same»;
    - что открывает LaunchMe Pro, что бесплатный лаунчер и базовый Dock остаются навсегда;
    - «Current prices are on the Pricing page».
12. `#who` — **Which one should you choose?**:
    - «Choose X if you only want …» — узкий честный сценарий;
    - «Choose LaunchMe if …» — плюс вложенный список из 6 пунктов (скопируй из образца, он общий).
13. `#faq` — 6–8 вопросов (раздел 5).
14. `#verdict`: X — «…, and stops at the notch». LaunchMe — «an equally complete / far more complete Dynamic Island… and goes much further…». Конец: «Most of it is free, and you can try every Pro feature free for 7 days.»
15. `#sources`: официальные страницы конкурента, затем ссылки на /features/, /notch/, /dock/, /music/, /pricing/.

### 4.3. Акценты и тон

- **Главная мысль каждой статьи:** конкурент закрывает одну часть Mac (нотч, Dock или лаунчер). LaunchMe закрывает весь Mac: лаунчер, Dock, Notch, музыку, виджеты, обои, Spaces и бизнес. Это «четыре приложения в одном, и они работают вместе».
- **Что выигрышно подчёркивать у LaunchMe:**
  - full-screen music player (синхронизированные lyrics, винил, частицы, свечение в такт);
  - плавающий плеер поверх полноэкранных приложений;
  - ответы на iMessage голосом и видео из нотча;
  - Pocket;
  - Notch Search;
  - виджеты в четырёх размерах и разных стилях;
  - Dock Spaces;
  - продажи и MRR в Dock и Notch;
  - бесплатный лаунчер.
- **Против платного конкурента:** «X is cheaper / costs about the same, but you only get the notch».
- **Против бесплатного:** «X costs nothing, but stops at the notch. LaunchMe's launcher, search, clipboard and basic Dock are free too.»
- **Уникальные функции конкурента** не замалчивай: они идут в «Only in X» и в «Choose X if …». Не раздувай их и не хвали.
- **Пиши фактами и числами:** версии macOS, цены, число стилей. Без «amazing», «best-known», «powerful».
- **Английский — простой, короткими предложениями.** Это упрощает перевод на 17 языков.

### 4.4. Картинки

- Используй существующие кадры LaunchMe:
  - `images/dock/even-better-together-launcher.jpg` — герой для Dock-статей;
  - `images/blog/island/*.webp` — Notch;
  - `images/music_page/posters/music_big_video1.jpg` — музыка.
- Если владелец дал свои скриншоты сравнения, клади их в `images/blog/compares/<slug>-vs-launchme-1.jpg` (как у Droppy).
- У каждой `<img>` должны быть осмысленный `alt`, `width`/`height`, `loading="lazy"` (кроме героя) и `decoding="async"` на карточке.
- Не используй скриншоты или логотипы конкурента без разрешения владельца.

---

## 5. Шаг 4 — SEO-план статьи

Перед текстом заполни шаблон из `docs/seo-keywords.md` §3.4 и добавь его туда новым подразделом §3.N.

- **Основная фраза:** «LaunchMe vs X». Она стоит в title, H1, первом абзаце, URL и description.
- **Дополнительные фразы** (из §2.1 и пула категории §2.6/§2.7/§2.2/§2.10):
  - «X alternative»;
  - «is X free» / «X pricing»;
  - «X review»;
  - «best Dynamic Island app for Mac» или «best Dock replacement for Mac»;
  - «does X replace Launchpad / have a Dynamic Island».

  Каждая — в своём H2/H3 или вопросе FAQ, 1–2 раза, без набивки.
- **FAQ, обязательные вопросы:**
  - Is X free?
  - Is LaunchMe free?
  - What is the best <category> app for Mac?
  - Does X replace Launchpad / have its own Dock?
  - Does LaunchMe have a full-screen music player?
  - Does LaunchMe work on macOS 26 Tahoe and macOS 27?

  Плюс 1–2 вопроса из «People also ask» и Reddit. Под каждым — короткий прямой ответ: первое слово «Yes.» или «No.».
- **Не каннибализируй:** не ставь основную фразу чужой статьи. Анонсы Notch и Dock (`launchme-update-*`) и `macbook-pro-dynamic-island-vs-launchme` имеют свои фразы.

---

## 6. Шаг 5 — регистрация статьи на сайте

1. **`blog/index.html`:**
   - карточка `<article class="blog-card">` рядом с другими сравнениями: картинка, заголовок = H1, excerpt = meta description, «Dec D, YYYY · N min read»;
   - ссылка в сайдбаре «Articles» (`<li><a href="/blog/launchme-vs-<slug>.html" class="help-nav-link">LaunchMe vs X</a></li>`).
2. **Сайдбар «Articles» во всех остальных `blog/*.html`**, включая новую статью: та же строка с относительной ссылкой `launchme-vs-<slug>.html`, в том же месте списка. Исключение — `macbook-pro-…`: в нём строку добавляй только если владелец разрешил трогать файл.
3. **`sitemap.xml`:** новый `<url>` с `<lastmod>` = сегодня, `priority 0.8`, `changefreq monthly`.
4. **`scripts/build-headers.mjs`:** строка `'blog/launchme-vs-<slug>.html': { variant: 'marketing', homeHref: '/', pricingAria: false, downloadGa: 'blog-header' },`.
5. **`docs/competitors.md`:** отметь статью как написанную.
6. Запусти `pnpm run build` (нужны переменные окружения, как в разделе 7). Если сборка изменила твою новую страницу, закоммить результат сборки вместе со статьёй (CI собирает так же).

---

## 7. Шаг 6 — перевод на 17 языков

Языки: de, es, fr, it, pt-BR, pt-PT, pl, ru, uk, tr, ja, ko, zh-Hans, hi, vi, id, fil.

1. `python3 scripts/localization/catalog.py` — извлекает строки из новой страницы.
2. `python3 scripts/localization/page_batch.py dump blog/launchme-vs-<slug>` — пронумерованный список непереведённых строк. Карта номеров сохраняется в `.localization-work/`.
   - Общие строки уже переведены, и в выдачу они не попадут: строки таблицы, сайдбар, «Short answer», «On this page» и т. п.
3. Для каждого языка подготовь `{"<locale>": {"1": "…", "2": "…"}}` и запусти `python3 scripts/localization/page_batch.py merge blog/launchme-vs-<slug> <file.json>`. Merge проверяет плейсхолдеры и пустые значения и не перезаписывает существующие переводы. Если перевод неверен, правь его прямо в `localization/messages/<locale>.json`.
4. Проверка: `python3 scripts/localization/missing.py <locale> blog/launchme-vs-<slug>.html` для каждого языка должен вернуть `{}`.

**Правила перевода**

- **Согласованность с соседними статьями.** Перед переводом найди в `messages/<locale>.json` переводы аналогичных фраз из статей alcove, notchnook и ubar («Choose LaunchMe if …», легенда, «Current prices are on the», Verdict) и повторяй их формулировки. Большая часть текста статей шаблонная. Различаются только имя конкурента и его факты.
- **Фрагменты.** Строки режутся вокруг inline-тегов (`<strong>`, `<a>`). Каждый фрагмент переводится отдельно, и при склейке он должен читаться правильно:
  - фрагмент после `<strong>X</strong>` начинается со сказуемого (ru: «— это …», fil: «ay …»);
  - фрагмент после «Choose X» в языках с другим порядком слов пишется в принятой форме: ja «べきなのは、…人です。», zh «适合…的人。», в остальных — «если вам …» / «if you …»;
  - фрагмент перед ссылкой «Pricing page» заканчивается так, чтобы ссылка встала грамматически: ru «Актуальные цены — на», de «Aktuelle Preise findest du auf der»;
  - **не начинай фрагмент с двоеточия** после метки — используй тире или перестрой фразу.
- **Падежи и частицы:**
  - tr: имя конкурента склоняется через апостроф (uBar'ın, NotchNook'u);
  - ko: частица зависит от последней буквы имени (NotchNook이, Alcove가). Проверь каждую строку с именем;
  - ru, uk, pl: имя конкурента не склоняем, строим фразу так, чтобы оно стояло в именительном («у приложения X»).
- **Не переводим:**
  - LaunchMe, LaunchMe Pro, Notch, Dock, Dock Spaces, Spaces, Pocket, Notch Search, Clipboard, Workflows и прочие названия фич;
  - имена конкурентов и их фич (Command, DynaClip, Tray);
  - Apple Music, Spotify, iMessage, AirDrop, Liquid Glass.
- **Термины по языкам:**
  - «notch»: ru «нотч», vi «tai thỏ», ja «ノッチ», id/fil «notch»;
  - деньги в формате языка: de «12,99 $», ru «12,99 $», vi «12,99 USD», fil «$12.99».
  - Стиль: fil — таглиш («Ang X ay …»), id — обращение «Anda», ru — на «вы» со строчной буквы.
- **SEO-строки переводятся** вместе с текстом: title, description, og/twitter, JSON-LD headline/description, FAQ. Пиши так, как люди ищут на этом языке («альтернатива X», «X Alternative», «X 대안»). Длину title держи близкой к оригиналу. `meta keywords` остаётся английским — это нормально.

---

## 8. Шаг 7 — публикация переводов и проверка

1. Обнови переводы и покрытие:
   ```bash
   python3 scripts/localization/catalog.py && python3 scripts/localization/prepare.py --publish
   ```
2. Обнови хеш английского исходника в `localization/approved-source.sha256.json`. Если запись есть — замени значение, если нет — добавь:
   ```bash
   PYTHONPATH=scripts python3 -c "from shared_footer import page_digest;print(page_digest(open('blog/launchme-vs-<slug>.html').read()))"
   ```
   Хеши других страниц не трогай. Если изменил английский текст статьи после этого шага, повтори шаги 1–2.
3. **Симуляция CI** — обязательно, в копии, не в репозитории:
   ```bash
   S=<scratchpad>; rsync -a --delete --exclude node_modules --exclude .git --exclude .localization-work ./ $S/ci/
   cd $S/ci && ln -sfn <repo>/node_modules node_modules
   pnpm run test:localization && pnpm run localization:validate
   NEXT_PUBLIC_SUPABASE_URL=https://x.supabase.co NEXT_PUBLIC_SUPABASE_ANON_KEY=x PADDLE_CLIENT_TOKEN=test_x PADDLE_ENV=sandbox pnpm run build
   python3 scripts/localization/publish.py --into-site .
   ```
   Ожидаемый результат:
   - число опубликованных страниц выросло ровно на 17 за каждую новую статью (сейчас 1802);
   - файлы `$S/ci/<locale>/blog/launchme-vs-<slug>.html` существуют с переведённым `<title>`;
   - в выводе тестов нет NOTICE про твою страницу.
4. **Живая проверка:** перезапусти сервер `localized-prod` (порт 3003, он собирается при старте пару минут). Открой страницу на 3–4 языках и проверь H1, Short answer, таблицу, сайдбар и что текст не обрезан. Сервер `landing` (3001) не останавливай.
5. **Отчёт владельцу:**
   - что сделано;
   - какие источники использованы;
   - результаты проверок (числа);
   - что осталось спорным (неподтверждённые факты, бета-функции).

   Не коммить без просьбы.

---

## 9. Чек-лист перед сдачей

- [ ] Факты конкурента подтверждены ссылками; всё, что не подтверждено, — «No».
- [ ] Нет похвалы конкуренту; LaunchMe — лучший выбор в Short answer, Pricing, Who и Verdict.
- [ ] Free/Pro у LaunchMe описаны верно: базовый Dock бесплатный, Notch — Pro.
- [ ] Нет «keep Spotlight», нет упоминаний App Store-версии, нет цен LaunchMe.
- [ ] Таблица собрана скриптом, FAQPage синхронизирован, в «Only in X» стоит «Will be added soon».
- [ ] Title, description, canonical, og/twitter, JSON-LD и даты заполнены, старое имя нигде не осталось.
- [ ] Карточка и сайдбар в `blog/index.html`, сайдбар во всех статьях, `sitemap.xml`, `build-headers.mjs`.
- [ ] Дополнительные скрипты в `<head>` стоят до cookie-consent.
- [ ] 17 языков: `missing.py` возвращает `{}`; частицы ko и падежи tr проверены.
- [ ] Хеш обновлён, CI-симуляция показывает +17 страниц на статью, переводы открываются на 3003.
- [ ] Ничего не закоммичено и не запушено без просьбы владельца.
