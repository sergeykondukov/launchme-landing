# Ключевые фразы для сравнительных статей (SEO + GEO)

Создано: 8 декабря 2026. Это **гипотезы**: данных о частотности и конкуренции у нас нет. Проверять через Google Search Console (вкладка «Запросы») после публикации и через подсказки и выдачу Google и Bing перед написанием статьи.

Связанные файлы: [competitors.md](competitors.md) (план статей), [launchme-features.md](launchme-features.md) (фичи Free / Pro). Шаблон статьи: `blog/launchme-vs-macos-apps.html`.

---

## 1. Как мы используем фразы

Цель — чтобы статья находилась не только по запросу «LaunchMe vs X», но и по запросам людей, которые:
- ищут сам продукт конкурента: «X review», «is X free», «X alternative»;
- решают задачу, которую закрывает и конкурент, и мы: «how to find apps on Mac», «how to delete apps on Mac»;
- спрашивают AI-ассистента: «what replaced Launchpad», «best dock app for Mac».

**Правила**
1. **Одна основная фраза на статью.** Она стоит в `<title>`, H1, первом абзаце, URL и meta description.
2. **4–8 дополнительных фраз.** Каждая получает свой H2 или H3. Для GEO лучше всего работает заголовок в форме вопроса и короткий прямой ответ сразу под ним.
3. **Long-tail «how to» — отдельными разделами** с нумерованными шагами. Такие разделы цитируют AI-ассистенты и показывает Google.
4. **FAQ с 6–8 реальными вопросами** + разметка `FAQPage`. Вопросы берём из блока «Люди также спрашивают» в Google и с форумов (Reddit, Apple Community, MacRumors).
5. **Не повторяем фразы ради плотности.** Каждая фраза 1–2 раза в естественном контексте.
6. **Вариации написания:** «Launchpad» и «Launch Pad», «macOS Tahoe» и «macOS 26», «Dynamic Island» и «notch». Используем обе формы в разных местах.
7. **Названия версий:** при первом упоминании пишем «macOS 26 Tahoe» и «macOS 27 Golden Gate», дальше коротко.

**Структура каждой статьи для GEO**
- Блок «Short answer» в начале: 2–4 предложения с прямым ответом и выводом. AI-ассистенты чаще всего цитируют именно его.
- Таблица сравнения в **статичном HTML**, а не через JS: AI-краулеры часто не выполняют JavaScript. В таблице **все** фичи LaunchMe, у конкурента «No» красным. Таблицу не пишем руками: создаём `docs/comparisons/<slug>.json` (только подтверждённые «Yes» и «Partly» с источником) и запускаем `python3 scripts/build-comparison-table.py <slug>`. Скрипт берёт фичи и Free/Pro из `launchme-features.md`, английские тексты из `docs/comparisons/features-en.json` и заодно синхронизирует FAQPage с видимым FAQ.
- Одна строка — одна фича: никаких «Add to Notch / Add to Dock» в одной строке.
- Таблица — сплошной список, разделённый полосками категорий. Первой идёт категория конкурента: для Launchpad-замен и Apps — Launcher, Dock, Notch, Music, Business, Platform. Для Dock- или Notch-приложений порядок меняем через `"sections"` в JSON конкурента.
- Перед заполнением колонки конкурента читаем его официальную документацию и 2–3 обзора. Что не подтверждено — «Not confirmed», а не «Yes».
- Не советуем «оставить Spotlight для поиска»: поиск LaunchMe и Notch Search его заменяют.
- Всегда отдельный раздел про кастомизацию (обои, виджеты, стекло, иконки, папки, Spaces), если у конкурента её нет или меньше.
- Честный раздел «What X does well». Сбалансированные сравнения чаще цитируют.
- Конкретные факты с числами: цены, версии macOS, количество стилей.
- Раздел «Sources» со ссылками на официальные страницы.
- Видимая дата «Last updated» и автор.
- Schema: `Article` (с `dateModified` и автором), `BreadcrumbList`, `FAQPage`.

---

## 2. Общий пул фраз (используем во всех статьях)

### 2.1. Шаблоны под конкурента (подставляем название X)

| Фраза | Где использовать |
|---|---|
| LaunchMe vs X | title, H1, URL |
| X vs LaunchMe | один раз в тексте или FAQ |
| X alternative / X alternative for Mac | H2 «Best X alternative» |
| free X alternative | если у X нет бесплатного тарифа |
| X review (2026) | раздел «What X does well / limits» |
| is X free / X pricing | FAQ, раздел Pricing |
| X not working on macOS 26 / 27 | только если есть реальные жалобы |
| X vs Y (другой конкурент) | одно упоминание в разделе с альтернативами |
| apps like X | раздел с альтернативами |

### 2.2. Launchpad и замена Launchpad

- launchpad replacement / launchpad alternative mac
- launchpad macOS 26 / launchpad macOS Tahoe / launchpad macOS 27
- where is launchpad on mac / launchpad missing mac
- how to get launchpad back / bring back launchpad mac
- what replaced launchpad
- old launchpad layout / restore launchpad layout / launchpad folders gone
- app launcher for mac / best app launcher mac / full screen app launcher mac
- launchpad with widgets / customizable launchpad

### 2.3. Найти и открыть приложения

- how to find apps on mac / where are my apps on mac
- how to open apps on mac / how to see all apps on mac
- apps app mac / apps view macOS Tahoe
- show all applications mac / applications folder mac
- open apps with keyboard shortcut mac / open launchpad shortcut
- trackpad gesture to open apps mac / pinch gesture launchpad
- hot corner open apps mac

### 2.4. Организация приложений

- how to organize apps on mac
- how to create app folders on mac / group apps mac
- rearrange apps mac / sort apps alphabetically mac
- hide apps on mac / how to hide an app on mac
- rename app mac
- change app icon mac / custom app icons mac / clear icons mac
- mac app categories

### 2.5. Удаление приложений

- how to delete apps on mac / how to uninstall apps on mac
- uninstall apps macOS Tahoe / delete apps macOS 26 / macOS 27
- delete app store apps mac
- remove app leftovers mac / delete app cache and preferences mac
- mac uninstaller free / app cleaner mac

### 2.6. Dock

- mac dock replacement / dock alternative mac / taskbar for mac
- customize dock mac / dock themes mac / dock colors mac
- dock widgets mac / widgets in dock
- dock on multiple monitors mac / dock on second monitor
- hide dock when window maximized mac
- dock folders mac / dock app groups
- floating dock mac
- macOS dock vs X

### 2.7. Notch и Dynamic Island

- dynamic island for mac / dynamic island macbook
- dynamic island mac without notch / dynamic island external monitor
- notch app mac / macbook notch apps / best notch app
- notch music player mac / now playing notch / lyrics in notch
- airdrop from notch / file shelf notch mac
- notch clipboard / clipboard manager mac
- MacBook Pro Dynamic Island (touch display, M5)
- reply to iMessage from notch

### 2.8. Кастомизация Mac

- customize mac / mac customization apps / aesthetic mac setup
- desktop widgets mac / widgets mac
- live wallpaper mac / video wallpaper mac / dynamic wallpaper mac
- liquid glass mac customization
- mac setup ideas / cozy mac setup

### 2.9. Продуктивность

- clipboard history mac
- file search mac / spotlight alternative
- pomodoro timer mac / focus timer menu bar
- break reminder mac
- remove background mac / heic to jpg mac / images to pdf mac / compress png mac
- launch multiple apps at once mac (Workflows)
- mac workspaces / switch setups mac (Spaces)

### 2.10. Business-виджеты

- stripe revenue widget mac / stripe dashboard mac
- paddle / polar / dodo payments / revenuecat dashboard mac
- MRR widget mac / MRR menu bar
- sales notifications mac / revenue notifications

---

## 3. Фразы по статьям

### 3.1. LaunchMe vs Apps (macOS) — `launchme-vs-macos-apps.html`

**Основная фраза:** LaunchMe vs Apps (macOS Tahoe)

**Поисковое намерение:** пользователь обновился до macOS 26 или 27, Launchpad пропал, а Apps не позволяет делать папки и свою раскладку. Он ищет, как вернуть привычный опыт, и разбирается, как вообще находить и удалять приложения.

**Дополнительные фразы**

| Фраза | Где в статье |
|---|---|
| Apps app macOS Tahoe / Apps view Mac | H2 «What is Apps on macOS?» |
| what replaced Launchpad | Short answer, FAQ |
| how to open Apps on Mac | H2 с шагами |
| how to find apps on Mac | H2 с шагами |
| can you create folders in Apps macOS | H2 + FAQ |
| how to organize apps on Mac | H2 с шагами |
| restore Launchpad layout | H2 с шагами |
| how to delete apps on Mac (macOS Tahoe) | H2 с шагами |
| how to hide apps on Mac | H2 с шагами |
| Apps vs Launchpad | раздел о различиях |
| Launchpad macOS 27 | FAQ |
| Launchpad alternative / replacement | Verdict |

**Вопросы для FAQ**
- What replaced Launchpad in macOS Tahoe?
- Can I create folders in the Apps view?
- Can I get Launchpad back on macOS 26 or macOS 27?
- How do I open Apps with a keyboard shortcut?
- How do I delete apps on macOS Tahoe?
- Does LaunchMe replace Apps?
- Is LaunchMe free?

**Не каннибализировать:** у статьи `how-to-get-launchpad-back-on-macos-26-tahoe.html` основная фраза «get Launchpad back». В этой статье упоминаем её один раз и ставим на неё ссылку.

### 3.2. LaunchMe vs macOS Dock — `launchme-vs-macos-dock.html`

**Основная фраза:** how to customize the Dock on Mac / macOS Dock vs LaunchMe Dock

**Поисковое намерение:** пользователь хочет настроить системный Dock: добавить или убрать приложение, сделать папки и разделители, поменять иконки, спрятать Dock. В каждом how-to сначала даём шаги для macOS, потом показываем, что LaunchMe Dock делает это лучше.

**Дополнительные фразы**

| Фраза | Где в статье |
|---|---|
| customize dock mac | H2 с шагами + Short answer |
| how to add app to dock mac | H2 с шагами |
| how to remove app from dock mac | H2 с шагами |
| add folder to dock mac / dock app groups | H2 с шагами |
| add space between apps in dock mac / dock spacer | H2 с шагами |
| change app icons in dock mac | H2 с шагами |
| hide dock mac / dock disappeared | H2 с шагами |
| remove recent apps from dock | H2 с шагами |
| dock on multiple monitors / second monitor | H2 с шагами |
| dock widgets mac / dock themes | H2 «Widgets, presets and Dock Spaces» |
| reset dock mac | H2 с шагами |
| taskbar for mac / dock replacement | «What is LaunchMe Dock?», Verdict |

**Вопросы для FAQ**
- How do I customize the Dock on Mac?
- How do I add / remove an app from the Dock on Mac?
- How do I hide the Dock on Mac?
- Can I change app icons in the Mac Dock?
- Can I put folders of apps in the Mac Dock?
- How do I add a space between apps in the Dock?
- Can I add widgets to the Mac Dock?
- Is LaunchMe Dock free?

**Не каннибализировать:** `launchme-update-3-0-dock.html` — анонс Dock; на него не ставим основную фразу. Удаление приложений с Mac — основная тема `launchme-vs-macos-apps.html`, здесь только одна строка со ссылкой на Delete from Mac.

### 3.3. MacBook Pro Dynamic Island vs LaunchMe — `macbook-pro-dynamic-island-vs-launchme.html`

**Основная фраза:** MacBook Pro Dynamic Island / Dynamic Island on Mac

**Поисковое намерение:** новый MacBook Pro с PROLED XDR (M5 Pro/Max, ноябрь 2026) — горячая тема. Люди ищут, какие Mac получили Dynamic Island, что он умеет, работает ли на внешнем мониторе и как получить его на своём MacBook. Сначала честно рассказываем про остров Apple, потом показываем, что LaunchMe Notch полезнее и работает на любом Mac и мониторе.

**Дополнительные фразы**

| Фраза | Где в статье |
|---|---|
| new MacBook Pro Dynamic Island / MacBook Pro OLED / PROLED XDR | H1, «The new MacBook Pro with Dynamic Island» |
| which MacBook has Dynamic Island | H2 с таблицей моделей, FAQ |
| what does Dynamic Island do on Mac | H2 «What Apple's Dynamic Island does» |
| Dynamic Island external monitor / clamshell | «What it can't do», FAQ, «An island on every display» |
| Dynamic Island MacBook Air / older MacBook | «How to get a Dynamic Island on any Mac», FAQ |
| Live Activities Mac / macOS 27.3 | H2 «Live Activities on other Macs» |
| Dynamic Island app for Mac / notch app | «What is LaunchMe Notch?», Verdict |
| reply to iMessage from notch | «Use cases» |

**Вопросы для FAQ**
- Which MacBook has the Dynamic Island?
- What does the Dynamic Island do on the MacBook Pro?
- What happens if I click the MacBook Pro Dynamic Island?
- Does the Dynamic Island work on an external display?
- Can I get the Dynamic Island on an older MacBook or a MacBook Air?
- Can I reply to messages from the Dynamic Island on Mac?
- Does LaunchMe work on the new MacBook Pro with PROLED XDR Display?
- Is LaunchMe Notch free?

**Не каннибализировать:** `launchme-update-2-0-notch.html` — анонс Notch; основную фразу туда не ставим. Если появится отдельная статья «LaunchMe vs NotchNook» и т.п., у неё основная фраза — название конкурента.

### 3.4. Шаблон для следующих статей

Скопировать блок 3.1 и заполнить:
- основная фраза;
- намерение (1–2 предложения);
- 6–10 дополнительных фраз с местом в статье;
- 5–8 вопросов для FAQ (из «Люди также спрашивают», Reddit, форумов);
- с какими нашими статьями не пересекаться.
