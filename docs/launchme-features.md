# LaunchMe — полная таблица фич (Free / Pro)

Версия: **3.04.1** (7 декабря 2026). Обновлено 8 декабря 2026.

Источники:
- код приложения `LaunchpadApp`:
  - проверки Pro-доступа: `SubscriptionManager.hasAccessToFeature`, `isProWidgetAccessGranted`, `DockProAccess` / `DockProGate`, `NotchController.isFullNotchMode`;
  - значки-короны в настройках;
  - реестр виджетов Dock `DockWidgetRegistry`;
  - метрики и провайдеры Business;
  - английские строки `Localizable.strings`;
- `changelog/releases.md`;
- главная страница и `pricing`;
- список фич для видео;
- ответы владельца продукта от 8 декабря 2026.

**Учитываем только версию LaunchMe с сайта** (launchmeapp.com). Версию из App Store в таблице и в статьях не рассматриваем.

Это база для сравнительных статей: при написании статьи добавляем колонку конкурента. Каждая настройка, тип виджета, стиль и провайдер вынесены отдельной строкой, потому что у конкурента их может не быть или они могут быть платными.

**Обозначения**
- **Free** — бесплатно.
- **Pro** — Monthly ($2.99), Yearly ($19.99, 7 дней бесплатно) или Lifetime ($79.99, сейчас $59.99). До 3 Mac. Возврат в течение 14 дней.

**Главное про разделение Free / Pro**
- **Лаунчер:** основа, поиск, Clipboard, калькулятор, Emoji, жесты, горячие углы, сортировка, удаление приложений бесплатные. В Pro — виджеты, обои, Spaces, Workflows, кастомизация иконок и папок, скрытие приложений и подписей, настройки стекла, музыкальные плееры.
- **Dock:** бесплатный без виджетов — элементы, позиция, размеры, окна, мониторы, стиль стекла. В Pro — виджеты, пресеты, палитры, фоны Dock и виджетов, Dock Spaces, свои иконки.
- **Notch / Dynamic Island:** полностью Pro. Бесплатные пользователи видят только приветственный нотч.
- **Business:** Pro.

---

# A. Launcher (основное окно)

## A1. Основа

| # | Feature (EN) | Что это | Plan |
|---|---|---|---|
| A1 | Full-screen app launcher | Полноэкранная сетка приложений как Launchpad | Free |
| A2 | Pages | Страницы со свайпом и прокруткой колесом | Free |
| A3 | Free layout | Расставлять приложения, папки и виджеты в любые ячейки | Free |
| A4 | Compact grid mode | Компактная сетка: 11 колонок, вертикальная прокрутка | Free |
| A5 | Classic view | Классический вид | Free |
| A6 | Categories page | Страница с группами по категориям: Recently opened, Utilities, Developer Tools, Games, Hidden и ещё 11 групп | Free |
| A7 | Categories page as start page | Открывать сразу страницу категорий | Free |
| A8 | Categories sidebar | Боковая панель категорий и All Apps | Free |
| A9 | Extra app sources | Добавлять папки, в которых искать приложения | Free |
| A10 | Multi-display | Открывается на экране, где находится курсор | Free |
| A11 | Show over full-screen apps | Вызов поверх полноэкранного приложения | Free |
| A12 | Stage Manager ready | Режим совместимости со Stage Manager | Free |
| A13 | Always On | Держать LaunchMe постоянно открытым, например на втором мониторе | Free |
| A14 | Hide button | Кнопка скрытия в левом верхнем углу | Free |
| A15 | Show app icon in Dock | Показывать или скрывать иконку LaunchMe в Dock | Free |
| A16 | Right-click on empty space | Быстрое меню: виджет, новая папка, фон, подписи, размытие, Liquid Glass, Clear Colored Icons | Free (пункты меню по своим тарифам) |

## A2. Раскладка и сортировка

| # | Feature (EN) | Что это | Plan |
|---|---|---|---|
| A17 | Sort A–Z | Сортировка сетки по имени | Free |
| A18 | Auto group | Автоматическая раскладка по папкам | Free |
| A19 | Restore Launchpad layout | Импорт старой раскладки Launchpad | Free |
| A20 | Save layouts | Сохранить раскладку, применить или удалить сохранённые | Free |
| A21 | Reset layout | Сбросить раскладку | Free |
| A22 | Multi-select | Выделение нескольких приложений с Shift | Free |
| A23 | Move to folder | Перенести приложение в папку через меню | Free |

## A3. Папки

| # | Feature (EN) | Что это | Plan |
|---|---|---|---|
| A24 | Folders | Перетащить приложение на другое, чтобы создать папку | Free |
| A25 | Folder builder | Создать папку из выбранных приложений с поиском и категориями | Free |
| A26 | Files & folders inside folders | Файлы и папки из Finder внутри папок LaunchMe | Free |
| A27 | Folder apps grid | Сетка папки от 3×5 до 5×8 | Free |
| A28 | Sort A–Z inside folder | Сортировка внутри папки | Free |
| A29 | Folder styles | Цвет (включая свой HEX), emoji, обложка-картинка | Pro |
| A30 | Custom system folder icons | Свои иконки системных папок | Pro |
| A31 | Folder panel background | Фон открытой папки: Standard или Clear | Pro |
| A32 | Workflows inside folders | Workflow-иконки в папках | Pro |

## A4. Действия с приложением

| # | Feature (EN) | Что это | Plan |
|---|---|---|---|
| A33 | Rename apps | Своё имя приложения, поиск по нему, сброс | Free |
| A34 | Delete from Mac (Clean uninstall) | Удаление вместе с кэшем и остатками в Корзину, показ освобождённого места | Free |
| A35 | Hide apps | Скрыть приложение и вернуть его, в том числе из поиска | Pro |
| A36 | Custom app icon | Своя иконка для любого приложения | Pro |
| A37 | Clear icon per app | Clear-стиль отдельно для каждого приложения | Pro |
| A38 | Reset icon | Вернуть стандартную иконку | Pro |
| A39 | Add to Dock | Закрепить приложение в LaunchMe Dock из меню | Free |
| A39a | Add to Notch | Закрепить приложение в Notch из меню | Pro |

## A5. Способы вызова

| # | Feature (EN) | Что это | Plan |
|---|---|---|---|
| A40 | Trackpad pinch gesture | Щипок 3, 4 или 5 пальцами | Free |
| A41 | Spread to close | Разведение пальцев на тачпаде скрывает LaunchMe | Free |
| A42 | Hot corners | Любой из 4 углов экрана | Free |
| A43 | Hot key | Своё сочетание, можно отключить | Free |
| A44 | Notch Search shortcut | Свой шорткат для Notch Search | Pro |
| A44a | Full-screen player shortcut | Свой шорткат для полноэкранного плеера | Pro |
| A44b | Shortcut conflict check | Предупреждение, если сочетание уже занято | Free |

## A6. Поиск и инструменты

| # | Feature (EN) | Что это | Plan |
|---|---|---|---|
| A45 | App search | Поиск приложений | Free |
| A46 | Files search | Поиск файлов | Free |
| A47 | File context menu | Правый клик по найденному файлу открывает меню действий | Free |
| A47a | Show in Finder | Показать файл в Finder (также по обычному клику) | Free |
| A47b | Quick Look | Предпросмотр файла без открытия | Free |
| A47c | Copy File | Скопировать сам файл, чтобы вставить в Finder или чат | Free |
| A47d | Copy Name | Скопировать имя файла | Free |
| A47e | Copy Path | Скопировать полный путь | Free |
| A47f | Move to Trash | Удалить файл в Корзину прямо из поиска | Free |
| A47g | Search folders access | Выбор папок и дисков для поиска файлов (Grant Access) | Free |
| A48 | Search location | Строка поиска по центру или справа | Free |
| A49 | Search history | История с очисткой | Free |
| A50 | Calculator | Калькулятор в поиске, включая проценты | Free |
| A51 | Emoji & Symbols | Поиск emoji и символов | Free |
| A52 | Emoji pinned & recent | Закреплённые и недавние | Free |
| A53 | Clipboard history | История в строке поиска | Free |
| A54 | Clipboard categories | Recent, Images, Colors, Text, Links, Files, Code, Screenshots, Favorites | Free |
| A55 | Clipboard favorites | Сохранять нужное в избранное | Free |
| A56 | Clipboard screenshots | Скриншоты попадают в историю | Free |
| A57 | Clipboard code | Категория и превью кода | Free |
| A57a | Ask AI: instant answers | Статистика Mac, календарь, расчёты и конвертация; macOS 27+ и Apple Intelligence | Free |
| A57b | Ask AI: AI chat | ChatGPT, Apple Cloud и офлайн Apple On-Device; macOS 27+ и Apple Intelligence. Notch и данные Business / Breaks требуют соответствующих Pro-функций | Free |

## A7. Внешний вид

| # | Feature (EN) | Что это | Plan |
|---|---|---|---|
| A58 | Theme | Light, Dark, System | Free |
| A59 | Liquid Glass | Стеклянная тема, вкл/выкл | Free |
| A60 | Glass material | Tinted или Clear | Pro |
| A61 | Glass tint color | Свой оттенок стекла | Pro |
| A62 | Tint intensity | Интенсивность оттенка | Pro |
| A63 | Categories page glass | Стекло карточек категорий | Pro |
| A64 | System icon style | Dark, Light, Tinted, авто по системе | Free |
| A65 | Clear Colored Icons | Единый стиль стекла и цветных иконок | Pro |
| A66 | Hide titles | Скрыть подписи | Pro |
| A67 | Title color | Цвет подписей: Auto, Dark, Light | Free |
| A68 | Icon size | Размер иконок | Free |
| A68a | Grid size | Количество колонок и строк сетки | Free |
| A69 | Cell background | Подложка ячеек | Free |
| A70 | Reduce animation | Упрощённые анимации | Free |
| A71 | Snow | Падающий снег | Free |

## A8. Обои лаунчера

| # | Feature (EN) | Что это | Plan |
|---|---|---|---|
| A72 | Filled background | Сплошной фон | Free |
| A73 | Custom image wallpaper | PNG или JPG | Pro |
| A74 | Background blur | Размытие фона | Pro |
| A75 | Dynamic wallpaper | HEIC, меняется по Dark/Light | Pro |
| A76 | Live wallpaper | Видео MP4, MOV, AVI, MKV | Pro |
| A77 | Sun wallpaper | Небо от рассвета до ночи, Auto или ручное время | Pro |
| A78 | Weather wallpaper | Реальная погода в выбранном городе | Pro |
| A79 | Weather presets | Clear, Cloudy, Rain, Thunderstorm, Snow, время суток вручную | Pro |
| A80 | Music Wallpaper | Обложка трека становится фоном | Pro |
| A81 | LaunchMe wallpaper presets as launcher background | Обои LaunchMe (Dynamic: Light, Abstract, Rings) как фон основного окна | Pro |

## A9. Виджеты лаунчера (все Pro)

| # | Feature (EN) | Что это | Plan |
|---|---|---|---|
| A82 | Widget sizes | 2×2, 3×2, 2×3, 3×3 | Pro |
| A83 | Widget background | Glass (свой цвет стекла), Color, Gradient, Fluid, изображение, эффект зерна, скрыть фон | Pro |
| A84 | Music widget | Spotify и Apple Music | Pro |
| A85 | Music styles | Full Cover, Half Cover, Minimal, Vinyl, Minimal Art Color, Vinyl Art Color | Pro |
| A86 | Animated artwork | Анимированные обложки Apple Music и Spotify | Pro |
| A87 | Custom vinyl photo | Своя фотография на пластинке с кадрированием | Pro |
| A88 | Music accent color | Цвет акцента | Pro |
| A89 | Weather widget | Город, единицы °C/°F/Auto | Pro |
| A90 | Weather styles | Minimal, Compact, Detailed, Forecast, Panel, Almanac, Horizon, Bold, Story | Pro |
| A91 | Weather options | Цвет акцента, заполненные иконки, фон Horizon Dynamic/Dark/Light | Pro |
| A92 | Clock widget | Цвет циферблата, секунды | Pro |
| A93 | Clock styles | Flip, Classic, Dots, Modern, Minimal, Lens, Lens Squared, Mist, Ring, Disc, Orbit, Matrix | Pro |
| A94 | Calendar widget | Шрифт, цвет текста | Pro |
| A95 | Calendar styles | Date, Month, Classic, Modern, Minimal, Duo, Dots (прогресс месяца или года) | Pro |
| A96 | Calendar navigation | Переход по дням, открыть день или событие в Calendar | Pro |
| A97 | Pomodoro widget | Таймер фокуса | Pro |
| A98 | Image widget | Картинка с размером и масштабом | Pro |
| A99 | GIF widget | Свой GIF с размером и масштабом | Pro |
| A100 | Photo Shape | Фото в маске-форме, Auto или ручное выравнивание, zoom | Pro |
| A101 | Animations widget | Категории Cat, Dog, Tree, Christmas | Pro |
| A102 | Christmas animations | 25 новогодних: камин, снежные шары, Санта, олени, пряничный домик и другие | Pro |
| A103 | Lamp widget | Fire, Round Lamp, Square Lamp, Halo, Lava, Aurora | Pro |
| A104 | Lamp colors | Sunset, Rose, Violet, Ocean, Emerald, Ember | Pro |
| A105 | Affirmation widget | Свой текст, шрифт, выравнивание, адаптивный размер, цвет | Pro |
| A106 | Component widget | Базовый виджет с фоном | Pro |

## A10. Музыкальные плееры (все Pro)

| # | Feature (EN) | Что это | Plan |
|---|---|---|---|
| A107 | Full-screen music player | Полноэкранный плеер, вход из виджета или по шорткату | Pro |
| A107a | Animated Song Art | Анимированные обложки Spotify и Apple Music во всех музыкальных виджетах, плавающем и полноэкранном плеере | Pro |
| A108 | Artwork modes | Album cover, Auto, Vinyl, Particles | Pro |
| A109 | Vinyl styles | Standard Vinyl, Colored Vinyl, Waves | Pro |
| A110 | Particles | Частицы в такт музыке, светлый или тёмный фон | Pro |
| A111 | Glowing Beats | Свечение в такт: толщина, сила, цвета из обложки или свои | Pro |
| A112 | Glow modes | Off, Animated, Full, Music reactive | Pro |
| A113 | Vertical player style | Вертикальный стиль | Pro |
| A114 | Synced lyrics | Синхронный текст, переход по строке, прокрутка, размер текста | Pro |
| A115 | Floating desktop player | Плавающий плеер на рабочем столе | Pro |
| A116 | Floating player layouts | Compact, Squared, Vertical и все стили музыкального виджета | Pro |
| A117 | Floating player backgrounds | Как у Dock, Liquid Glass System, Clear, LaunchMe, Tinted Dark, Tinted Light | Pro |
| A118 | Above all windows | Поверх всех окон и полноэкранных приложений | Pro |
| A119 | Now Playing support | Любой источник Now Playing | Pro |

## A11. Spaces и Workflows (все Pro)

| # | Feature (EN) | Что это | Plan |
|---|---|---|---|
| A120 | Spaces | Отдельные окружения: раскладка, виджеты, обои, иконки, папки, Notch | Pro |
| A121 | Space icon & color | Emoji-иконка и цвет | Pro |
| A122 | Space hot key | Свой шорткат для переключения | Pro |
| A123 | Spaces auto switching | По времени суток и дням недели | Pro |
| A124 | Create from current or default | Создать из текущих настроек или с нуля | Pro |
| A125 | Spaces Themes export | Экспорт Space как темы и Share | Pro |
| A126 | Spaces Themes import | Импорт из файла, выбор: свои папки или из темы | Pro |
| A127 | Spaces Themes catalog | Установка готовых тем в один клик | Pro |
| A128 | Workflows | Запуск набора приложений одним кликом | Pro |
| A129 | Workflow folders | Открыть папки в Finder вместе с приложениями | Pro |
| A130 | Workflow launch interval | Интервал между запусками | Pro |
| A131 | Workflow icon | Emoji или своя картинка, цвет фона | Pro |

## A12. Общее

| # | Feature (EN) | Что это | Plan |
|---|---|---|---|
| A132 | 18 languages | Выбор языка в приложении | Free |
| A133 | Clean cache | Очистка кэша | Free |
| A134 | Diagnostics | Создание диагностического отчёта | Free |
| A135 | Help center | Справка из настроек | Free |
| A136 | What's New | Экран новых функций после обновления | Free |

---

# B. Dock

## B1. Основа (Free)

| # | Feature (EN) | Что это | Plan |
|---|---|---|---|
| B1 | LaunchMe Dock | Замена системного Dock | Free |
| B2 | Show / hide Dock shortcut | Быстро показать или скрыть | Free |
| B3 | Copy apps from macOS Dock | Перенести приложения из системного Dock | Free |
| B4 | Add application | Добавить любое приложение | Free |
| B5 | Add Finder folder | Папка Finder как стопка | Free |
| B6 | Add LaunchMe folder | Папка из лаунчера | Free |
| B7 | App folders in Dock | Группы приложений | Free |
| B8 | Drop file on app folder | Папка раскрывается, файл открывается нужным приложением | Free |
| B9 | Separators | Разделители | Free |
| B10 | Finder icon | Показать или скрыть, Show All Windows, Hide | Free |
| B11 | Downloads | Папка загрузок раскрывается из Dock снизу вверх | Free |
| B12 | Quick Look in folders | Предпросмотр и перетаскивание файлов | Free |
| B13 | Trash | Корзина: перетащить файл, Put Back, удалить навсегда, очистить | Free |
| B14 | Active apps folder | Папка запущенных приложений | Free |
| B15 | Active apps in Dock | Запущенные приложения прямо в Dock | Free |
| B16 | Quit all apps | Завершить все | Free |
| B17 | Minimized windows | Свёрнутые окна в Dock и восстановление | Free |
| B17a | Window previews on hover | Превью открытых окон приложения при наведении на иконку в Dock (выходит на этой неделе, в статьях пишем как существующую фичу) | Free (уточнить) |
| B18 | Handoff from iPhone | Handoff (экспериментально) | Free |
| B19 | Safari quick actions | New Window и New Private Window | Free |
| B20 | Multi-select | Выделить несколько приложений с Shift | Free |
| B21 | App & file names | Показ подписей приложений и отдельно файлов и папок | Free |

## B2. Позиция и размер (Free)

| # | Feature (EN) | Что это | Plan |
|---|---|---|---|
| B22 | Size | Масштаб Dock | Free |
| B23 | Maximum length | Максимальная длина | Free |
| B24 | Auto height | Автовысота | Free |
| B25 | Bottom distance | Отступ от нижнего края | Free |
| B26 | Scrolling | Прокрутка элементов, которые не помещаются | Free |
| B27 | Reveal from bottom edge | Автоскрытие и появление от края | Free |
| B28 | Floating position | Свободное положение, своё для каждого экрана | Free |
| B29 | Appear with system Dock | Плавающий Dock появляется вместе с системным | Free |
| B30 | Reset position | Сброс позиции | Free |
| B31 | Rounded screen corners | Радиус нижних углов экрана, скрытие на скриншотах и записях | Free |

## B3. Системный Dock и окна (Free)

| # | Feature (EN) | Что это | Plan |
|---|---|---|---|
| B32 | Auto-hide system Dock | Автоматически прятать системный Dock | Free |
| B33 | Keep system Dock hidden | Держать системный Dock скрытым | Free |
| B34 | Maximized windows: hide Dock | Прятать Dock при развёрнутом окне | Free |
| B35 | Maximized windows: limit height | Ограничивать высоту окна над Dock | Free |

## B4. Мониторы

| # | Feature (EN) | Что это | Plan |
|---|---|---|---|
| B36 | Display choice | Основной экран, выбранный или все экраны | Free |
| B37 | macOS Dock on main display | Системный Dock на главном экране, LaunchMe Dock на остальных | Free |
| B38 | Separate Dock Space per display | Свой Dock Space на каждом экране | Pro |

## B5. Внешний вид

| # | Feature (EN) | Что это | Plan |
|---|---|---|---|
| B39 | Glass style | Clear, Tinted, System | Free |
| B40 | Glass tint | Auto, Dark, Light | Free |
| B41 | Dark/Light mode sync | По системе или по настройкам LaunchMe | Free |
| B42 | Dock background mode | Liquid Glass, цвет или картинка | Pro |
| B43 | Dock background color | Свой цвет Dock | Pro |
| B44 | Dock background image | Своя картинка | Pro |
| B45 | Widgets background mode | Liquid Glass, цвет или картинка отдельно для виджетов | Pro |
| B46 | Widgets background color | Свой цвет виджетов | Pro |
| B47 | Widgets background image | Своя картинка для виджетов | Pro |
| B48 | Color palettes | 20 палитр: Lagoon & Apricot, Midnight Gold, Forest & Lime, Dusty Rose, Pistachio и другие | Pro |
| B49 | Palette by reference | Палитра из своей фотографии | Pro |
| B50 | Palette from current wallpaper | Подбор цветов под обои рабочего стола | Pro |
| B51 | Palette variants | Balanced, Dark, Soft с предпросмотром на Dock | Pro |
| B52 | Clear Colored Icons | Стиль иконок в Dock | Pro |
| B53 | Custom icons | Своя иконка приложения в Dock | Pro |
| B54 | Custom icons sync | Синхронизация своих иконок с лаунчером | Pro |
| B55 | Compact idle music | Сворачивать музыкальный виджет, когда музыка не играет | Pro |

## B6. Dock Spaces и пресеты (Pro)

| # | Feature (EN) | Что это | Plan |
|---|---|---|---|
| B56 | Dock Spaces | Разные наборы Dock | Pro |
| B57 | Create Dock Space | Создать новый Dock Space | Pro |
| B57a | Duplicate Dock Space | Скопировать существующий Dock Space | Pro |
| B58 | Reorder Spaces | Перетаскивание порядка | Pro |
| B59 | Switch with ⌘← / ⌘→ | Переключение клавишами при наведении | Pro |
| B60 | Two-finger swipe | Переключение жестом | Pro |
| B61 | Pull Dock edge to switch | Потянуть край Dock | Pro |
| B62 | Spaces UI on hover | Интерфейс Spaces при наведении | Pro |
| B63 | Assign Space to display | Space для конкретного экрана | Pro |
| B64 | Presets gallery | 30 готовых оформлений: Morning Tide, Midnight Focus, Developer, Deep Work, Glass Studio, Minimalist Black/White и другие | Pro |
| B65 | Workflows in Dock | Создание и запуск Workflows | Pro |

## B7. Виджеты Dock (все Pro)

| # | Feature (EN) | Что это | Plan |
|---|---|---|---|
| B66 | Widget gallery | Галерея с поиском и предпросмотром | Pro |
| B67 | Widget editor | Отдельный редактор у каждого виджета | Pro |
| B68 | Music widget | Spotify, Apple Music, любой Now Playing | Pro |
| B69 | Music Widget Styles | Compact, Full, с кнопками по наведению, Cover, Wide Cover, Album cover, Vinyl Adaptive (3 размера), Vinyl Customizable (3 размера) | Pro |
| B70 | Open floating player | Плавающий плеер из виджета Dock | Pro |
| B70a | Open full-screen player | Полноэкранный плеер из виджета Dock | Pro |
| B71 | Clock widget | 24-часовой формат, дата, часовой пояс | Pro |
| B72 | Clock variants | Compact, Standard, Minimal, Flip, Classic, Dots, Modern, Minimal Analog, Simple Squared, Lens, Lens Squared, Mist, Ring, Disc, Orbit, Matrix | Pro |
| B73 | World clocks | Несколько часов с разными часовыми поясами | Pro |
| B74 | Weather widget | Несколько городов | Pro |
| B75 | Weather variants | Temperature, Sky condition, Humidity, Wind, Minimal, Compact, Detailed, Forecast, Panel, Almanac, Dynamic, Horizon, Horizon Wide, Bold, Story | Pro |
| B76 | Weather details popover | Подробности по наведению | Pro |
| B77 | Calendar widget | Общие фильтры календарей с Notch | Pro |
| B78 | Calendar variants | Compact, Month Grid, Events, Agenda, Today, Split, Dots, Dots Medium, Dots Month | Pro |
| B79 | System monitor | CPU, RAM, Network, Temperature, Disk | Pro |
| B80 | System charts | Варианты с графиком для CPU, RAM, Network, Temperature | Pro |
| B81 | Top apps by CPU / RAM | Три самых нагружающих приложения по наведению | Pro |
| B82 | Pomodoro widget | Синхронизация с Notch | Pro |
| B83 | Pomodoro settings | Длительность фокуса и перерывов, сессии до длинного перерыва, автостарт, звук, громкость, статистика за день | Pro |
| B84 | Breaks widget | Напоминания о перерывах, размеры Small, Medium, Large | Pro |
| B85 | Breaks schedule | Рабочие часы, обед, дни недели, автоплан | Pro |
| B86 | Breaks reminders and full-screen rest | Настраиваемые напоминания, отложить или пропустить; полноэкранный отдых на подключённых дисплеях | Pro |
| B87 | Breaks statistics | Break Rhythm Score, время за компьютером, число и длительность перерывов, пропущенные; день, неделя, месяц, год; экспорт | Pro |
| B88 | Breaks + Pomodoro sync | Синхронизация с Pomodoro | Pro |
| B88a | Breaks in Ask AI | Статистика за неделю и советы для улучшения BRS; карточки в Notch и Dynamic Island | Pro |
| B89 | Background sounds | 16 звуков: шумы, Ocean, Rain, Stream, Fire, Night, Train, Rain on Roof и другие, громкость | Pro |
| B90 | Wallpaper widget: Dynamic | Обои рабочего стола Light, Abstract (17 стилей) и Rings, Auto каждый час или вручную, яркость, интенсивность | Pro |
| B91 | Glowing collections | Light, Abstract (17 стилей), Rings | Pro |
| B92 | Rings | Обои-кольца из своей картинки, размер кольца | Pro |
| B93 | GIF widget | Square, Wide, Panorama, позиционирование, фон | Pro |
| B94 | Animations: cats | 6 котов × 3 варианта (обычный, Christmas, Tree) | Pro |
| B95 | Animations: Christmas | 25 новогодних анимаций | Pro |
| B96 | Tool Bar (beta) | Аналог Touch Bar в Dock | Pro |
| B97 | Tool Bar app controls | Команды под активное приложение (Finder, Safari, Figma и др.) | Pro |
| B98 | Tool Bar system controls | Яркость, громкость, подсветка клавиатуры, Dark Mode, Focus | Pro |
| B99 | Tool Bar media | Управление воспроизведением | Pro |
| B100 | Tool Bar emoji | Вставка emoji в активное поле | Pro |
| B101 | Tool Bar color | Цветовые контролы, оттенок для Figma | Pro |
| B102 | Business widgets | См. раздел D | Pro |

---

# C. Notch / Dynamic Island (всё Pro)

## C1. Отображение

| # | Feature (EN) | Что это | Plan |
|---|---|---|---|
| C1 | Dynamic Notch | Нотч MacBook превращается в панель | Pro |
| C2 | Dynamic Island without notch | Island на экранах без нотча | Pro |
| C3 | Display on | Automatic, конкретный экран | Pro |
| C4 | Main + external at once | Одновременно на основном и внешнем экране | Pro |
| C5 | Top offset per display | Расстояние от верхнего края для каждого экрана | Pro |
| C6 | Touch display ready | Оптимизация для сенсорных MacBook Pro M5 | Pro |

## C2. Внешний вид и размер

| # | Feature (EN) | Что это | Plan |
|---|---|---|---|
| C7 | Background: Black | Чёрный | Pro |
| C8 | Background: Glass | Стекло: Clear или Black Glass | Pro |
| C9 | Background: Image | Своя картинка | Pro |
| C10 | Transparent Island | Прозрачный вариант | Pro |
| C11 | Compact height | Высота свёрнутого нотча | Pro |
| C12 | Compact width | Ширина свёрнутого нотча | Pro |
| C13 | Reset size | Сброс размеров | Pro |

## C3. Поведение

| # | Feature (EN) | Что это | Plan |
|---|---|---|---|
| C14 | Expand on hover / click | Раскрытие по наведению или клику | Pro |
| C15 | Haptic feedback | Тактильный отклик | Pro |
| C16 | Always show compact notch | Мини-нотч с обложкой и индикатором | Pro |
| C17 | Hide while gaming | Прятать при полноэкранной игре | Pro |
| C18 | Hide from screen capture | Не показывать на скриншотах и записях | Pro |

## C4. Idle-режим (компактный нотч)

| # | Feature (EN) | Что это | Plan |
|---|---|---|---|
| C19 | Idle: Playing | Обложка и эквалайзер | Pro |
| C20 | Idle: Weather | Погода в выбранном городе | Pro |
| C21 | Idle: Date & Time | Время с AM/PM и днём недели | Pro |
| C22 | Idle: Duo | Два индикатора сразу | Pro |
| C23 | Two activities at once | Например, музыка и таймер одновременно | Pro |

## C5. Виджеты и ярлыки

| # | Feature (EN) | Что это | Plan |
|---|---|---|---|
| C24 | Notch widgets | Те же виджеты, что в Dock и лаунчере | Pro |
| C25 | Widget size | Compact или Large | Pro |
| C26 | Apps in Notch | Приложения | Pro |
| C27 | Folders in Notch | Папки | Pro |
| C28 | Workflows in Notch | Workflows | Pro |
| C29 | Reorder blocks | Перестановка | Pro |
| C30 | Per-Space Notch | Свой нотч для каждого Space или общий для всех | Pro |
| C31 | Music widget in Notch | Плеер, стили с цветом из обложки | Pro |
| C32 | Drag music out of Notch | Вытащить плеер на рабочий стол | Pro |
| C33 | Lyrics in Notch | Синхронный текст | Pro |

## C6. Timer и Pomodoro

| # | Feature (EN) | Что это | Plan |
|---|---|---|---|
| C34 | Timer | Пресеты в минутах, круговой прогресс, пауза, отмена | Pro |
| C35 | Timer sounds | Выбор и предпросмотр звука | Pro |
| C36 | Pomodoro | Этапы, пропуск, перезапуск, сброс цикла | Pro |
| C37 | Pomodoro sync with Dock | Одна сессия в Dock и Notch | Pro |

## C7. Notch Search

| # | Feature (EN) | Что это | Plan |
|---|---|---|---|
| C38 | Notch Search | Поиск поверх любого окна, по умолчанию ⌘F | Pro |
| C39 | Search apps | Приложения | Pro |
| C40 | Search files | Файлы с постраничной выдачей | Pro |
| C41 | Search Apple Notes | По заголовку и тексту, сниппеты, запароленные исключаются | Pro |
| C42 | Calculator | Калькулятор с копированием | Pro |
| C43 | Recent apps | Недавние приложения до ввода запроса | Pro |
| C44 | Keyboard navigation | Управление клавиатурой | Pro |
| C45 | Result context menu | Правый клик по результату открывает меню действий | Pro |
| C45a | Open | Открыть приложение, файл или заметку | Pro |
| C45b | Open note in Notes | Открыть найденную заметку в Apple Notes | Pro |
| C45c | Copy | Скопировать результат | Pro |
| C45d | Copy path | Скопировать путь к файлу | Pro |
| C45e | Show in Finder | Показать файл в Finder | Pro |
| C45f | Result sections | Выдача по группам: Calculator → Applications → Notes → Files | Pro |
| C46 | Search exclusions | «Never show in search again» | Pro |

## C8. Notch Clipboard

| # | Feature (EN) | Что это | Plan |
|---|---|---|---|
| C47 | Notch Clipboard | История с карточками-превью | Pro |
| C48 | Categories | Images, Colors, Links, Text, Files, Code, Screenshots, Favorites | Pro |
| C49 | Reorder categories | Перетаскивание порядка | Pro |
| C50 | Code preview | Превью кода | Pro |
| C51 | History limits | Отдельные лимиты, в том числе для цветов | Pro |

## C9. Pocket

| # | Feature (EN) | Что это | Plan |
|---|---|---|---|
| C52 | Pocket | Временный карман для файлов | Pro |
| C53 | Multi-file selection | Выделение с Shift и ⌘, перетаскивание вместе | Pro |
| C54 | Remove Background | Прозрачный PNG | Pro |
| C55 | Convert images | Пакетная конвертация, например HEIC → JPEG | Pro |
| C56 | Images → PDF | Несколько изображений в один PDF | Pro |
| C57 | Images → GIF | GIF с длительностью кадра | Pro |
| C58 | PNG compression | Сжатие с оценкой и сравнением размера | Pro |
| C59 | AirDrop | Отправка из нотча | Pro |
| C60 | Archive | ZIP из файлов и папок | Pro |

## C10. Messages

| # | Feature (EN) | Что это | Plan |
|---|---|---|---|
| C61 | iMessage & SMS notifications | Входящие в нотче | Pro |
| C62 | Text reply | Ответ с emoji | Pro |
| C63 | Voice messages | Прослушать, записать, прослушать перед отправкой | Pro |
| C64 | Video messages | Записать круглое видео | Pro |
| C65 | Photos & videos | Открыть полученные медиа | Pro |
| C66 | Send files | Прикрепить файл | Pro |
| C67 | Replace system banners | Отключить системные баннеры Messages | Pro |

## C11. Уведомления

| # | Feature (EN) | Что это | Plan |
|---|---|---|---|
| C68 | Volume HUD | Громкость и mute | Pro |
| C69 | Brightness HUD | Яркость экрана | Pro |
| C70 | Keyboard backlight HUD | Подсветка клавиатуры | Pro |
| C71 | Battery & charging | Подключение, полная зарядка | Pro |
| C72 | Low battery warning | Свой порог, уведомление о Low Power Mode | Pro |
| C73 | Battery display | Скрыть подпись или процент | Pro |
| C74 | AirPods & Bluetooth | Подключение с анимацией и зарядом | Pro |
| C75 | Wi-Fi & network | Смена сети и потеря интернета | Pro |
| C76 | Downloads | Прогресс и завершение | Pro |
| C77 | Focus | Название, значок и цвет режима | Pro |
| C78 | Focus in compact notch | Луна вместо эквалайзера | Pro |
| C79 | Calendar events | События на ближайшие 2 часа, открыть событие или день | Pro |
| C80 | Calendar filters | Выбор календарей, общий с виджетами | Pro |
| C81 | App uninstalled | Иконка и освобождённое место | Pro |
| C82 | Timer & Pomodoro end | Сигнал окончания | Pro |
| C83 | Sales & Refunds | Платёжные уведомления (раздел D) | Pro |
| C84 | Per-notification toggles | Отдельный переключатель и превью для каждого типа | Pro |
| C85 | Persistent notifications | Остаются, пока их не закроешь | Pro |

---

# D. Business (Pro)

## D1. Провайдеры

| # | Feature (EN) | Что это | Plan |
|---|---|---|---|
| D1 | Paddle | Все метрики, включая Earnings после налогов и комиссий | Pro |
| D2 | Stripe | Все метрики | Pro |
| D3 | Polar | Все метрики | Pro |
| D4 | Dodo Payments | Все метрики, кроме Earnings | Pro |
| D5 | RevenueCat | Revenue, Orders, MRR, Active subs, Avg. order, New subs, Active trials, New trials | Pro |
| D6 | Read-only API keys | Минимальные права доступа (только чтение), ключи хранятся в macOS Keychain | Pro |

## D2. Метрики

| # | Feature (EN) | Plan |
|---|---|---|
| D7 | Revenue | Pro |
| D8 | Orders | Pro |
| D9 | MRR | Pro |
| D10 | Active subscriptions | Pro |
| D11 | Average order | Pro |
| D12 | Earnings | Pro |
| D13 | Refunds | Pro |
| D14 | New subscriptions | Pro |
| D15 | Canceled subscriptions | Pro |
| D16 | Active trials | Pro |
| D17 | New trials | Pro |
| D18 | Trial conversion | Pro |

## D3. Виджеты, дашборд, уведомления

| # | Feature (EN) | Что это | Plan |
|---|---|---|---|
| D19 | Business widget: Info | Сводка ключевых метрик для каждого провайдера | Pro |
| D20 | Business widget: Trend | График для каждого провайдера | Pro |
| D21 | Custom metric rows | Выбор метрик в виджете | Pro |
| D22 | Currency switch | Выбор валюты | Pro |
| D23 | Analytics dashboard | Основной график и карточки метрик с пояснениями | Pro |
| D24 | Reporting periods | Today, Yesterday, 7/28/30/90 дней, эта и прошлая неделя, этот и прошлый месяц, всё время | Pro |
| D25 | Period comparison | Сравнение с прошлым периодом | Pro |
| D26 | Sale notifications | Продажи в нотче | Pro |
| D27 | Renewal notifications | Продления | Pro |
| D28 | Refund notifications | Возвраты | Pro |
| D29 | Trial notifications | Старт, конверсия, отмена (отмены можно отключить) | Pro |
| D30 | Grouped events | Похожие события группируются | Pro |

---

# E. Платформа

| # | Feature (EN) | Что это | Plan |
|---|---|---|---|
| E1 | macOS 26 Tahoe & 27 Golden Gate | Поддерживаемые версии | — |
| E2 | Apple Silicon & touch MacBook Pro | Оптимизация под сенсорные MacBook Pro M5 Pro и M5 Max | — |
| E3 | Up to 3 Macs | Одна лицензия | Pro |
| E4 | Free trial | 7 дней (Yearly) | — |
| E5 | 14-day money back | Возврат | — |
| E6 | Local data | Данные обрабатываются локально | — |

# F. Чего пока нет (не писать как наше преимущество)

| Feature | Статус |
|---|---|
| iCloud Sync | Soon |
| AI-generated affirmations | Soon |
| Knock to launch | В коде есть, но выключено |

---

## Наборы строк для таблиц в статьях

Расширение текущих 20 строк `blog/data/comparison-data.json`. Под каждую категорию конкурентов берём свой набор и дополняем строками, которые есть у конкретного конкурента.

**Launchpad-конкуренты (~40 строк):** A1–A13, A17–A21, A24–A29, A33–A36, A40–A47, A50–A54, A58–A60, A64–A66, A68, A71, A73, A75–A78, A82, A84, A89, A92, A94, A107, A120, A123, A125, A128, B1, C1.

**Dock-конкуренты (~45 строк):** B1–B21 (основа), B22–B31 (позиция и размер), B32–B35 (окна), B36–B38 (мониторы), B39–B55 (внешний вид), B56–B65 (Spaces и пресеты), по одной строке на каждый тип виджета B68, B71, B74, B77, B79, B82, B84, B89, B90, B93, B94, B96, B102, плюс A1 (Launchpad-сетка) и C1 (Notch).

**Notch-конкуренты (~50 строк):** C1–C85 сжать до ключевых: C1, C2, C4, C7–C10, C14, C16–C18, C19–C23, C24, C26–C28, C30–C33, C34, C36, C38, C41, C47, C52, C54–C60, C61–C66, C68–C77, C79, C81, C83, плюс A1 (лаунчер) и B1 (Dock).

**Business-конкуренты (~25 строк):** D1–D5 (каждый провайдер), D7–D18 (каждая метрика), D19–D30, плюс B1 и C1 (виджет живёт в Dock и Notch).
