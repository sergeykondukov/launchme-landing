import { renderAskDesign } from './ask-ai-design.mjs';
/** AskAi marketing page. Product facts: docs/ask-ai-features.md in LaunchpadApp. */
import fs from 'node:fs';
import { getFooterMarkup } from './shared-footer.mjs';
import { DMG_PATH } from './site-config.mjs';
const title = 'AskAi for Mac: Instant Answers & AI Chat | LaunchMe';
const description = 'AskAi in LaunchMe brings instant Mac, calendar and business answers together with AI chat, files and images in your Notch, Dock or a dedicated window.';
const url = 'https://launchmeapp.com/ask-ai/';
const esc = s => s.replaceAll('&', '&amp;').replaceAll('<', '&lt;').replaceAll('"', '&quot;');
const media = (id, kind, brief, ratio='16:10') => `<figure class="ask-media" id="media-${id}" data-media-slot="${id}"><span>${kind} · ${ratio}</span><figcaption>${brief}</figcaption></figure>`;
const heading = (label, h, p) => `<div class="dock-heading"><p class="dock-eyebrow">${label}</p><h2>${h}</h2><p>${p}</p></div>`;
const card = (h,p) => `<article class="lm-card ask-detail"><div class="lm-card__content"><h3 class="lm-card__subtitle">${h}</h3><p>${p}</p></div></article>`;
const faq = [
 ['What is AskAi in LaunchMe?', 'AskAi combines instant answers about your Mac, calendar, connected business services and breaks with AI chat. Use it in the Notch, Dock or a dedicated window. Instant answers are handled on your Mac without an AI model.'],
 ['What do I need to use AskAi?', 'AskAi requires macOS 27 or later with Apple Intelligence. On older macOS versions, its settings are disabled with a notice.'],
 ['Which AI models can I choose?', 'Choose ChatGPT through Apple Intelligence, Apple Cloud, Apple Cloud Pro or Apple On-Device. Cloud models require internet. Apple On-Device works offline and needs no setup. Each answer is labelled with the model used.'],
 ['Do I need an API key or a ChatGPT account?', 'No API key or account is needed. Add the bundled shortcuts once in LaunchMe Settings for ChatGPT and the Cloud models, then use Test connection. For ChatGPT, also enable the ChatGPT extension in Apple Intelligence settings.'],
 ['What stays on my Mac?', 'Instant answers are processed on your Mac. Chat history is stored locally and is not synced to ChatGPT history. Nothing is sent while you type. For AI questions, the sent question and earlier messages in that chat go to the selected model; a consent prompt names the destination before your first question.'],
 ['Can AskAi use my business data?', 'Yes, for connected Stripe, Paddle, Polar, Dodo Payments and RevenueCat services. Instant answers show real metrics and charts. For business analysis questions, the AI receives a summary of your figures, with a notice when using a cloud model. Unrelated questions do not include business figures.'],
 ['Which files can I attach?', 'Attach text, PDF, Word and RTF documents, or images, through the window or Dock. Scanned PDFs and photos of text use on-device text recognition. Images are sent to the model as pictures. The limit is 25 MB per file; unreadable files show a reason for rejection.'],
 ['Does AskAi support other languages?', 'AskAi supports 18 languages. Instant answers understand different word orders and phrasings, and example questions and the list of available actions appear in your language.']
];
const schema = {'@context':'https://schema.org','@graph':[
 {'@type':'WebPage','@id':url+'#webpage',url,name:title,description,inLanguage:'en',isPartOf:{'@id':'https://launchmeapp.com/#website'},about:{'@type':'SoftwareApplication',name:'LaunchMe',operatingSystem:'macOS',url:'https://launchmeapp.com/'}},
 {'@type':'BreadcrumbList',itemListElement:[{'@type':'ListItem',position:1,name:'Home',item:'https://launchmeapp.com/'},{'@type':'ListItem',position:2,name:'AskAi',item:url}]},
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
<link rel="icon" href="/images/favicon.ico"><link rel="stylesheet" href="/css/style.css"><link rel="stylesheet" href="/css/dock.css"><link rel="stylesheet" href="/css/feature-page.css"><link rel="stylesheet" href="/css/marketing-cards.css"><link rel="stylesheet" href="/css/workflow-showcase.css"><link rel="stylesheet" href="/css/ask-ai.css"><link rel="stylesheet" href="/css/cookie-consent.css">
<script src="/js/cookie-consent.js" defer></script><script src="/js/accordion.js" defer></script><script src="/js/video-playback.js" defer></script><script src="/js/feature-page.js" defer></script><script src="/js/sections.js" defer></script><script src="/js/dock.js" defer></script>
<script type="application/ld+json">${JSON.stringify(schema,null,2)}</script>
<noscript><style>.accordion-panel[hidden]{display:block!important}</style></noscript>
</head><body class="dock-page ask-page">
<header class="lp-header"></header>
${renderAskDesign({DMG_PATH,faq})}${getFooterMarkup().replaceAll("—", "-").replaceAll("–", "-")}
</body></html>`;
fs.mkdirSync(new URL('../ask-ai/',import.meta.url),{recursive:true});
fs.writeFileSync(new URL('../ask-ai/index.html',import.meta.url),html);
console.log('Built ask-ai/index.html');
