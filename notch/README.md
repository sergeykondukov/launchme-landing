# Notch

Local route: `/notch/`. Styles: `css/notch.css`; shared components and interactions: `css/dock.css`, `css/music.css`, `js/dock.js`, `js/sections.js`.

Page-specific images live in `images/notch-page/Images/`. Pocket slides and display previews use the provided original PNG exports. The player, individual widgets, detail carousel, pricing, languages, FAQ, header, and footer reuse the existing site components and assets.

Missing artwork is represented by neutral gray blocks marked `data-notch-asset`: battery, messages, widgets-strip, search, timer, download, airpods, hud, notch-and-dock, custom-background, apps-folders, floating-player, music-widgets, compact-island, lyrics, multiple-displays. Replace the matching block with an image when the export is available; preserve its class and aspect ratio. Gray backgrounds contain no mock UI.

The header and footer are registered in their shared build scripts. Start the existing local server with `npm run start:ipv4`.
