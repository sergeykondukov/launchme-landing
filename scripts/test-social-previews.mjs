import fs from 'node:fs';
import assert from 'node:assert/strict';
const locales=JSON.parse(fs.readFileSync('localization/locales.json','utf8')).locales;
const slugs=['breaks','chatgpt-plugin','paddle-widget','polar-widget','stripe-widget','dodo-payments-widget','revenuecat-widget','ask-ai','notch','dock','music'];
function dimensions(buffer){
 let i=2;
 while(i<buffer.length){
  if(buffer[i++]!==255)continue;
  const marker=buffer[i++];
  if(marker===216||marker===217)continue;
  const length=buffer.readUInt16BE(i);
  if([192,193,194].includes(marker))return [buffer.readUInt16BE(i+5),buffer.readUInt16BE(i+3)];
  i+=length;
 }
 throw new Error('Missing JPEG dimensions');
}
for(const locale of locales)for(const slug of slugs){
 const file=`images/social-previews/${locale.locale}/${slug}.jpg`;
 assert.deepEqual(dimensions(fs.readFileSync(file)),[1200,630],file);
 if(locale.locale==='en'){
  const rel=slugs.indexOf(slug)<7?`features/${slug}/index.html`:`${slug}/index.html`;
  const html=fs.readFileSync(rel,'utf8');
  for(const [attribute,name] of [['property','og:image'],['name','twitter:image']]){
   assert.ok(html.includes(`<meta ${attribute}="${name}" content="https://launchmeapp.com/${file}">`),rel);
  }
 }
}
console.log('Social previews: 198 valid JPEGs at 1200 × 630; English Open Graph/Twitter destinations verified.');
