import { workflowShowcase } from './workflow-showcase-markup.mjs';
import { marketingCard } from './marketing-card-markup.mjs';
import fs from 'node:fs';
export function renderAskDesign({DMG_PATH,faq}) {
const dock=fs.readFileSync(new URL('../dock/index.html',import.meta.url),'utf8');
const paddle=fs.readFileSync(new URL('../features/paddle-widget/index.html',import.meta.url),'utf8');
const device=paddle.match(/  <div class="feature-device container"[\s\S]*?\n  <div class="feature-copy/)[0].split('\n  <div class="feature-copy')[0].replace('Paddle Widget for Mac preview in a MacBook Pro','AskAi preview in a MacBook Pro')
 .replace('/images/features-own-page/paddle-widget/features-mb-paddle.mp4','/images/askai/video/askai-top-video%E2%80%932000.mp4')
 .replace('Paddle Widget for Mac screen recording','AskAi in the Notch and Dock on Mac')
 .replace('<div class="feature-device__placeholder" aria-hidden="true"></div>','<img class="feature-device__poster" src="/images/askai/video/askai-top-video-poster.jpg" width="1280" height="828" alt="AskAi in the Notch and Dock on Mac" fetchpriority="high">')
 .replace('<video class="feature-device__video" width="3456" height="2234"','<video class="feature-device__video" poster="/images/askai/video/askai-top-video-poster.jpg" width="1280" height="828"');
const section=(id)=>dock.match(new RegExp(`<section id="${id}"[\\s\\S]*?</section>`))[0];
const ph=(id,brief,cls='')=>`<figure class="ask-media ${cls}" data-media-slot="${id}"><figcaption>${brief}</figcaption></figure>`;
const head=(label,h,p='')=>`<div class="dock-heading"><p class="dock-eyebrow">${label}</p><h2>${h}</h2>${p?`<p>${p}</p>`:''}</div>`;
const cardImages = {
 plugin: ['gpt-plugin-apps',1121,508,'LaunchMe and ChatGPT app icons connected by two arrows',0],
 'plugin-icons': ['gpt-plugin-icons',1121,754,'LaunchMe app grid with custom icons created through the ChatGPT Plugin',0],
 business: ['business',570,890,'AskAi business overview with Paddle and Polar revenue, MRR and orders'],
 breaks: ['breaks',570,890,'AskAi work time and break rhythm statistics'],
 dictation: ['voice',1147,534,'Voice dictation in the Notch with AskAi available actions'],
 rates: ['currency',570,570,'Currency conversion from Thai baht to US dollars in AskAi'],
 calculate: ['calculate',570,570,'AskAi converting pounds to kilograms'],
 cpu: ['cpu',544,864,'AskAi CPU usage card showing CPU load and the apps using the most CPU',0],
 storage: ['disk',544,864,'AskAi storage card showing free disk space and folders by size',0],
 memory: ['memory',544,864,'AskAi memory card showing used RAM and memory usage by app',0],
 temperature: ['temperature',544,864,'AskAi Mac temperature card showing CPU temperature, sensors and fan speeds',0]
};
const tile=(id,label,h,brief,cls='')=>{
 const asset=cardImages[id];
 return marketingCard({
  size: cls.includes('tall') ? 'vertical' : cls.includes('wide') ? 'horizontal' : 'square',
  eyebrow: label,
  headline: h ? h.split('<br>') : [],
  image: asset ? {src: `/images/askai/cards/askai-card-${asset[0]}.png`, width: asset[1], height: asset[2], inset: asset[4] ?? 13, alt: asset[3]} : undefined,
  placeholder: brief,
  id
 });
};
const info=(h,p)=>`<article class="lm-card ask-detail"><div class="lm-card__content"><h3 class="lm-card__subtitle">${h}</h3><p>${p}</p></div></article>`;
const list=(h,lines,intro='',end='')=>`<article class="lm-card ask-question"><h3>${h}</h3>${intro?`<p>${intro}</p>`:''}<ul>${lines.map(x=>`<li>${x}</li>`).join('')}</ul>${end?`<p>${end}</p>`:''}</article>`;
return `<main>
<section class="dock-hero container ask-hero"><p class="dock-hero__brand"><img src="/images/askai/ask-ai-logo.png" width="48" height="48" alt="AskAi icon">AskAi</p><h1>Just ask.<br>LaunchMe has answers.</h1><p class="ask-lead">AskAI in LaunchMe brings instant answers and AI chat to your Mac. Check your storage, find a calendar event, understand your business figures or work through an idea from your Notch, Dock or a dedicated window.</p><a class="lp-btn lp-btn--lg" href="${DMG_PATH}" data-ga="direct-dmg" data-ga-area="ask-ai-hero">Download for macOS</a><p class="ask-requirements">AskAi requires macOS 27+ and Apple Intelligence.</p></section>
${device}
<section class="container ask-section ask-opening"><div class="dock-grid">
${tile('business','BUSINESS','AskAi about your Sales,<br>MRR, Subscriptions and more','Карточка Business: вопрос о бизнесе и обзор выручки, MRR и заказов по подключённым сервисам.','ask-visual--tall')}
${tile('breaks','BREAKS','How long did you work<br>today, or this week?','Карточка Breaks с результатами рабочего времени и Break Rhythm Score.','ask-visual--tall')}
${tile('dictation','PRESS YOUR SEARCH SHORTCUT AGAIN TO ACTIVATE VOICE DICTATION','','Широкая карточка: голосовая диктовка в Notch, активный микрофон и ответ на вопрос What can you do?','ask-visual--wide')}
${tile('rates','EXCHANGE RATES','Any currency<br>Just ask','Конвертация 231 THB в USD в поиске Notch.')}
${tile('calculate','CALCULATE AND CONVERT','Use simple words to ask.<br>Get quick answers','Конвертация 125 lbs в kg в поиске Notch.')}
</div></section>
<section class="container ask-section">${head('INSTANT ANSWERS','Less searching. More knowing.','Ask in your own words. Instant answers work across 18 languages<br>with cards that help you take the next step.')}<div class="dock-grid">
${info('Know what your Mac is doing.','Check free and total disk space, biggest folders and largest files, then click to open Finder. See memory and CPU usage with top apps, or find apps you have not opened in a long time.')}
${info('Make time for what matters.','Find events for today, tomorrow or a weekday. Type “Add a call with Anna on Monday at 3 pm” and add the event with one click. LaunchMe asks for Calendar access when needed.')}
${info('Numbers, dates and exchange rates.','Calculate percentages, convert units or ask how many days remain until a date. Check currency conversions and prices for BTC, ETH, USDT, TON, SOL, XRP, LTC and DOGE. Rate cards show their date and use the last known rates offline.')}
${info('Understand your break rhythm.','Check breaks taken, work time, rest time, skipped breaks and your Break Rhythm Score for a chosen period. Ask the AI for advice based on those figures or compare your weeks.<br><a class="ask-inline-link" href="/features/breaks/">Learn more about Breaks</a>')}
</div></section>
<section class="container ask-section">${head('SYSTEM STATS','CPU. Storage. Memory.<br>Just Ask')}<div class="dock-grid">${[['cpu','CPU usage'],['storage','Disk usage'],['memory','Memory usage'],['temperature','Mac Temperature']].map(([id,h])=>tile(id,'SYSTEM STATS',`Ask about your<br>${h}`,`Карточка ${h}: запрос в Notch и развёрнутый ответ с показателями и списком приложений или датчиков.`,'ask-visual--tall')).join('')}</div></section>
${workflowShowcase({
 id:'askai-window', eyebrow:'AskAi WINDOW', headline:['Manage all your chats','in AskAi window'],
 items:[
  {id:'playground',label:'Image Playground',description:'Create images with Apple Intelligence Image Playground. Results will be saved locally on your device.',image:{src:'/images/askai/slides/askai-image-playground-slide.png',alt:'Image Playground in AskAi creating a frog illustration'}},
  {id:'icons',label:'Generate Icons For Apps',description:'Create an app icon with Apple Intelligence Image Playground and apply it to any app right from your chat. The background will be removed automatically.',image:{src:'/images/askai/slides/askai-generate-icons-for-apps-slide.png',alt:'Custom app icon generation in AskAi'}},
  {id:'business',label:'Business AI',description:'Connect Paddle, Polar, Stripe, Dodo Payments or RevenueCat through Business widgets, then ask about your data. AskAi is already prepared.',image:{src:'/images/askai/slides/askai-business-slide.png',alt:'Business chat and metrics in AskAi'}},
  {id:'colors',label:'Mark Chat With Color',description:'Too many chats in the list? Mark them with colors so you can easily navigate through the list.',image:{src:'/images/askai/slides/askai-mark-chat-color-slide.png',alt:'Color tags for chats in the AskAi sidebar'}},
  {id:'sections',label:'Sections',description:'Create sections and move chats there for better organization.',image:{src:'/images/askai/slides/askai-sections-slide.png',alt:'Custom chat sections in the AskAi sidebar'}}
 ]
})}
<section class="container ask-section">${head('NOTCH · DOCK · WINDOW','Right where you are.','The same instant answers and cards, in a compact chat or a full window. Start small<br>and expand when you need more room.')}<div class="ask-places">${[['notch','Notch and Dynamic Island.','Press ⌥Space to open search, then Tab to switch to AskAi. Press ⌥Space a second time to dictate. Ask follow-ups, change models or expand the conversation into a window.'],['dock','Dock.','Hover over the AskAi icon and start typing into the capsule above it. Press Return to send, or drop a file on the icon to ask about it.'],['chat','AskAi window.','Open AskAi from the app grid, Dock or search. Keep conversations organized, attach files and give longer questions more room.']].map(([id,h,p])=>`<article><img class="ask-place-image" src="/images/askai/cards/askai-card-in-${id === 'chat' ? 'window' : id}.png" width="357" height="409" alt="${id === 'notch' ? 'AskAi compact chat in the Notch' : id === 'dock' ? 'AskAi chat above the LaunchMe Dock' : 'AskAi conversation in a dedicated window'}" loading="lazy" decoding="async"><h3>${h}</h3><p>${p}</p></article>`).join('')}</div></section>
<section class="container ask-section">${head('Notch and Dynamic Island','AskAi wherever you need','AskAi is integrated into Dock, Notch and Launcher.<br>Use it wherever you like at the moment.')}<img class="ask-everywhere-image" src="/images/askai/askai-wherever-you-need.png" width="1298" height="559" alt="AskAi memory usage in the Notch and a question above the LaunchMe Dock on a MacBook" loading="lazy" decoding="async"></section>
<section class="container ask-section">${head('MCP','ChatGPT Plugin','Connect LaunchMe to your ChatGPT app<br>and generate app icons for individual or all your apps.')}<p class="ask-plugin-link"><a href="/features/chatgpt-plugin/">Learn more about LaunchMe ChatGPT Plugin</a></p>${tile('plugin','CONNECT WITH PLUGIN FOR CHATGPT','','Иконки LaunchMe и ChatGPT, между ними стрелки в обе стороны.','ask-visual--wide')}${tile('plugin-icons','','','Сетка приложений с пользовательскими иконками.','ask-visual--wide')}</section>
<section class="container ask-section">${head('AskAi','What to ask?',`AskAI can answer many everyday questions instantly using information on your Mac.<br>Check storage, calendar events, business metrics, exchange rates and more. For explanations, comparisons and advice, AskAI uses your selected AI model.<br>LaunchMe AskAi automatically understands when to use AI for your questions or when it can be answered just with information your Mac already has. Here is the list of some things you can do with AskAi in Notch, Dock or AskAi window.<br>Ask: Show me what you can do? - and it will show your list in chat.`)}
<div class="ask-question-columns"><div>
${list('Math &amp; Units',['Length: km, m, cm, mm, miles, feet, inches, yards. 10 km in miles · 6 feet in cm','Weight: kg, g, pounds, ounces, tons. 120 lbs in kg','Temperature: °C, °F, K. 100 f to c','Volume: liters, ml, gallons, cups. 2 gallons in liters','Speed: km/h, mph, m/s. 60 mph in km/h','Area: m², ft², hectares, acres. 5 acres in hectares','Data: KB, MB, GB, TB. 5 GB in MB','Time: hours, minutes, seconds. 2.5 hours in minutes','10 km in miles','6 feet in cm','120 lbs in kg','100 F to C','2 gallons in liters','60 mph in km/h','5 acres in hectares','5 GB in MB','2.5 hours in minutes','351 is what percent of 2340','15% of 2340','What is 20 percent of 150?','125 + 375','1000 - 250','25 × 4','144 ÷ 12','21(10-2)','100 - 10%','50 + 20%'])}
${list('Memory &amp; CPU',["What's using my memory?",'Why is my Mac slow?',"What's hogging the CPU?",'Memory usage','CPU usage'])}
${list('Mac Temperature',['How hot is my Mac?','Mac temperature','CPU temperature','GPU temperature','Why are my Mac fans so loud?'])}
${list('Unused Apps',["Which apps haven't I opened?","Apps I haven't used in months",'Unused apps'],'Find apps you have not opened in a long time.')}
${list('Storage',['How much free space do I have?',"What's taking up the most space on my disk?",'My disk is full','Disk space'])}
${list('Dates',['Days until New Year','Days until Christmas','Days until July 1','Days until 2027-12-31','In 45 days','In 3 weeks','2 months ago','1 year from now'])}
${list('Calendar',['What do I have today?',"What's on tomorrow?",'My meetings on Friday','Add a meeting tomorrow at 8 am','Add a call with Anna on Monday at 3 pm','Add the calendar widget to the Dock','Add the calendar widget to the notch'],'View upcoming events, prepare a new event, or add the Calendar widget.')}
</div><div>
${list('Business',["What's my MRR?",'How is my business doing today?','Revenue today','Revenue yesterday','How much did I make this month?','How many sales this week?','Orders last week','New subscriptions this month','How many active subscribers do I have?','Cancellations last month','Churn this week','Refunds last month','How many active trials?','New trials this week','Trial conversion for the last 90 days','Average order value this month','Net earnings last month','Revenue this quarter','All-time revenue','MRR for the past month','MRR','Stripe revenue yesterday','Paddle MRR this month','Why did revenue change this week?','What was my best sales day this month?','Is my MRR growing?','How can I reduce churn?','Summarize my business for last week','Compare Stripe and Paddle this month',"How’s Stripe doing lately",'Metrics: revenue, orders, MRR, active subscriptions, average order value, net earnings, refunds, new subscriptions, cancellations, active trials, new trials, trial conversion.','Periods: today, yesterday, this week, last week, last 7 days, last 28 days, this month, last month, last 30 days, last 90 days, all time.','Without a period, business queries default to the last 30 days.','Service templates: “[Service] revenue yesterday”, “[Service] MRR this month”, “Compare [Service A] and [Service B] this month”. Use connected services.','Follow-up example: “and last week?” after a business question keeps the business context.'],'<strong>Your business (Stripe, Paddle, Polar, Dodo Payments, RevenueCat)</strong>')}
${list('Currency',['100 dollars in euros','100 Thai baht in HKD','56 THB in USD','$100 to €','1.5k euros in tenge','50 Canadian dollars to euros','Dollar exchange rate','100 baht','Bitcoin price','Ethereum price','Tether price','Toncoin price','Solana price','XRP price','Litecoin price','Dogecoin price','0.5 BTC in euros','0.01 BTC in dollars'])}
${list('Breaks &amp; Work Time',['How many breaks did I take today?','How long did I work today?','How long did I rest today?','My break score this week','Skipped breaks yesterday','How can I improve my break rhythm?','When do I skip breaks most often?','Compare my breaks this week and last week'])}
${list('Additional AI capabilities',['Writing','Translation','Explanations','Summaries of attached files','Image creation'],'','These are general capabilities, without a finite built-in list of ready-made prompts. Image creation opens Image Playground. File and image support depends on the selected model and mode.')}
</div></div></section>
${section('dock-discover')}${section('intelligence')}${section('supported-languages')}
<section id="faq" class="section faq faq--cards"><div class="container"><h2 class="section-title">FAQ</h2><div class="accordion" data-accordion>${faq.map(([q,a],i)=>`<div class="accordion-item"><button id="ask-q-${i}" class="accordion-trigger" aria-expanded="false" aria-controls="ask-a-${i}">${q}</button><div id="ask-a-${i}" class="accordion-panel" role="region" aria-labelledby="ask-q-${i}" hidden><p>${a}</p></div></div>`).join('')}</div></div></section></main>`;
}
