// Provider-specific facts verified in RevenueProvider.swift, RevenueEvents.swift and *Source.swift.
const configs = [
  {
    slug: 'polar-widget', service: 'Polar', accent: 'blue', audience: 'founders and developers selling digital products and subscriptions through Polar',
    metrics: 12,
    intro: 'Track Polar revenue, orders, MRR and subscriptions from your LaunchMe Dock on macOS. Keep your business overview beside your apps, then expand the widget to explore charts and trial activity.',
    source: 'Revenue, earnings, orders, MRR, active subscriptions, new subscriptions and cancellations come from Polar’s metrics endpoint. Refunds come from the refunds list, while trial activity is calculated from subscription records.',
    overrides: {
      Revenue: 'Revenue from Polar’s metrics: paid orders before refunds and Polar fees. Compare it with Earnings to see the separately reported net revenue.',
      Earnings: 'Net revenue from Polar’s metrics, after refunds and Polar fees. Keep it alongside revenue to distinguish the two amounts.',
      Orders: 'The order count reported by Polar’s metrics for the selected period.',
      Refunds: 'Succeeded refunds from Polar’s refunds list, shown separately from the revenue chart.',
      MRR: 'Monthly recurring revenue from Polar’s metrics API. View the recurring revenue level and its history in the widget or expanded chart.',
      'Active subscriptions': 'Active paying subscriptions from Polar’s metrics API, shown separately from trials.',
      'New subscriptions': 'New subscriptions reported by Polar’s metrics for the selected period.',
      'Canceled subscriptions': 'Canceled subscriptions reported by Polar’s metrics for the selected period.',
    },
    connection: [
      'In Polar, open Settings → Access Tokens and create an Organization Access Token.',
      'Enable these read scopes: metrics:read, orders:read, refunds:read and subscriptions:read. Write access is not needed.',
      'Paste the token into LaunchMe. For test data, create the token in Polar’s sandbox and turn on Sandbox token in the connection panel. Production and sandbox tokens belong to different environments.',
    ],
    requirements: 'You need LaunchMe PRO and access to a Polar organization’s access tokens. Use a token from the environment you want to monitor.',
    question: 'Can I use a Polar sandbox account?', answer: 'Yes. Create an Organization Access Token in Polar’s sandbox and enable Sandbox token in LaunchMe’s connection panel. A production token and a sandbox token are not interchangeable.',
    caveat: 'Polar supplies daily metrics. These are not an individual transaction feed or an hourly breakdown. If metrics cannot be loaded, check the token’s metrics:read scope and the selected environment.',
    seo: {
      metaTitle: 'Polar.sh Revenue Tracker for Mac — MRR Widget | LaunchMe',
      metaDescription: 'Track Polar.sh revenue, orders and MRR in your Mac Dock with daily charts. Get alerts for new Polar sales, renewals and refunds in your MacBook’s notch.',
      hero: 'Track Polar.sh revenue, orders, MRR and subscriptions in your Mac Dock without opening a browser. Follow daily revenue and MRR charts, and get alerts for new Polar sales, renewals and refunds in your MacBook’s notch.',
      introTitle: 'Track Polar.sh MRR and revenue without opening a browser',
      introText: 'Polar is the payment and billing platform at polar.sh. LaunchMe reads its daily metrics, so the Polar MRR widget shows the same daily figures as your Polar dashboard: revenue, earnings, orders, MRR and subscriptions. Charts are built from these daily values; they are not an hourly breakdown or a list of individual transactions.',
      notifyTitle: 'Get Polar.sh sales notifications on your Mac',
      notifyText: 'With LaunchMe Notch enabled, alerts for new Polar orders, subscription renewals and refunds appear in Notch & Dynamic Island. Notifications come from individual orders and refunds, while widget charts use Polar’s daily metrics. Trial notifications cover trials that start or convert to paid subscriptions; canceled-trial alerts have a separate switch and are off by default.',
      faqs: [
        { question: 'How can I track Polar.sh MRR on my Mac without opening a browser?', answer: 'Create a Polar Organization Access Token with read scopes, add Polar Info or Polar Trend to your LaunchMe Dock and paste the token. Keep MRR as one of the Info rows, or choose it for Polar Trend to follow its daily chart. Optionally, enable LaunchMe Notch to get sales notifications.' },
        { question: 'Can I get Polar.sh sales notifications on my Mac?', answer: 'Yes. With LaunchMe Notch enabled, LaunchMe shows alerts for new orders, renewals and refunds, plus trial activity. It checks Polar every 2 minutes by default; choose 1, 2, 5, 10 or 15 minutes in the API connection panel.' },
      ],
      details: {
        'Revenue, earnings and refunds.': { text: 'See revenue from Polar’s metrics before refunds and Polar fees. Track net earnings, succeeded refunds, orders and average order value separately.' },
        'MRR and subscription activity.': { text: 'Review monthly recurring revenue, active paying subscriptions, new subscriptions and cancellations from Polar’s metrics API, the same figures as your Polar dashboard.' },
      },
    },
    specialTitle: 'Production or sandbox.', specialText: 'Connect the Polar environment you want to monitor. Use Sandbox token with an access token created in the sandbox to review test data separately from production.',
  },
  {
    slug: 'stripe-widget', service: 'Stripe', accent: 'purple', audience: 'founders and developers who take payments or manage subscriptions with Stripe',
    metrics: 12,
    intro: 'LaunchMe’s Stripe widget brings payment revenue, orders, MRR and subscription activity to your Dock on macOS. Check your business while you work, with an expanded dashboard and optional Notch notifications.',
    source: 'Revenue, earnings, orders and refunds are calculated from Stripe balance transactions. LaunchMe calculates MRR from active and past-due subscriptions at their prices after current coupons, normalized to a month. Stripe Billing analytics can differ, for example for usage-based prices.',
    overrides: {
      Revenue: 'Gross volume from successful payments in your Stripe balance currency, before Stripe fees and refunds. Includes tax if you collect it.',
      Earnings: 'The net amount added to your Stripe balance after Stripe fees. Display it separately from gross revenue.',
      Orders: 'Successful charges and payments in the selected period.',
      Refunds: 'Refunds deducted from your Stripe balance, shown as a separate metric.',
      MRR: 'Calculated by LaunchMe from active and past-due subscriptions at their prices after current coupons, normalized to a month. Stripe Billing analytics may differ, particularly with usage-based prices.',
      'Active subscriptions': 'Paying subscriptions counted from the synced subscription records, excluding trials. LaunchMe’s calculation includes active and past-due subscriptions.',
    },
    connection: [
      'In Stripe, open Developers → API keys → Create restricted key.',
      'Set Balance, Subscriptions and Coupons to Read. Write permissions are not needed.',
      'Paste the restricted key into LaunchMe. A test key starting with rk_test_ or sk_test_ reads test-mode data; use a live key for your live business.',
    ],
    requirements: 'You need LaunchMe PRO and access to create a Stripe API key with the required read permissions.',
    question: 'Will MRR exactly match Stripe Billing analytics?', answer: 'It may differ. LaunchMe calculates MRR from active and past-due subscriptions, applies current coupons and normalizes prices to a month. Usage-based pricing and differences in analytics definitions can produce different figures.',
    caveat: 'Revenue is gross payment volume, not net earnings. MRR is calculated by LaunchMe rather than imported from Stripe Billing analytics. Use the metric information tooltips to check definitions before comparing figures.',
    seo: {
      metaTitle: 'Stripe Revenue Tracker for Mac & Payment Alerts | LaunchMe',
      metaDescription: 'Track Stripe revenue, payments and MRR in your Mac Dock. Get alerts for new Stripe payments, renewals and refunds in your MacBook’s notch with LaunchMe.',
      hero: 'Track Stripe revenue, payments, MRR and subscriptions in your Mac Dock without opening the Stripe Dashboard. Get alerts for new Stripe payments, renewals and refunds on your Mac.',
      introTitle: 'See today’s Stripe revenue on your Mac',
      introText: 'Use LaunchMe as a Stripe revenue tracker for Mac: choose Today to see gross volume and successful payments so far, or keep MRR and active subscriptions in view as a simple Stripe MRR tracker. LaunchMe calculates MRR from your active and past-due subscriptions, and the figures stay next to your apps rather than in a browser tab.',
      notifyTitle: 'Get notified when a Stripe payment comes in',
      notifyText: 'With LaunchMe Notch enabled, Stripe payment notifications appear in Notch & Dynamic Island for new payments, subscription renewals and refunds. Trial notifications cover trials that start or convert to paid subscriptions; canceled-trial alerts have a separate switch and are off by default.',
      faqs: [
        { question: 'Can I get a notification when a Stripe payment comes in?', answer: 'Yes. Connect a restricted Stripe key with read access, enable LaunchMe Notch and keep Notify in Notch & Dynamic Island on in the API connection panel. New payments, renewals and refunds then appear as alerts. LaunchMe checks for new events every 2 minutes by default, or at the interval you choose.' },
        { question: 'How can I see today’s Stripe revenue on my Mac?', answer: 'Add Stripe Info or Stripe Trend to your LaunchMe Dock, connect a restricted key and select Today as the widget’s period. Revenue is gross volume from successful payments in your Stripe balance currency, before fees and refunds; add Earnings as another row to see the net amount.' },
      ],
      details: {
        'Revenue, earnings and refunds.': { text: 'See gross volume from successful payments before Stripe fees and refunds. Track earnings after Stripe fees, refunds deducted from your balance, successful payments and average order value separately.' },
        'MRR and subscription activity.': { text: 'Review monthly recurring revenue, active paying subscriptions, new subscriptions and cancellations. LaunchMe calculates MRR from active and past-due subscriptions after current coupons, normalized to a month.' },
      },
    },
    specialTitle: 'Test-mode data.', specialText: 'Use a Stripe test key to view test-mode data. The connection panel and expanded dashboard identify a recognized test key with a Test mode badge.',
  },
  {
    slug: 'dodo-payments-widget', service: 'Dodo Payments', accent: 'lime', audience: 'developers and founders selling through Dodo Payments',
    metrics: 11,
    intro: 'Track Dodo Payments revenue, orders, MRR and trials in your LaunchMe Dock on macOS. Choose the figures you want to keep visible and expand the widget for charts, subscription activity and period comparisons.',
    source: 'Revenue comes from succeeded payments before tax in your Dodo Payments balance currency. MRR is calculated by LaunchMe from active subscriptions’ recurring pre-tax amounts, normalized to a month. This integration has 11 metrics and does not include an Earnings metric.',
    overrides: {
      Revenue: 'Succeeded payments before tax, in your Dodo Payments balance currency. Payments made in a customer’s local currency use Dodo Payments’ settlement rate.',
      Orders: 'Succeeded payments in the selected period.',
      Refunds: 'Succeeded refunds, converted to your balance currency at the original payment’s settlement rate.',
      MRR: 'Calculated by LaunchMe from active subscriptions’ recurring pre-tax amounts, normalized to a month.',
      'Active subscriptions': 'Active subscriptions from the synced Dodo Payments subscription records.',
      'Active trials': 'Subscriptions currently within their trial days. Dodo Payments does not provide a separate trial status, so LaunchMe determines this from the subscription’s trial dates.',
    },
    connection: [
      'In Dodo Payments, open Developer → API Keys and create an API key.',
      'Set Payments, Refunds and Subscriptions to Read. Write access is not needed.',
      'Paste the key into LaunchMe. A key beginning with dodo_test_ reads test-mode data; connect a live key to monitor your live business.',
    ],
    requirements: 'You need LaunchMe PRO and access to create a Dodo Payments API key with the required read permissions.',
    question: 'Does the Dodo Payments widget show earnings?', answer: 'No. This integration supports 11 metrics, including revenue, refunds and MRR, but does not include Earnings. Revenue is succeeded payment volume before tax, rather than a separate net earnings figure.',
    caveat: 'MRR is calculated by LaunchMe. Active trials are determined from trial days rather than a separate trial status. Earnings is not available in this integration.',
    seo: {
      metaTitle: 'Dodo Payments Sales Tracker for Mac & Payment Alerts | LaunchMe',
      metaDescription: 'Track Dodo Payments sales, refunds, MRR and subscriptions in your Mac Dock. Get payment, renewal and refund alerts in your MacBook’s notch with LaunchMe.',
      hero: 'Track paid orders, subscriptions, refunds and MRR from Dodo Payments in your Mac Dock. Get alerts for new Dodo Payments sales, renewals and refunds in your MacBook’s notch.',
      introTitle: 'Your Dodo Payments sales and MRR dashboard on Mac',
      introText: 'Orders count succeeded payments, refunds are converted to your balance currency, and LaunchMe calculates MRR from active subscriptions. Choose Today for a daily sales check, or keep MRR and active subscriptions in view to follow recurring revenue. The integration supports 11 metrics; Earnings is not included.',
      notifyTitle: 'Get Dodo Payments payment alerts on your Mac',
      notifyText: 'With LaunchMe Notch enabled, alerts for new Dodo Payments sales, subscription renewals and refunds appear in Notch & Dynamic Island. Trial notifications cover trials that start or convert to paid subscriptions; canceled-trial alerts have a separate switch and are off by default.',
      faqs: [
        { question: 'How can I check Dodo Payments sales on my Mac without opening the dashboard?', answer: 'Create a Dodo Payments API key with Read access to Payments, Refunds and Subscriptions, add Dodo Payments Info or Dodo Payments Trend to your LaunchMe Dock and paste the key. Choose Today to see revenue and orders for the day. Optionally, enable LaunchMe Notch to get payment alerts; LaunchMe checks for new events every 2 minutes by default.' },
        { question: 'Can I get Dodo Payments refund alerts on my Mac?', answer: 'Yes. Refunds appear as separate alerts in LaunchMe’s Notch & Dynamic Island, grouped apart from sales and renewals. LaunchMe Notch must be enabled, and events from before notifications were turned on are not replayed.' },
      ],
      details: {
        'Your choice of Info rows.': { text: 'Show one, two or three metrics in Dodo Payments Info. Choose from revenue, orders, MRR, active subscriptions, average order value, refunds, new and canceled subscriptions, active trials, new trials and trial conversion.' },
        'A trend for any metric.': { text: 'Choose one of the 11 metrics for Dodo Payments Trend. Its compact chart shows the selected metric over your chosen reporting period.' },
        'Revenue, earnings and refunds.': { title: 'Revenue, orders and refunds.', text: 'See succeeded payments before tax in your Dodo Payments balance currency. Track orders, refunds at the original payment’s settlement rate and average order value separately.' },
        'MRR and subscription activity.': { text: 'Review monthly recurring revenue, active paying subscriptions, new subscriptions and cancellations. LaunchMe calculates MRR from active subscriptions’ recurring pre-tax amounts, normalized to a month.' },
      },
    },
    specialTitle: 'Settlement amounts and refunds.', specialText: 'Revenue is shown in your Dodo Payments balance currency. Refunds use the original payment’s settlement rate when conversion is needed.',
  },
  {
    slug: 'revenuecat-widget', service: 'RevenueCat', accent: 'coral', audience: 'app developers monitoring subscriptions and trials in a RevenueCat project',
    metrics: 8,
    intro: 'LaunchMe’s RevenueCat widget puts app revenue, MRR, active subscriptions and trials in your Dock on macOS. Follow a RevenueCat project’s metrics while you work and open the dashboard for charts and comparisons.',
    source: 'LaunchMe reads aggregated RevenueCat Charts & Metrics for one project. Revenue and transaction counts come from the Revenue chart; MRR, active subscriptions, new paid subscriptions, active trials and new trials come from their corresponding charts. All monetary values are reported in USD.',
    overrides: {
      Revenue: 'Revenue from RevenueCat’s Revenue chart, in USD: revenue minus refunds in the period. RevenueCat rounds these daily revenue figures to whole dollars.',
      Orders: 'Paid subscription and one-time purchase transactions from RevenueCat’s Revenue chart. This is a transaction count rather than a list of individual purchases.',
      MRR: 'Monthly recurring revenue from RevenueCat’s MRR chart, reported in USD. The overview endpoint can supply the current MRR value.',
      'Active subscriptions': 'Active paying subscriptions from RevenueCat’s Active Subscriptions chart. The overview endpoint can supply the current count.',
      'Avg. order': 'Revenue divided by the transaction count for the selected period. Revenue is the RevenueCat chart figure after refunds, in USD.',
      'New subscriptions': 'New paid subscriptions from RevenueCat’s Paid Subscriptions chart.',
      'Active trials': 'Active trials from RevenueCat’s Active Trials chart. The overview endpoint can supply the current active-trial count.',
      'New trials': 'Trials started in the period, from RevenueCat’s New Trials chart.',
    },
    connection: [
      'In RevenueCat, open Project settings → API keys and create a new Secret API key. Choose V2; the key must start with sk_. Public SDK keys such as appl_ or test_ cannot read these charts.',
      'Enable charts_metrics:charts:read, charts_metrics:overview:read and project_configuration:projects:read. Write access is not needed.',
      'Paste the key into LaunchMe. To select a specific project, copy its Project ID from Project settings → General into the optional Project ID field. Leave it empty to use the first project returned by the API.',
    ],
    requirements: 'You need LaunchMe PRO and a RevenueCat V2 Secret API key with chart and overview read access. This connection reads one project; monetary values are in USD.',
    question: 'Does RevenueCat support sales or trial notifications in LaunchMe?', answer: 'LaunchMe shows purchases, renewals, refunds and new trials in Notch & Dynamic Island. Alerts start automatically when RevenueCat is connected and LaunchMe Notch is enabled. You can turn them off in settings.',
    caveat: 'This integration supports eight metrics. Earnings, Refunds, Canceled subscriptions and Trial conversion are not available as separate metrics. The connection requests daily chart history for the last 730 days, so All time is limited to the history actually synced, rather than the project’s entire lifetime.',
    seo: {
      metaTitle: 'RevenueCat Subscription Analytics for Mac | LaunchMe',
      metaDescription: 'Track iOS and Android app revenue, MRR, subscriptions and trials from RevenueCat in your Mac Dock. Get App Store and Google Play sales alerts in the notch.',
      hero: 'Track iOS and Android app revenue, MRR, subscriptions and trials from RevenueCat in your Mac Dock. Get App Store and Google Play purchase and renewal alerts via RevenueCat in your MacBook’s notch.',
      introTitle: 'Track iOS and Android subscription revenue on your Mac',
      introText: 'If your app uses RevenueCat for App Store, Google Play or web purchases, LaunchMe reads the project’s aggregated charts, so revenue, MRR, active subscriptions and trials across those stores appear together in one widget. All monetary values are in USD, and one connection reads one RevenueCat project.',
      notifyTitle: 'Get RevenueCat sales notifications on your Mac',
      faqs: [
        { question: 'How can I track iOS and Android app revenue on my Mac?', answer: 'Connect a RevenueCat V2 Secret API key with chart read access, then add RevenueCat Info or RevenueCat Trend to your LaunchMe Dock. Revenue, MRR, subscriptions and trials for your RevenueCat project, including App Store and Google Play purchases, appear in the widget in USD without opening the RevenueCat dashboard.' },
        { question: 'Can I get trial started notifications from RevenueCat?', answer: 'Yes. When new trials appear in RevenueCat’s New Trials chart, LaunchMe shows a “Trial started” alert, or a combined alert such as “3 trials started”. Trial conversions and canceled trials are not reported as separate alerts for RevenueCat.' },
      ],
    },
    specialTitle: 'Choose a RevenueCat project.', specialText: 'Enter a Project ID to read a specific project, or leave the field empty to use the first project returned by the API. The widget does not combine multiple projects into one total.',
  },
];

export function createBusinessPages(paddle) {
  return configs.map(config => {
    const { service, metrics: count } = config;
    const assetName = service === 'Dodo Payments' ? 'dodopayments' : service.toLowerCase();
    const individualEvents = service !== 'RevenueCat';
    const metricCards = paddle.metrics.filter(metric =>
      service === 'RevenueCat' ? Object.hasOwn(config.overrides, metric.title) : service !== 'Dodo Payments' || metric.title !== 'Earnings'
    ).map(metric => ({ ...metric, text: config.overrides[metric.title] || metric.text }));
    // Shared definitions only: never carry Paddle's money or MRR definitions into another provider.
    const names = metricCards.map(metric => metric.title).join(', ');
    const detail = (title, text) => ({ title, text, image: null });
    let details = [
      detail('Choose your Info rows.', `Show one, two or three of the ${count} supported metrics in ${service} Info. Each widget saves its own selected rows and period.`),
      detail('Focus with Trend.', `Choose any supported metric for ${service} Trend to see its value and a compact chart for your selected period.`),
      detail('Explore every metric.', `Open the expanded dashboard to review all ${count} metric cards. Select a card to explore its larger chart and hover for values and calculation explanations.`),
      detail('Daily checks and longer views.', 'Select today, yesterday, a rolling 7-, 28-, 30- or 90-day range, calendar weeks and months, or all available synced history. Days are counted in UTC.'),
      detail(config.specialTitle, config.specialText),
    ];
    if (individualEvents) details.push(
      detail('Sales, renewals and refunds.', `Enable ${service} alerts in LaunchMe’s Notch & Dynamic Island. Multiple sales found during one check can be combined; refunds are grouped separately.`),
      detail('Trial activity notifications.', 'Get notifications when trials start or convert to paid subscriptions. Canceled-trial alerts have a separate switch and are off by default.'),
      detail('Choose the event check interval.', 'Choose 1, 2, 5, 10 or 15 minutes in the connection panel when notifications are enabled. Event checks default to 2 minutes; use Sync now for a manual data update.'),
    );
    else details = [
      { ...detail('Your choice of Info rows.', `Show one, two or three of the ${count} supported metrics in ${service} Info. Each widget saves its own selected rows and period.`), size: 'small' },
      detail('A trend for any metric.', `Choose any supported metric for ${service} Trend to see its value and a compact chart for your selected period.`),
      detail('Periods for daily checks and longer views.', 'Select today, yesterday, a rolling 7-, 28-, 30- or 90-day range, calendar weeks and months, or all available synced history. Days are counted in UTC.'),
      detail('Revenue and transactions.', config.overrides.Revenue),
      detail('MRR and subscription activity.', 'Track MRR, active paying subscriptions and new paid subscriptions from RevenueCat charts.'),
      detail('Trial activity.', 'Track active trials and new trials from RevenueCat charts.'),
      detail('Sales and refund notifications.', 'Get purchase, renewal and refund alerts from App Store, Google Play and the web. Multiple events are grouped. Refunds of purchases made up to 90 days ago are detected. Dock widgets refresh when a new sale is detected.'),
      detail('Trial notifications.', 'Get “Trial started” or “3 trials started” alerts when new trials are detected.'),
      detail('Choose how often to check for events.', 'Check every 1, 2, 5, 10 or 15 minutes. Only changes detected after connection trigger alerts; past sales are not replayed.'),
    ].map((card, index) => ({
      ...card,
      size: card.size || 'wide',
      image: paddle.details[index].image.replace('/paddle-widget/paddle-', '/revenuecat-widget/revenuecat-'),
    }));
    if (individualEvents) {
      // Paddle's cards carry Paddle-specific money and MRR definitions: replace those per provider.
      details = paddle.details.map(card => ({
        ...card,
        title: card.title.replaceAll('Paddle', service),
        text: card.text.replaceAll('Paddle', service),
        ...config.seo.details?.[card.title],
        image: card.image.replace('/paddle-widget/paddle-', `/${assetName}-widget/${assetName}-`),
      }));
    }
    const setup = [
      `Add ${service} Info or ${service} Trend to your LaunchMe Dock and choose Add ${service} API on the widget.`,
      ...config.connection,
      'Select Connect and Sync and wait for the initial download. Hover over the widget and open its settings to choose the metric rows or chart metric and reporting period.',
    ];
    if (individualEvents) setup.push('For notifications, enable LaunchMe Notch in Settings → Notch, then use Notify in Notch & Dynamic Island in the API connection panel. Choose the check interval and whether to combine sales or include canceled trials.');
    if (!individualEvents) setup.push(config.answer);
    const rcInstant = 'RevenueCat alerts are inferred from changes in aggregated totals and may arrive a few minutes later. Product names are unavailable and amounts are rounded to whole USD. If purchases and refunds appear in the same check, both alerts omit the amount.';
    const periods = paddle.sections.find(section => section.title.startsWith('Choose the reporting period'));
    const faqs = [
      ...config.seo.faqs,
      { question: `Is ${service} Widget a PRO feature?`, answer: `${service} Widget is part of LaunchMe PRO. LaunchMe offers a 7-day free trial for PRO features.` },
      { question: config.question, answer: config.answer },
      { question: `What should I know when comparing ${service} metrics?`, answer: individualEvents ? `${config.source} ${config.caveat} Reporting days use UTC.` : config.caveat },
      individualEvents
        ? { question: 'Are notifications instant?', answer: 'No. LaunchMe checks for events periodically, with a default of 2 minutes and choices of 1, 2, 5, 10 or 15 minutes. LaunchMe Notch must be enabled. Historical events from before alerts were enabled are not replayed as new notifications.' }
        : { question: 'Are notifications instant?', answer: rcInstant },
      { question: 'Where are the connection key and cached data stored?', answer: `The key is stored in macOS Keychain. LaunchMe syncs directly from ${service} and caches the data on your Mac. Choose Delete key and local data in the connection panel to remove the stored connection and cache.` },
    ];
    return {
      slug: config.slug, service, title: `${service} Widget for Mac`, plan: 'PRO', trial: paddle.trial,
      metaTitle: config.seo.metaTitle, metaDescription: config.seo.metaDescription,
      description: config.seo.hero, video: `/images/features-own-page/${assetName}-widget/features-mb-${assetName}.mp4`, poster: null, posterAlt: '', debugScreen: false,
      sections: [
        { title: config.seo.introTitle, paragraphs: [config.intro, config.seo.introText] },
        individualEvents
          ? { title: config.seo.notifyTitle, paragraphs: [config.seo.notifyText, `LaunchMe checks ${service} for new events every 2 minutes by default. Choose 1, 2, 5, 10 or 15 minutes in the API connection panel and combine several sales from one check into a single notification. Events from before notifications were enabled are not replayed as new alerts.`] }
          : { title: config.seo.notifyTitle, paragraphs: [config.answer, details[6].text, details[7].text, details[8].text, rcInstant] },
        { title: `Keep ${service} business metrics beside your apps`, paragraphs: [
          `Built for ${config.audience}, LaunchMe provides two widget styles. ${service} Info displays up to three selected metrics in compact rows, with percentage changes where a comparison is available. ${service} Trend shows one metric’s value and a chart for your chosen period.`,
          `Both styles support these ${count} metrics: ${names}. ${service === 'RevenueCat' ? 'The default Info rows are Revenue, MRR and Active subscriptions. All monetary amounts are in USD.' : 'The default Info rows are Revenue, Orders and MRR.'} Each widget saves its own metric selection and reporting period.`,
          config.source,
        ] },
        { title: `Expand your ${service} widget into an analytics dashboard`, paragraphs: [
          `Hover over the widget and select the expand control to open the dashboard above your LaunchMe Dock. It opens with the widget’s reporting period, which you can then change independently without changing the Dock widget.`,
          `A large chart sits above a three-column grid of ${count} metric cards. Each card contains its name, value, a small chart and a percentage change when available. Select a card to bring that metric into the main chart; a ${config.accent} outline marks the selection. Rounded cards and light or dark surfaces keep the chart and supporting metrics distinct.`,
          `The current-period chart uses a solid ${config.accent} line with a shaded area, while a dashed line represents the previous period when available. Move the pointer across the chart to see a date and the corresponding current and previous values. MRR, active subscriptions and active trials use line charts in their cards; other metrics use bar charts.`,
          'Hover over a metric’s information symbol to read its definition. The header shows the last sync time and includes a manual refresh button. Percentage comparisons are shown only when they can be calculated, and All time has no previous-period comparison.',
          config.caveat,
        ] },
        { ...periods, paragraphs: [...periods.paragraphs, ...(service === 'RevenueCat' ? ['For RevenueCat, All time covers the available daily chart history synced from the last 730 days. It does not guarantee the entire lifetime history of your project.'] : [])] },
      ],
      metrics: metricCards, details, setup, requirements: config.requirements, faqs,
      related: ['paddle-widget', ...configs.map(c => c.slug)].filter(slug => slug !== config.slug).map(slug => `dock-${slug}`),
    };
  });
}
