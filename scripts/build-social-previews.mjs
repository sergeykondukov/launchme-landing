import fs from 'node:fs';
import { shouldBuildPage } from './build-targets.mjs';
const pages = ['breaks','chatgpt-plugin','paddle-widget','polar-widget','stripe-widget','dodo-payments-widget','revenuecat-widget'].map(slug=>({slug,file:`features/${slug}/index.html`})).concat(['ask-ai','notch','dock','music'].map(slug=>({slug,file:`${slug}/index.html`})));
let updated=0;
for(const {slug,file} of pages){
 if(!shouldBuildPage(file))continue;
 updated++;
 let html=fs.readFileSync(file,'utf8');
 const title=html.match(/<meta property="og:title" content="([^"]+)"/)?.[1]||html.match(/<title>(.*?)<\/title>/s)[1];
 const image=`https://launchmeapp.com/images/social-previews/en/${slug}.jpg`;
 const tags={'og:image':image,'og:image:width':'1200','og:image:height':'630','og:image:alt':title,'twitter:image':image,'twitter:image:alt':title};
 for(const [name,value] of Object.entries(tags)){
  const attr=name.startsWith('twitter:')?'name':'property';
  const tag=`<meta ${attr}="${name}" content="${value}">`;
  const pattern=new RegExp(`<meta\\b[^>]*(?:name|property)="${name}"[^>]*>`,'g');
  if(pattern.test(html))html=html.replace(pattern,tag);else html=html.replace('</head>',tag+'\n</head>');
 }
 fs.writeFileSync(file,html);
}
console.log(`Social previews: ${updated} English pages, 1200 × 630.`);
