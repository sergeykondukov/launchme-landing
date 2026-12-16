# Marketing card components

Общие карточки с фоновым изображением на всю площадь и текстом поверх. Образцы: Battery (квадратная), Messages / Open received (вертикальная), Listen voice messages (горизонтальная) на странице Notch. Радиус на компьютере наследуется от `.lm-card` (50 px), на мобильном 24 px, как у Notch. Анимация появления используется из `js/sections.js`.

| Компонент | size | Пропорции |
| --- | --- | --- |
| verticalCard | vertical | 508 × 806 |
| squareCard | square | 544 × 544 |
| horizontalCard | horizontal | По изображению; запасной размер 1046 × 475 |

Подключите `/css/style.css`, затем `/css/marketing-cards.css`. Для появления при прокрутке подключите `/js/sections.js`.

```js
import { verticalCard, squareCard, horizontalCard } from './marketing-card-markup.mjs';

const cards = `<div class="marketing-card-grid">
  ${verticalCard({
    eyebrow: 'BUSINESS',
    headline: ['AskAi about your Sales,', 'MRR, Subscriptions and more'],
    image: {
      src: '/images/askai/cards/askai-card-business.png',
      alt: 'AskAi business overview with Paddle and Polar revenue, MRR and orders',
    },
  })}
  ${squareCard({
    eyebrow: 'EXCHANGE RATES',
    headline: ['Any currency', 'Just ask'],
    placeholder: 'Скриншот конвертации валют в Notch.',
    id: 'currency',
  })}
  ${horizontalCard({
    eyebrow: 'PRESS YOUR SEARCH SHORTCUT AGAIN TO ACTIVATE VOICE DICTATION',
    image: {
      src: '/images/askai/cards/askai-card-voice.png',
      alt: 'Voice dictation in the Notch with AskAi available actions',
    },
  })}
</div>`;
```

`headline`: строка или массив строк с переносами. Текст и атрибуты экранируются, HTML передавать не нужно. `image` необязателен: без него показывается серый плейсхолдер с описанием `placeholder`. `tone` задаёт цвет текста: `light` (белый, по умолчанию с изображением) или `dark` (по умолчанию без изображения). Горизонтальная карточка занимает обе колонки. Вертикальная и квадратная сохраняют пропорции на мобильном. Горизонтальная с изображением имеет естественную высоту картинки без обрезки. Указывайте реальные width и height изображения, если они отличаются от запасного размера.

Для динамического выбора варианта используйте `marketingCard({size, ...})`. Размеры экспортируются как `MARKETING_CARD_SIZES`. На AskAi общий компонент используется для всех карточек с медиа, включая пять готовых изображений и оставшиеся плейсхолдеры.

### Прозрачные поля экспорта

Для PNG с прозрачной рамкой передайте `image.inset` в пикселях исходника. Например, у пяти изображений AskAi `inset: 13`. Компонент исключает рамку из отображаемого полотна, не изменяя исходный файл; скругление задаёт сама карточка. Для горизонтальной карточки высота рассчитывается по полотну без рамки. Не задавайте inset для изображений без полей.
