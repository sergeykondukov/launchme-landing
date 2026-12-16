# Workflow showcase

Компонент на основе секции Notch «Just drag and drop file». Общая разметка: `scripts/workflow-showcase-markup.mjs`, стили: `css/dock.css` и `css/workflow-showcase.css`, переключение: `js/dock.js`. Анимация раскрытия кнопок и смены сцены та же, что у Notch. Поддерживает несколько независимых секций на странице.

```js
import { workflowShowcase } from './workflow-showcase-markup.mjs';
workflowShowcase({
  id: 'unique-section',
  eyebrow: 'AskAi WINDOW',
  headline: ['Manage all your chats', 'in AskAi window'],
  items: [
    { id: 'pictures', label: 'Image Playground', description: 'Temporary description.',
      image: { src: '/images/askai/slides/askai-image-playground-slide.png', alt: 'Image Playground in AskAi' } },
    { id: 'next', label: 'Next feature', placeholder: 'Описание будущего скриншота.' },
  ],
});
```

Изображения для сцены: 1121 × 754, без прозрачных полей. Для каждого пункта можно передать image либо placeholder. Заголовки, подписи и описания передаются обычным текстом. id секции должен быть уникальным; id пунктов должны различаться внутри секции. Тексты временных описаний блока AskAi находятся в `scripts/ask-ai-design.mjs`.
