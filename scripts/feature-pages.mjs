import { chatgptPluginPage } from './chatgpt-plugin-feature-page.mjs';
import { breaksPage } from './breaks-feature-page.mjs';
import { createBusinessPages } from './business-feature-pages.mjs';
// Verified against LaunchpadApp/Features/Dock/Business. Media remains optional.
export const featurePages = [
  {
    slug: 'paddle-widget', title: 'Paddle Widget for Mac', plan: 'PRO', trial: '7-day free trial',
    metaTitle: 'Paddle Revenue Tracker for Mac & Sales Alerts | LaunchMe',
    metaDescription: 'Track Paddle Billing revenue, sales and MRR in your Mac Dock without opening the Paddle dashboard. Get sales, renewal and refund alerts in your MacBook’s notch.',
    description: 'Track Paddle Billing revenue, sales and monthly recurring revenue (MRR) in your Mac Dock without opening the Paddle dashboard. Get alerts for new sales, renewals and refunds in your MacBook’s notch.',
    video: '/images/features-own-page/paddle-widget/features-mb-paddle.mp4',
    poster: null,
    posterAlt: 'Paddle revenue dashboard with a chart and metric cards above Paddle Info and Trend widgets in the LaunchMe Dock',
    debugScreen: false,
    sections: [
      {
        title: 'Check today’s Paddle sales without opening your browser',
        paragraphs: [
          'LaunchMe’s Paddle widget puts revenue, sales and subscription metrics in your Dock on macOS. Built for founders and developers who sell through Paddle and want to check their business while they work.',
          'LaunchMe works as a Paddle revenue tracker for Mac that stays beside your apps. Select Today to see the day’s revenue and orders at a glance, or keep MRR and active subscriptions in view to follow your Paddle Billing subscriptions. Open the expanded dashboard when you need charts for all 12 metrics.',
        ],
      },
      {
        title: 'Get Paddle sales notifications on your Mac',
        paragraphs: [
          'LaunchMe can let you know when a Paddle payment comes in. With LaunchMe Notch enabled, alerts for new sales, subscription renewals and refunds appear in Notch & Dynamic Island, so you can see a sale without switching to the browser. Trial notifications cover trials that start or convert to paid subscriptions; canceled-trial alerts have a separate switch and are off by default.',
          'LaunchMe checks Paddle for new events every 2 minutes by default. Choose 1, 2, 5, 10 or 15 minutes in the API connection panel and combine several sales from one check into a single notification. Events from before notifications were enabled are not replayed as new alerts.',
        ],
      },
      {
        title: 'Choose the Paddle metrics you want in your Dock',
        paragraphs: [
          'LaunchMe gives you two ways to display your Paddle business data. Paddle Info puts one, two or three metrics into compact rows, with their values and percentage changes where a comparison is available. Paddle Trend focuses on one metric, pairing its value with a chart and the selected period. Use Info for a quick business overview or Trend to follow how a particular number changes.',
          'Both widget styles support all 12 metrics: Revenue, Orders, MRR, Active subscriptions, Avg. order, Earnings, Refunds, New subscriptions, Canceled subscriptions, Active trials, New trials and Trial conversion. For example, show revenue, orders and MRR in Info, or choose active trials for a dedicated Trend chart. Open the widget settings to change the rows or chart metric whenever your focus changes.',
          'Each widget saves its own reporting period and metric selection. Amounts are automatically displayed in the currency set in your Paddle account. Your Dock can keep the overview you need close at hand without showing every metric at once.',
        ],
      },
      {
        title: 'Expand the widget into a full Paddle analytics panel',
        paragraphs: [
          'Hover over Paddle Info or Paddle Trend and select the expand control to open the dashboard above your LaunchMe Dock. The panel opens with the widget’s reporting period. From there, change the dashboard period independently while keeping your Dock widget configured as it was.',
          'The panel places a large chart at the top and all 12 metric cards in a three-column grid below it. Each card shows its name, value, a small chart and a percentage change when available. Click any card to bring that metric into the main chart; a yellow outline marks your selection. Rounded cards, yellow Paddle chart accents and light or dark surfaces keep the selected metric and its supporting numbers easy to distinguish.',
          'The main chart shows the current period as a solid yellow line with a shaded area underneath, and the previous period as a dashed line when comparison is available. Move the pointer across the chart to see a date, the current value and the corresponding previous-period value and date. Today and yesterday use hourly chart points; longer periods use daily points, or weekly points for histories longer than 180 days.',
          'Hover over the information symbol beside a metric to read how it is calculated. For MRR and active subscriptions, the explanation also identifies whether Paddle Metrics API data or a calculated estimate is being used. The header shows the last sync time and provides a manual refresh button, so you can check when the figures were last updated.',
        ],
      },
      {
        title: 'Choose the reporting period for each widget and the dashboard',
        paragraphs: [
          'For a daily check, select Today or Yesterday. For a rolling view, choose Last 7 days, Last 28 days, Last 30 days or Last 90 days; these ranges include today. Calendar options cover This week, Last complete week, This month and Last complete month. All time starts from the earliest activity available in the synced data.',
          'The current week and month are labeled incomplete, so you can distinguish a period still in progress from a complete one. Days are counted in UTC, and weeks start on Monday. The dashboard displays the actual date range alongside the period picker. All time has no previous-period comparison; percentage changes are shown only when a comparison can be calculated.',
        ],
      },
    ],
    metrics: [
      { title: 'Revenue', text: 'Completed sales after checkout discounts, before taxes, fees, refunds or chargebacks. Sales count on the day payment was collected. Amounts are displayed in the currency set in Paddle.' },
      { title: 'Orders', text: 'The number of completed transactions in the selected period. Use it alongside revenue to see whether changes come with more or fewer orders.' },
      { title: 'MRR', text: 'Monthly recurring revenue from subscriptions, normalized to a month. It excludes one-time payments and deductions for fees. Uses Paddle Metrics API data when available, with a calculated estimate as a fallback.' },
      { title: 'Active subscriptions', text: 'Paying subscriptions, excluding trials. View the current level and its history; Paddle Metrics API data is used when available, otherwise LaunchMe calculates an estimate.' },
      { title: 'Avg. order', text: 'Revenue divided by orders for the selected period. Compare it with the order count to understand changes in the average value of a completed transaction.' },
      { title: 'Earnings', text: 'What you keep after taxes and Paddle fees. Shown separately from revenue so you can check both figures for the selected period.' },
      { title: 'Refunds', text: 'Approved refund adjustments before tax, shown as a separate amount. Follow refund activity over your selected reporting period.' },
      { title: 'New subscriptions', text: 'Subscriptions that started in the selected period. Review the count and its chart alongside active subscriptions and cancellations.' },
      { title: 'Canceled subscriptions', text: 'Subscriptions canceled in the selected period. Its card shows a chart of cancellations, with a comparison change when available.' },
      { title: 'Active trials', text: 'Trials currently running, before the customer has paid. The card uses a line chart to show how the active-trial level changes over time.' },
      { title: 'New trials', text: 'Free trials started in the selected period. Use its chart to see when new trial activity occurred.' },
      { title: 'Trial conversion', text: 'The percentage of trials that ended in the selected period and became paid subscriptions. This is based on trials that ended, rather than every trial that started during that period.' },
    ],
    details: [
      { title: 'Your choice of Info rows.', text: 'Show one, two or three metrics in Paddle Info. Choose from revenue, orders, MRR, active subscriptions, average order value, earnings, refunds, new and canceled subscriptions, active trials, new trials and trial conversion.', image: '/images/features-own-page/paddle-widget/paddle-your-choice-of-Info-rows.png', size: 'small' },
      { title: 'A trend for any metric.', text: 'Choose one of the 12 metrics for Paddle Trend. Its compact chart shows the selected metric over your chosen reporting period.', image: '/images/features-own-page/paddle-widget/paddle-a-trend-for-any-metric.png', size: 'wide' },
      { title: 'Periods for daily checks and longer views.', text: 'Select today, yesterday, the last 7, 28, 30 or 90 days, this week, last complete week, this month, last complete month or all time. Each widget keeps its own period setting.', image: '/images/features-own-page/paddle-widget/paddle-periods-for-daily-checks-and-longer-views.png', size: 'wide' },
      { title: 'Revenue, earnings and refunds.', text: 'See completed sales after checkout discounts, before taxes, fees and refunds. Track earnings after taxes and Paddle fees, approved refunds before tax, completed orders and average order value separately.', image: '/images/features-own-page/paddle-widget/paddle-revenue-earnings-and-refunds.png', size: 'wide' },
      { title: 'MRR and subscription activity.', text: 'Review monthly recurring revenue, active paying subscriptions, new subscriptions and cancellations. MRR and active subscriptions use Paddle Metrics API data when available; calculated estimates are used otherwise.', image: '/images/features-own-page/paddle-widget/paddle-mrr-and-subscription-activity.png', size: 'wide' },
      { title: 'Trials and conversion.', text: 'Track active trials, new trials and the share of trials that ended in the period and became paid subscriptions. Active trials are shown separately from paying subscriptions.', image: '/images/features-own-page/paddle-widget/paddle-trials-and-conversion.png', size: 'wide' },
      { title: 'Sales and refund notifications.', text: 'Enable alerts in LaunchMe’s Notch & Dynamic Island for sales, renewals and refunds. Combine multiple sales found in one check into a single notification; refunds are grouped separately.', image: '/images/features-own-page/paddle-widget/paddle-sales-and-refund-notifications.png', size: 'wide' },
      { title: 'Trial notifications.', text: 'Get notifications when a trial starts or converts to a paid subscription. Canceled-trial notifications have a separate switch and are off by default.', image: '/images/features-own-page/paddle-widget/paddle-trial-notifications.png', size: 'wide' },
      { title: 'Choose how often to check for events.', text: 'In the API connection panel, choose a check interval of 1, 2, 5, 10 or 15 minutes when notifications are enabled. This controls event checks, rather than a separate refresh schedule for every dashboard metric. Use Sync now for a manual update.', image: '/images/features-own-page/paddle-widget/paddle-сhoose-how-often-to-check-for-events.png', size: 'wide' },
    ],
    setup: [
      'Add Paddle Info or Paddle Trend to your LaunchMe Dock, then choose Add Paddle API on the widget.',
      'In Paddle, open Developer tools → Authentication and create an API key with these read permissions: transaction.read, adjustment.read, subscription.read, product.read, price.read and metrics.read. Write permissions are not needed.',
      'Paste the key into LaunchMe and select Connect and Sync. The initial sync may take a few minutes.',
      'Hover over the widget and open its settings to choose the period and metrics. For notifications, enable LaunchMe Notch in Settings → Notch, then use Notify in Notch & Dynamic Island in the API connection panel.',
    ],
    faqs: [
      { question: 'How can I check Paddle sales on my Mac without opening the Paddle dashboard?', answer: 'Create a Paddle Billing API key with read permissions, add Paddle Info or Paddle Trend to your LaunchMe Dock and paste the key into the widget. Your selected metrics, such as today’s revenue, orders and MRR, then stay in the Dock. Optionally, enable LaunchMe Notch to get sales notifications; LaunchMe checks for new events every 2 minutes by default.' },
      { question: 'Can I get Paddle subscription renewal alerts on my Mac?', answer: 'Yes. Renewals appear alongside new sales and refunds in LaunchMe’s Notch & Dynamic Island once LaunchMe Notch is enabled. When combining is on, several sales and renewals found in one check are shown as one notification.' },
      { question: 'Is Paddle Widget a Free or PRO feature?', answer: 'Paddle Widget is part of LaunchMe PRO. LaunchMe offers a 7-day free trial so you can try PRO features.' },
      { question: 'Does it work with Paddle Billing or Paddle Classic?', answer: 'The widget connects to the Paddle Billing API at api.paddle.com. Paddle Classic is not supported by this connection.' },
      { question: 'Why might the numbers differ from my Paddle dashboard?', answer: 'Days are counted in UTC. Revenue means completed sales after checkout discounts, before taxes, fees, refunds or chargebacks, counted when payment was collected. Amounts are displayed automatically in the currency set in Paddle. MRR and active subscriptions use Paddle Metrics API data when available. If those metrics are unavailable, LaunchMe estimates them from subscriptions, so they can differ. Check that the key includes metrics.read, then sync again.' },
      { question: 'Are notifications instant?', answer: 'Notifications use periodic event checks, with a default interval of 2 minutes and choices from 1 to 15 minutes. They require LaunchMe Notch to be enabled and a working Paddle connection. Historical events from before notifications were enabled are not replayed as new alerts.' },
      { question: 'Where are my API key and synced data stored?', answer: 'The API key is stored in macOS Keychain. LaunchMe syncs directly from Paddle and caches data on your Mac. In the API connection panel, choose Delete key and local data to remove the stored connection and cache.' },
    ],
    related: ['dock-weather', 'dock-music', 'dock-system-stats', 'dock-time'],
  },
];

featurePages[0].service = 'Paddle';
featurePages[0].related = ['dock-polar-widget', 'dock-stripe-widget', 'dock-dodo-payments-widget', 'dock-revenuecat-widget'];
featurePages.push(...createBusinessPages(featurePages[0]));

featurePages.push(breaksPage);

featurePages.push(chatgptPluginPage);
