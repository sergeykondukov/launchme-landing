// Product facts: LaunchpadApp/docs/LOCAL_MCP.md and Features/MCP in the Direct app.
export const chatgptPluginPage = {
  slug: 'chatgpt-plugin', title: 'ChatGPT Plugin for Mac', service: 'ChatGPT',
  plan: 'PRO', trial: '7-day free trial', screenImage: '/images/features-own-page/chatgpt-plugin/chatgpt-macbook-image.png',
  metaTitle: 'Create Custom App Icons with ChatGPT for Mac | LaunchMe',
  metaDescription: 'Connect ChatGPT to LaunchMe and create custom app icons for one app or a matching set. Install them in your current Space with the LaunchMe MCP Plugin.',
  description: 'Ask ChatGPT to create an icon for any app in LaunchMe or a matching set for all your apps. The assistant generates the artwork, removes the background when requested and installs the icons automatically in your current Space.',
  sections: [
    { title: 'Create custom app icons with ChatGPT', paragraphs: [
      'The LaunchMe ChatGPT Plugin turns an icon idea into a custom look for your apps. Ask for an icon for any application in your LaunchMe catalog, from Finder to your favorite editor, or request matching icons for all your apps at once.',
      'Describe the colors, materials and mood you want: plush 3D, soft clay, stained glass, pixel art or a Christmas theme. ChatGPT creates the images, and LaunchMe applies them to the right apps automatically. Ask for no background and the workflow handles background removal too, without a separate manual upload.',
    ] },
    { title: 'Create animated app icons', paragraphs: [
      'The ChatGPT Plugin can also generate and apply animated app icons. Ask for animations that can be created with code, such as looping 2D graphics. LaunchMe supports MP4, MOV, M4V and GIF files for animated app icons.',
      'Select @LaunchMe and try this prompt:',
    ], prompt: {
      paragraphs: [
        'Create a seamless 3-second animated square icon in a bold, flat 2D cartoon style. Use vivid green leaves, thick dark green outlines, a bright yellow bird, an orange beak, and half-closed white eyes with a curious, slightly suspicious expression.',
        'Start with overlapping leaves completely hiding the bird. The foliage must extend beyond all four edges and corners, with no empty space or visible margins. The leaves smoothly part to reveal the bird peeking from behind them. The bird looks left, then right. At the end, the leaves close again, completely hiding the bird and returning to exactly the initial composition for a seamless loop.',
        'Keep the camera fixed, the character design consistent, and the motion smooth and playful. Fill the entire square canvas. No text, timestamps, borders, rounded corners, watermarks, or audio.',
      ],
      action: 'Set it to Finder with',
    }, video: {
      src: '/images/features-own-page/chatgpt-plugin/chatgpt-plugin-animated-icon.mp4', width: 1280, height: 828,
      label: 'ChatGPT Plugin animated app icon demonstration',
      caption: 'Create an animated icon with ChatGPT and apply it to Finder in LaunchMe.',
    } },
    { title: 'Connect from LaunchMe, then select @LaunchMe', paragraphs: [
      'Open settings from the LaunchMe Dock or Notch, or open the Settings Panel in the main launcher window. Find MCP Plugin and click Connect ChatGPT. With the ChatGPT desktop app installed, LaunchMe sets up the connection for you.',
      'After ChatGPT restarts to load the plugin, open a new local chat and mention @LaunchMe in your request. Describe the icon and name the app. ChatGPT and LaunchMe handle generation, background removal when requested, and installation. Keep LaunchMe running while they work.',
    ], screenshots: [{
      image: '/images/features-own-page/chatgpt-plugin/chatgpt-connect-plugin.png', width: 2242, height: 1016,
      title: 'Connect ChatGPT from LaunchMe settings',
      alt: 'LaunchMe AI settings showing the MCP Plugin panel, Connect ChatGPT button and enabled Allow assistants to access LaunchMe option',
      caption: 'Click Connect ChatGPT in LaunchMe settings, then mention @LaunchMe in a new local chat.',
    }] },
    { title: 'One app or a matching icon set', paragraphs: [
      'Ask for a single app by name, such as Finder, or request matching icons for all your apps in the Space active now. The assistant can look up the apps in your LaunchMe catalog and apply each image through the same Customize Icon feature you use for a manual upload.',
      'All generated icons are applied automatically and saved with your current Space. Create a festive set in one Space and keep another look in a different Space. Icons in a set are installed one at a time; if you switch Spaces during the process, the operation stops so it can stay with the Space you chose.',
      'Try these prompts after selecting @LaunchMe:',
    ], items: [
      'Use @LaunchMe to create a Christmas icon for Finder in a 3D plush style, with no background, and install it in LaunchMe.',
      'Use @LaunchMe to create matching soft clay icons for Finder, Safari and Notes in my current Space.',
      'Use @LaunchMe to create matching Christmas icons for all my apps in the current Space. Use a 3D plush style and remove the backgrounds.',
    ], screenshots: [{
      image: '/images/askai/cards/askai-card-gpt-plugin-icons.png', width: 1121, height: 754,
      title: 'A matching custom icon set in LaunchMe',
      alt: 'LaunchMe app grid with matching festive custom icons for Chess, Home, Preview, Maps and other apps',
      caption: 'Use one visual direction across a group of apps or the apps in your current Space.',
    }] },
    { title: 'Make an app icon from a photo', paragraphs: [
      'Bring something from the real world into your Mac workspace. Take a photo of an object you love, such as a figurine on your desk, and attach it to a new ChatGPT chat. Mention @LaunchMe and ask ChatGPT to turn the object in your photo into an icon for any app in LaunchMe.',
      'ChatGPT creates the icon from your photo, and the workflow removes the background when you request it. Once the artwork is ready, LaunchMe applies it in seconds to the app you named and saves it with your current Space. Your favorite real-world object becomes part of your Dock without a separate manual upload.',
    ], items: [
      'Use @LaunchMe to turn the figurine in this photo into an app icon for Finder. Remove the background and install it in my current Space.',
    ], screenshotLayout: 'pair', screenshots: [
      { image: '/images/features-own-page/chatgpt-plugin/chatgpt-icon-from-photo-1.png', width: 1472, height: 1472, title: '1. From photo to icon in ChatGPT', alt: 'ChatGPT conversation with a figurine photo, a request using LaunchMe and the generated 3D Finder icon without a background', caption: 'Attach a photo and ask @LaunchMe to turn the object into an app icon.' },
      { image: '/images/features-own-page/chatgpt-plugin/chatgpt-icon-from-photo-2.png', width: 1472, height: 1472, title: '2. See it in your Dock', alt: 'LaunchMe Dock showing the generated figurine icon applied to Finder with its background removed', caption: 'ChatGPT creates the icon and LaunchMe applies it to the app in your current Space.' },
    ] },
    { title: 'Apply the icon the way you want', paragraphs: [
      'Ask for background removal when you want an isolated subject. LaunchMe processes that request locally. Otherwise, the supplied image transparency is preserved and the normal manual-upload presentation is used. LaunchMe applies rounded corners itself, so icon artwork should fill the square to its edges.',
      'The change updates the app’s custom image in LaunchMe. It does not modify Finder or other system app bundles, change Clear/Colored icon modes or replace your other icon-style settings. To remove a custom image later, right-click the app in LaunchMe and choose Reset icon.',
    ], screenshots: [{
      image: '/images/features-own-page/chatgpt-plugin/chatgpt-reset-icon.png', width: 2242, height: 1016,
      title: 'A single app before and after customization',
      alt: 'LaunchMe launcher with festive custom app icons and a context menu highlighting Reset icon below Customize icon',
      caption: 'Custom icons use LaunchMe’s existing icon customization, with a reset option for each app.',
    }] },
    { title: 'Made for a local desktop connection', paragraphs: [
      'This connection requires LaunchMe installed from the website, LaunchMe PRO or an active trial, and a ChatGPT desktop version that supports local plugins. LaunchMe must be running on the same Mac. This setup is for local desktop chats; it does not connect the ChatGPT website to your Mac.',
      'You control access with Allow assistants to access LaunchMe in Settings → AI. Turning it off stops the LaunchMe connection. ChatGPT’s own tool-permission prompts still apply. Image generation depends on the tools and access available in your ChatGPT session.',
      'AskAI inside LaunchMe is a separate feature for conversations in your Mac workspace. Use the ChatGPT Plugin when you want to create and apply custom icons from a ChatGPT conversation.',
    ], sources: [
      { title: 'Explore LaunchMe AskAI', url: '/ask-ai/' },
      { title: 'Custom app icons in the LaunchMe Help Center', url: '/help/direct/launcher/apps-and-layout/#full-screen-launcher--app-icons' },
    ] },
  ],
  details: [
    { title: 'Connect in Settings.', text: 'Open settings from Dock, Notch or the launcher Settings Panel and click Connect ChatGPT. Then mention @LaunchMe in a new local chat.', image: '/images/features-own-page/chatgpt-plugin/slides/chatgpt-plugin-slide-1.png', size: 'wide' },
    { title: 'Customize one app.', text: 'Name any app in your LaunchMe catalog and describe its new look. ChatGPT creates the artwork and LaunchMe installs it automatically.', image: '/images/features-own-page/chatgpt-plugin/slides/chatgpt-plugin-slide-2.png', size: 'wide' },
    { title: 'Create a coordinated set.', text: 'Request a shared style for selected apps or all your apps in the current Space. Icons are installed one at a time.', image: '/images/features-own-page/chatgpt-plugin/slides/chatgpt-plugin-slide-3.png', size: 'wide' },
    { title: 'Keep your Space in focus.', text: 'Generated icons are saved with your current Space. Give each Space its own look; switching Spaces during installation stops the current operation.', image: '/images/features-own-page/chatgpt-plugin/slides/chatgpt-plugin-slide-4.png', size: 'wide' },
    { title: 'Remove the background on request.', text: 'Ask for an isolated subject and LaunchMe removes the background locally. Without that request, it preserves the supplied transparency.', image: '/images/features-own-page/chatgpt-plugin/slides/chatgpt-plugin-slide-5.png', size: 'wide' },
    { title: 'Reset an icon anytime.', text: 'Right-click the app in LaunchMe and choose Reset icon to remove its custom image. Your system app bundle stays unchanged.', image: '/images/features-own-page/chatgpt-plugin/slides/chatgpt-plugin-slide-6.png', size: 'wide' },
  ],
  setupTitle: 'How to connect ChatGPT to LaunchMe',
  setup: [
    'Install and open LaunchMe from the website with PRO access or an active trial. Make sure the ChatGPT desktop app is installed on this Mac.',
    'Open settings from Dock or Notch, or the Settings Panel in the main launcher window. Under MCP Plugin, click Connect ChatGPT.',
    'Let ChatGPT restart to load the tools. If it stays open or asks for confirmation, close and reopen it to finish.',
    'Start a new local ChatGPT chat and mention @LaunchMe. For example: Create a Christmas icon for Finder in a 3D plush style, with no background, and install it. The icons are applied automatically and saved in your current Space.',
  ],
  requirements: 'Keep LaunchMe running with Allow assistants to access LaunchMe enabled. Your ChatGPT desktop version must support local plugins; its permission prompts and image-generation availability still apply.',
  setupNote: '',
  faqTitle: 'ChatGPT Plugin FAQ',
  faqs: [
    { question: 'How do I create custom app icons with ChatGPT on Mac?', answer: 'In LaunchMe, open settings from Dock or Notch, or the launcher Settings Panel, and click Connect ChatGPT. After ChatGPT restarts, open a new local chat and mention @LaunchMe. Ask for an icon for any app in your LaunchMe catalog. The assistant handles generation and installation in the current Space. PRO access or an active trial and image-generation capability are required.' },
    { question: 'Can ChatGPT create a matching set for all my apps?', answer: 'Yes. Ask for matching icons for all your apps in the Space active now, or name a smaller group. The assistant applies the icons automatically, one at a time, and LaunchMe saves them with that Space. If you switch Spaces, the operation stops so it does not continue in another Space.' },
    { question: 'Does this change app icons across macOS?', answer: 'The plugin changes custom app images in LaunchMe through Customize Icon. It does not modify Finder or other system app bundles, change Clear/Colored modes or replace unrelated icon settings. You can remove an image with Reset icon in the app’s LaunchMe context menu.' },
    { question: 'Does the plugin work in the ChatGPT website?', answer: 'This LaunchMe connection is for supported ChatGPT desktop versions and local chats on the same Mac. It requires LaunchMe to be running with assistant access enabled. The website is not part of this connection flow.' },
    { question: 'Is ChatGPT Plugin the same as AskAI in LaunchMe?', answer: 'They are separate. The plugin lets the ChatGPT desktop app look up LaunchMe apps and install custom icons. AskAI is the chat feature inside LaunchMe.' },
  ],
  related: ['launcher-custom-icons', 'launcher-folder-styles', 'launcher-icon-size', 'dock-breaks'],
};
