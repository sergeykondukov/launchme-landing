/** Ask AI marketing page. Product facts: docs/ask-ai-features.md in LaunchpadApp. */
import fs from 'node:fs';
import { getFooterMarkup } from './shared-footer.mjs';
import { DMG_PATH } from './site-config.mjs';
const title = 'Ask AI for Mac: Instant Answers & AI Chat | LaunchMe';
const description = 'Ask AI in LaunchMe brings instant Mac, calendar and business answers together with AI chat, files and images in your Notch, Dock or a dedicated window.';
const url = 'https://launchmeapp.com/ask-ai/';
const esc = s => s.replaceAll('&', '&amp;').replaceAll('<', '&lt;').replaceAll('"', '&quot;');
const media = (id, kind, brief, ratio='16:10') => `<figure class="ask-media" id="media-${id}" data-media-slot="${id}"><span>${kind} · ${ratio}</span><figcaption>${brief}</figcaption></figure>`;
const heading = (label, h, p) => `<div class="dock-heading"><p class="dock-eyebrow">${label}</p><h2>${h}</h2><p>${p}</p></div>`;
const card = (h,p) => `<article class="lm-card ask-detail"><div class="lm-card__content"><h3 class="lm-card__subtitle">${h}</h3><p>${p}</p></div></article>`;
const faq = [
 ['What is Ask AI in LaunchMe?', 'Ask AI combines instant answers about your Mac, calendar, connected business services and breaks with AI chat. Use it in the Notch, Dock or a dedicated window. Instant answers are handled on your Mac without an AI model.'],
 ['What do I need to use Ask AI?', 'Ask AI requires macOS 27 or later with Apple Intelligence. On older macOS versions, its settings are disabled with a notice.'],
 ['Which AI models can I choose?', 'Choose ChatGPT through Apple Intelligence, Apple Cloud, Apple Cloud Pro or Apple On-Device. Cloud models require internet. Apple On-Device works offline and needs no setup. Each answer is labelled with the model used.'],
 ['Do I need an API key or a ChatGPT account?', 'No API key or account is needed. Add the bundled shortcuts once in LaunchMe Settings for ChatGPT and the Cloud models, then use Test connection. For ChatGPT, also enable the ChatGPT extension in Apple Intelligence settings.'],
 ['What stays on my Mac?', 'Instant answers are processed on your Mac. Chat history is stored locally and is not synced to ChatGPT history. Nothing is sent while you type. For AI questions, the sent question and earlier messages in that chat go to the selected model; a consent prompt names the destination before your first question.'],
 ['Can Ask AI use my business data?', 'Yes, for connected Stripe, Paddle, Polar, Dodo Payments and RevenueCat services. Instant answers show real metrics and charts. For business analysis questions, the AI receives a summary of your figures, with a notice when using a cloud model. Unrelated questions do not include business figures.'],
 ['Which files can I attach?', 'Attach text, PDF, Word and RTF documents, or images, through the window or Dock. Scanned PDFs and photos of text use on-device text recognition. Images are sent to the model as pictures. The limit is 25 MB per file; unreadable files show a reason for rejection.'],
 ['Does Ask AI support other languages?', 'Ask AI supports 18 languages. Instant answers understand different word orders and phrasings, and example questions and the list of available actions appear in your language.']
];
const schema = {'@context':'https://schema.org','@graph':[
 {'@type':'WebPage','@id':url+'#webpage',url,name:title,description,inLanguage:'en',isPartOf:{'@id':'https://launchmeapp.com/#website'},about:{'@type':'SoftwareApplication',name:'LaunchMe',operatingSystem:'macOS',url:'https://launchmeapp.com/'}},
 {'@type':'BreadcrumbList',itemListElement:[{'@type':'ListItem',position:1,name:'Home',item:'https://launchmeapp.com/'},{'@type':'ListItem',position:2,name:'Ask AI',item:url}]},
 {'@type':'FAQPage',mainEntity:faq.map(([name,text])=>({'@type':'Question',name,acceptedAnswer:{'@type':'Answer',text}}))}
]};
const html = `<!DOCTYPE html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>${esc(title)}</title><meta name="description" content="${esc(description)}">
<link rel="canonical" href="${url}">
<meta property="og:type" content="website"><meta property="og:site_name" content="LaunchMe"><meta property="og:locale" content="en_US">
<meta property="og:title" content="${esc(title)}"><meta property="og:description" content="${esc(description)}"><meta property="og:url" content="${url}">
<meta property="og:image" content="https://launchmeapp.com/images/website-preview.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="LaunchMe for Mac">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="${esc(title)}"><meta name="twitter:description" content="${esc(description)}"><meta name="twitter:image" content="https://launchmeapp.com/images/website-preview.jpg"><meta name="twitter:image:alt" content="LaunchMe for Mac">
<link rel="icon" href="/images/favicon.ico"><link rel="stylesheet" href="/css/style.css"><link rel="stylesheet" href="/css/dock.css"><link rel="stylesheet" href="/css/ask-ai.css"><link rel="stylesheet" href="/css/cookie-consent.css">
<script src="/js/cookie-consent.js" defer></script><script src="/js/accordion.js" defer></script>
<script type="application/ld+json">${JSON.stringify(schema,null,2)}</script>
<noscript><style>.accordion-panel[hidden]{display:block!important}</style></noscript>
</head><body class="dock-page ask-page">
<header class="lp-header"></header>
<main id="main">
<section class="dock-hero container ask-hero">
<p class="dock-hero__brand"><img src="/images/askai/ask-ai-logo.png" width="48" height="48" alt="Ask AI icon">Ask AI</p>
<h1>Your Mac has answers.<br>Just ask.</h1>
<p class="ask-lead">Ask AI in LaunchMe brings instant answers and AI chat to your Mac. Check your storage, find a calendar event, understand your business figures or work through an idea from your Notch, Dock or a dedicated window.</p>
<a class="lp-btn lp-btn--lg" href="${DMG_PATH}" data-ga="direct-dmg" data-ga-area="ask-ai-hero">Download for macOS</a>
<p class="ask-requirements">Ask Ai requires macOS 27+ and Apple Intelligence.</p>
${media('hero','IMAGE','Общий вид Ask AI на Mac: окно чата по центру, компактный чат в Notch и капсула над иконкой Dock. Показать три точки входа на одном рабочем столе.','16:9')}
</section>
<section class="container ask-section">
${heading('ONE PLACE TO ASK','Quick facts. Room for bigger questions.','Get a direct answer from your Mac, or choose an AI model when you need help writing, translating, explaining or exploring an idea.')}
<div class="dock-grid">
${card('Instant answers. No AI needed.','Ask about disk space, CPU usage, calendar events, business metrics or your break rhythm. LaunchMe handles these answers on your Mac and shows useful cards, figures and actions.')}
${card('A conversation that keeps up.','Ask follow-up questions without starting over. Switch between ChatGPT, Apple Cloud, Apple Cloud Pro and Apple On-Device from the model menu, with every answer labelled.')}
</div></section>
<section class="container ask-section">
${heading('NOTCH · DOCK · WINDOW','Right where you are.','The same instant answers and cards, in a compact chat or a full window. Start small and expand when you need more room.')}
<div class="ask-places">
${[['notch','From the Notch','Press ⌘F to open search, then Tab to switch to Ask AI. Ask follow-ups, change models or expand the conversation into a window. Press ⌘F a second time to dictate.','Короткое видео: ⌘F открывает поиск в Notch, Tab включает Ask AI, ввод вопроса и мгновенная карточка, затем разворачивание чата в окно.'],['dock','From the Dock','Hover over the Ask AI icon and start typing into the capsule above it. Press Return to send, or drop a file on the icon to ask about it.','Короткое видео: наведение на иконку Ask AI в Dock, ввод без клика, Return, раскрытие чата. Затем отдельным действием показать перетаскивание PDF на иконку.'],['window','A window for the whole conversation','Open Ask AI from the app grid, Dock or search. Keep conversations organised, attach files and give longer questions more room.','Скриншот окна Ask AI: боковая панель чатов, открытый диалог с таблицей и ссылками, меню выбора модели.']].map(([id,h,p,b])=>`<article>${media(id,id==='window'?'IMAGE':'VIDEO',b)}<h3>${h}</h3><p>${p}</p></article>`).join('')}
</div></section>
<section class="container ask-section">
${heading('INSTANT ANSWERS','Less searching. More knowing.','Ask in your own words. Instant answers work across 18 languages, with cards that help you take the next step.')}
<div class="dock-grid">
${card('Know what your Mac is doing.','Check free and total disk space, biggest folders and largest files, then click to open Finder. See memory and CPU usage with top apps, or find apps you have not opened in a long time. Live usage updates stop when the card is hidden.')}
${card('Make time for what matters.','Find events for today, tomorrow or a weekday. Type “Add a call with Anna on Monday at 3 pm” and add the event with one click. LaunchMe asks for Calendar access when needed.')}
${card('Numbers, dates and exchange rates.','Calculate percentages, convert units or ask how many days remain until a date. Check currency conversions and prices for BTC, ETH, USDT, TON, SOL, XRP, LTC and DOGE. Rate cards show their date and use the last known rates offline.')}
${card('Understand your break rhythm.','Check breaks taken, work time, rest time, skipped breaks and your Break Rhythm Score for a chosen period. Ask the AI for advice based on those figures or compare your weeks.')}
</div>
${media('instant','IMAGE','Четыре реальные карточки мгновенных ответов: свободное место на диске, CPU с приложениями, событие календаря и курс валюты с датой. Вопрос пользователя виден рядом с каждой карточкой.')}
<p class="ask-note">Not sure where to begin? Ask “What can you do for me?” for a grouped, clickable list in your language. Business suggestions appear for connected services.</p>
</section>
<section class="container ask-section">
${heading('YOUR BUSINESS, IN CONTEXT','From “how much?” to “why?”','Connect Stripe, Paddle, Polar, Dodo Payments or RevenueCat through LaunchMe Business widgets. Ask for one service or get an overview across your connected services.')}
${media('business','VIDEO','Ввести вопрос о выручке за 30 дней → показать карточку с суммой, изменением и графиком → спросить о тренде → показать AI-ответ и live-карточку → открыть полный dashboard кликом. Использовать демонстрационные данные.','16:9')}
<div class="dock-grid">
${card('The figures you actually need.','Ask about revenue, orders, MRR, active subscriptions, average order, net earnings, refunds, new subscriptions, cancellations, active trials, new trials and trial conversion. Choose from 11 periods, from today to all time; the default is 30 days.')}
${card('Analysis grounded in your figures.','Ask “why”, compare periods or explore trends. The AI receives a summary of your business figures and adds a live card from real data below its answer. Follow-ups keep those figures in context; Apple On-Device receives a shorter summary and tells you so.')}
</div><p class="ask-note">Cards show the figure, change from the previous period and a chart. Click to open the dashboard for that period. If a named service is not connected, Ask AI shows how to connect it.</p>
</section>
<section class="container ask-section">
${heading('CHOOSE YOUR MODEL','One menu. Different ways to think.','Use ChatGPT through Apple Intelligence, Apple Cloud or Apple Cloud Pro through Private Cloud Compute, or Apple On-Device on your Mac.')}
${media('models','IMAGE','Открытое меню моделей с ChatGPT, Apple Cloud, Apple Cloud Pro и Apple On-Device. В чате видна подпись модели под ответом.')}
<div class="dock-grid">
${card('Offline when you need it.','Apple On-Device runs on your Mac, works offline and needs no setup. Cloud models need an internet connection. Switch models at any time in the Notch, Dock or window.')}
${card('No API key. No account.','For ChatGPT and Cloud models, add the bundled shortcuts once in Settings and use Test connection. ChatGPT also needs its extension enabled in Apple Intelligence settings.')}
</div></section>
<section class="container ask-section">
${heading('FILES · IMAGES · VOICE','Bring more to the conversation.','Attach a document, ask about a picture or speak your question. Keep the answer in the same conversation.')}
<div class="dock-grid">
<article class="lm-card ask-detail">${media('files','VIDEO','Перетащить PDF в окно, задать вопрос по документу и показать структурированный ответ. Отдельно показать распознавание текста со скана.')}<div class="lm-card__content"><h3 class="lm-card__subtitle">Drop it in. Ask about it.</h3><p>Attach text, PDF, Word, RTF or images in the window, through the paperclip or by dropping them on the Dock icon. Scanned PDFs and photos of text use on-device recognition. Up to 25 MB per file.</p></div></article>
<article class="lm-card ask-detail">${media('images','IMAGE','Image chat с результатом Image Playground и действиями Save… / Show in Finder. Показать сохранённые изображения в истории.')}<div class="lm-card__content"><h3 class="lm-card__subtitle">Make room for pictures.</h3><p>Picture requests open Image Playground. Start an Image chat to get a picture with every answer, keep pictures in your history and save them or show them in Finder.</p></div></article>
${card('Say it out loud.','Use the microphone in the Notch, Dock or window. Dictation uses on-device speech recognition and stops after silence. In the Notch, press ⌘F twice to start.')}
${card('Answers you can work with.','Read headings, lists, tables and clickable links. Addresses include Apple Maps and Google Maps buttons. Copy an answer, stop generation or retry when you choose; retries are never automatic.')}
</div></section>
<section class="container ask-section">
${heading('A LITTLE MORE ORGANISED','Keep the conversations worth keeping.','Your chat history stays on your Mac, survives relaunch and holds up to 100 conversations. Delete any chat whenever you like.')}
${media('history','IMAGE','Окно с боковой панелью: закреплённые чаты, цветные метки, пользовательские секции, группы Today / Yesterday / Previous 7 Days / Older. Внизу диалога показать context meter и Compact.')}
<div class="dock-grid">
${card('Find your thread.','Search chats, pin favourites, choose from eight tag colours and drag conversations into custom sections. Rename, collapse or delete sections, or hide the sidebar for a quieter view.')}
${card('A fresh start, one shortcut away.','Press ⌘N for a new chat in the window. Use ⌘Return to ask in a new chat from the window, Notch or Dock. The context meter shows tokens used and left; Compact summarises earlier messages to free context.')}
</div><p class="ask-note">Choose a regular chat, a Business chat focused on your figures with suggested questions per service, or an Image chat. Add Ask AI to folders or the Dock, rename it, choose a custom icon or hide it in the app grid.</p>
</section>
<section class="container ask-section">
${heading('PRIVACY','You choose when to send.','Nothing is sent while you type. Before your first question, a consent prompt names where it will go.')}
<div class="dock-grid">
${card('Local answers. Local history.','Instant answers never leave your Mac. Chat history is saved locally and is not synced to ChatGPT history. Apple On-Device also answers offline on your Mac.')}
${card('Context you choose to share.','AI requests include your sent question and earlier messages in that chat. Your clipboard, windows and unattached files are not sent. Business figures are included only for business questions, with a notice for cloud models.')}
</div></section>
<section class="container ask-section" aria-labelledby="ask-setup"><div class="dock-heading"><h2 id="ask-setup">Ready for your first question?</h2><p>Set up Ask AI in LaunchMe Settings, then start wherever feels natural.</p></div>
<ol class="ask-steps"><li><h3>Check the requirements.</h3><p>Use LaunchMe on macOS 27+ with Apple Intelligence.</p></li><li><h3>Choose your model.</h3><p>Apple On-Device needs no setup. For ChatGPT and Cloud models, add the bundled shortcuts in Settings and test the connection. Enable the Apple Intelligence ChatGPT extension if you choose ChatGPT.</p></li><li><h3>Ask away.</h3><p>Open the window, hover over the Dock icon or press ⌘F then Tab in the Notch. Try “What can you do for me?” to explore available actions.</p></li></ol>
${media('setup','IMAGE','Страница Ask AI в LaunchMe Settings: добавление shortcuts и кнопка Test connection. Снять на поддерживаемой macOS с включённым Apple Intelligence.')}
</section>
<section id="faq" class="section faq faq--cards"><div class="container"><h2 class="section-title">Ask AI questions, answered.</h2><div class="accordion" data-accordion>${faq.map(([q,a],i)=>`<div class="accordion-item"><button id="ask-q-${i}" class="accordion-trigger" aria-expanded="false" aria-controls="ask-a-${i}">${q}</button><div id="ask-a-${i}" class="accordion-panel" role="region" aria-labelledby="ask-q-${i}" hidden><p>${a}</p></div></div>`).join('')}</div></div></section>
<section class="container ask-section">${heading('EXPLORE LAUNCHME','More of your Mac, together.','Discover the other parts of your LaunchMe workspace.')}<div class="ask-related">${[['/notch/','Notch','Widgets, live activities and quick actions at the top of your screen.'],['/dock/','Dock','Apps, files, folders and widgets in a Dock you can make your own.'],['/music/','Music','Music widgets and an immersive full screen player.']].map(([href,h,p])=>`<a class="lm-card ask-detail" href="${href}"><div class="lm-card__content"><h3 class="lm-card__subtitle">${h} →</h3><p>${p}</p></div></a>`).join('')}</div></section>
<section class="section cta"><div class="container"><div class="cta-pill"><div class="cta-pill__left"><h2 class="cta-pill__title">Your next question.<br>One step closer.</h2><a class="lp-btn lp-btn--lg" href="${DMG_PATH}" data-ga="direct-dmg" data-ga-area="ask-ai-bottom">Download for macOS</a></div><img class="cta-pill__icon" src="/images/logo-icon.png" alt="LaunchMe app icon" loading="lazy"></div></div></section>
</main>${getFooterMarkup().replaceAll("—", "-").replaceAll("–", "-")}
</body></html>`;
fs.mkdirSync(new URL('../ask-ai/',import.meta.url),{recursive:true});
fs.writeFileSync(new URL('../ask-ai/index.html',import.meta.url),html);
console.log('Built ask-ai/index.html');
