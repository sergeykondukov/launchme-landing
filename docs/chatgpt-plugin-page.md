# ChatGPT Plugin feature page

English route: `/features/chatgpt-plugin/`.
Source: `scripts/chatgpt-plugin-feature-page.mjs`, rendered through the shared feature-page builder. `build:features` and `build:chatgpt-plugin` both keep the populated page; the old placeholder generator has been replaced.

## Search intent and editorial approach

For Mac users who want to create and apply custom app icons with ChatGPT, either for a named app or a coordinated set in their active LaunchMe Space.

Primary keyword hypothesis: create custom app icons with ChatGPT.
Related hypotheses: ChatGPT app icons for Mac, AI app icons for Mac, LaunchMe ChatGPT Plugin, custom icon set for Mac, MCP plugin for LaunchMe. No volume, competition or ranking claims are made. A limited search check confirmed that general MCP queries often lead to developer setup material, so the page leads with the app-icon task and keeps connection details in their own section.

## Confirmed product sources

- `LaunchpadApp/docs/LOCAL_MCP.md`
- `LaunchpadApp/Features/MCP/LaunchMeMCPSettingsView.swift`
- `LaunchpadApp/Features/MCP/LaunchMeMCPTools.swift`
- English app strings for `mcp.desktop.*`
- Owner-provided flow, 2026-12-16: settings from Dock, Notch or the launcher Settings Panel; new chat with @LaunchMe; automatic icon application tied to the current Space
- Existing LaunchMe Help Center instructions for Customize icon and Reset icon

The current tools find catalog apps and install custom icons. They do not open apps or expose general Dock, Notch, workspaces or system settings control. The page makes that scope clear despite the broader catalog-card headline requested by the owner.

Requirements: Direct build, Pro or active trial, supported ChatGPT desktop client, local desktop chat on the same Mac, LaunchMe running and assistant access enabled. Image generation comes from available chat tools. No universal ChatGPT-plan compatibility is asserted. Claude is currently hidden in the app and is not advertised.

Background removal is optional and local. Space changes stop an in-progress operation. The page does not imply changes to system app bundles or Clear/Colored modes. No official partnership is claimed.

## Layout and assets

AI category added to Features. Card uses `images/features-own-page/chatgpt-plugin/features-cards-chatgpt-plugin.png` with HTML text: MCP Plugin / Connect ChatGPT / Customize LaunchMe.

Existing supplied icon-set screenshot is reused from `images/askai/cards/askai-card-gpt-plugin-icons.png`. Other media awaiting delivery:

1. Full-display recording of connecting ChatGPT and generating/installing an icon for the MacBook hero, with a first-frame poster.
2. Settings from Dock, Notch or the launcher Settings Panel showing MCP Plugin, Connect ChatGPT and the assistant-access switch.
3. One app before/after customization and its context menu reset option.
4. Six landscape detail images matching the six existing slide topics.

The corresponding content slots remain grey. Placeholder screenshots include descriptions. No generated or unrelated product demonstration is presented as a real plugin recording.

## SEO integration

Unique title and description, Open Graph fields, WebPage and BreadcrumbList data, one H1, self-canonical, root sitemap entry and actual internal links to AskAI and icon help. Existing header mapping retained. The source page is indexable; no placeholder noindex remains. All newly authored text avoids U+2014.

The new page and AI category have not yet been translated or deployed. Existing localization must be refreshed when this English copy is approved; no native-language review or published translations are implied.
