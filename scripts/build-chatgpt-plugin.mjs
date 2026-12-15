/** Temporary empty ChatGPT Plugin landing using the shared feature page components. */
import fs from 'node:fs';
import {getFooterMarkup} from './shared-footer.mjs';
import {DMG_PATH} from './site-config.mjs';
const header=fs.readFileSync(new URL('../partials/header-marketing.html',import.meta.url),'utf8').replaceAll('__HOME_HREF__','/').replaceAll('__DMG_URL__',DMG_PATH).replaceAll('__DOWNLOAD_GA_AREA__','chatgpt-plugin-header').replace(/__[A-Z_]+_ARIA__/g,'');
const html=`<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>ChatGPT Plugin | LaunchMe</title><meta name="robots" content="noindex, follow">
<link rel="canonical" href="https://launchmeapp.com/features/chatgpt-plugin/">
<link rel="icon" href="/images/favicon.ico"><link rel="stylesheet" href="/css/style.css"><link rel="stylesheet" href="/css/feature-page.css"><link rel="stylesheet" href="/css/cookie-consent.css">
<script src="/js/cookie-consent.js" defer></script>
<style>.chatgpt-plugin-placeholder{display:grid;place-items:center;min-height:280px;margin:60px 0 100px;background:#e5e5e7;border-radius:40px;color:#6e6e73}.feature-device__placeholder{background:#e5e5e7}</style>
</head><body>${header}<main>
<section class="feature-hero container"><img class="feature-hero__icon" src="/images/logo-icon.png" alt="LaunchMe" width="88" height="88"><h1>ChatGPT Plugin</h1><p class="feature-hero__description">Connect LaunchMe to your ChatGPT app and generate app icons for individual or all your apps.</p><a class="lp-btn lp-btn--lg" href="${DMG_PATH}" data-ga="direct-dmg" data-ga-area="chatgpt-plugin-hero">Download for macOS</a></section>
<div class="feature-device container" aria-label="ChatGPT Plugin preview placeholder"><div class="feature-device__stage"><div class="feature-device__screen"><div class="feature-device__placeholder"></div></div><img class="feature-device__frame" src="/images/features-own-page/shared/macbook-pro-2026.png" alt="MacBook Pro" width="1120" height="676"></div></div>
<div class="container"><div class="chatgpt-plugin-placeholder">ChatGPT Plugin content placeholder</div></div>
</main>${getFooterMarkup().replaceAll('—','-')}</body></html>`;
fs.mkdirSync(new URL('../features/chatgpt-plugin/',import.meta.url),{recursive:true});
fs.writeFileSync(new URL('../features/chatgpt-plugin/index.html',import.meta.url),html);
console.log('Built features/chatgpt-plugin/index.html placeholder');
