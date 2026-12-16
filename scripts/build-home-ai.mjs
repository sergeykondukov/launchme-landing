import fs from 'node:fs';
import { categories } from './features-catalog.mjs';
import { extraCardMarkup } from './feature-card-markup.mjs';

const ai = categories.find(category => category.id === 'ai');
const ask = fs.readFileSync('ask-ai/index.html', 'utf8');
const articles = [...ask.matchAll(/<article\b[\s\S]*?<\/article>/g)].map(match => match[0]);
const linkCard = (markup, href, label) => markup.replace('class="', 'class="features-card features-card--linked ').replace('</article>', `<a class="features-card__link" href="${href}" aria-label="${label}"><span class="features-card__button">Learn More <span aria-hidden="true">↗</span></span></a></article>`);
const cards = ai.extraCards.map(card => linkCard(extraCardMarkup(card), card.href, `Learn more about ${card.title}`));
cards.push(linkCard(articles.find(card => card.includes('askai-card-business.png')), '/ask-ai/', 'Learn more about AskAI'));
cards.push(linkCard(articles.find(card => card.includes('askai-card-breaks.png')), '/ask-ai/', 'Learn more about AskAI'));
const section = `<!-- HOME AI START -->
<section id="home-ai" class="section home-ai feature-explore" aria-labelledby="home-ai-title">
  <div class="container">
    <div class="home-ai__intro"><h2 id="home-ai-title" class="section-title">AI</h2><p>${ai.description}</p><a class="home-ai__more" href="/ask-ai/">Learn more about AskAI <span aria-hidden="true">›</span></a></div>
    <div class="home-ai__grid">${cards.join('\n')}</div>
  </div>
</section>
<!-- HOME AI END -->`;
let home = fs.readFileSync('index.html', 'utf8');
if (home.includes('<!-- HOME AI START -->')) home = home.replace(/<!-- HOME AI START -->[\s\S]*?<!-- HOME AI END -->/, section);
else home = home.replace('        <!-- ===== Apple "Explore', `${section}\n\n        <!-- ===== Apple "Explore`);
for (const sheet of ['features', 'marketing-cards', 'home-ai']) {
 if (!home.includes(`/css/${sheet}.css`)) home = home.replace('</head>', `<link rel="stylesheet" href="/css/${sheet}.css">\n</head>`);
}
fs.writeFileSync('index.html', home);
console.log('Home AI: four linked cards generated.');
