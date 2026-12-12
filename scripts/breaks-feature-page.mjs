export const breaksPage = {
  slug: 'breaks', title: 'Breaks for Mac', service: 'Breaks', plan: 'PRO',
  metaTitle: 'Breaks for Mac — Work & Rest Reminders | LaunchMe',
  metaDescription: 'Find your rhythm of work and rest with LaunchMe Breaks. Keep timers in your Dock and Notch, schedule breaks, enjoy full-screen rest and explore your habits.',
  description: 'Find your rhythm of work and rest. Breaks reminds you to pause, keeps your timer in the Dock and Notch, and helps you notice long work sessions. Set your schedule, take a quiet full-screen break and see your habits over time.',
  // Temporary hero recording until Breaks media is ready.
  video: '/images/features-own-page/paddle-widget/features-mb-paddle.mp4',
  sections: [
    { title: 'Make room for regular breaks', paragraphs: [
      'Start with a simple rhythm: 30 minutes of work, 5 minutes of rest and a 15-minute long break after every fourth work session. Or build your own plan with 5–120 minutes of work, 2–30 minutes of short rest and 5–60 minutes of long rest. Schedule a long break every 2–12 sessions, or turn long breaks off.',
      'Choose your working days, start and finish times, and a separate lunch interval. Overnight shifts are supported too. Automatic tracking pauses outside your schedule, but you can start or resume work manually whenever you need to. You can also disable the schedule and enable an end-of-day reminder.',
    ], screenshots: [{ title: 'Work and break settings', description: 'Show work, short and long break durations alongside working days, work hours and the lunch interval.', caption: 'Set your work and rest rhythm, then choose when Breaks follows your schedule.' }] },
    { title: 'Your timer, right where you work', paragraphs: [
      'Choose a small, medium or large Dock widget. Depending on its size and state, it shows the current timer, Break Rhythm Score, daily work and rest totals, two daily progress rings and quick controls. Purple means work; turquoise means rest.',
      'Keep the timer and progress beside your Notch or Dynamic Island. Breaks can appear alongside music, with music in the center and the break activity at the sides. Hover to enlarge the elements or open the activity to reach its controls.',
      'Breaks tracking runs while its widget is in the enabled LaunchMe Dock. Keep the widget there to record your work and rest rhythm.',
    ], screenshots: [{ title: 'Dock widgets and Notch activity', description: 'Show all three Breaks widget sizes, plus the live timer beside the Notch with music in the center. Include purple work and turquoise rest states.', caption: 'Follow your timer in the Dock and Notch without leaving your work.' }] },
    { title: 'A pause that fits your day', paragraphs: [
      'Start a break early, skip it, return to work or snooze the reminder for 5 or 15 minutes. Pause tracking manually, pause for 30 minutes, resume or turn it off. Choose a warning 5–120 seconds before a break and enable sounds separately. Breaks can start rest automatically or wait for your confirmation.',
      'When planned rest ends, the timer shows extra time with a + sign. Confirm your return to work with a button, so finishing the countdown does not automatically mean you are working again.',
      'For a quieter pause, open full-screen rest on your connected displays. Slow waves, twinkling stars, Liquid Glass controls, the clock and a countdown accompany a reminder to step away and move a little. The Dock hides during rest. Snooze, skip, return to work or close the screen with Escape.',
    ], screenshots: [{ title: 'Full-screen rest', description: 'Show the rest screen with waves, stars, current time, the remaining break countdown and snooze, skip and return-to-work controls.', caption: 'A quiet full-screen reminder to step away from your Mac.' }] },
    { title: 'See the rhythm behind your working hours', paragraphs: [
      'The large widget combines your planned day with recorded work and rest on a scrollable timeline. Hold Command while scrolling to zoom between one and four visible hours. Hover over a segment for its type, start, finish and duration; after browsing, the timeline returns to the current period.',
      'Explore daily, weekly, monthly and yearly statistics, including earlier periods. Switch between BRS, time at the computer, counted breaks, total rest, skipped breaks, longest work session and tracked time. Charts and articles help you understand your recorded habits.',
      'Break Rhythm Score is LaunchMe’s 0–100 measure of break habits: regularity contributes 70% and rest volume 30%. One long rest does not make up for every extended work session. Short rests contribute by duration, but only a break of at least two minutes interrupts a continuous work session in the regularity calculation. Days without data are not scored as zero.',
      'BRS describes recorded break habits, not health or your whole day. LaunchMe does not determine whether you are sitting or walking and does not verify physical activity.',
    ], screenshots: [{ title: 'Timeline and break statistics', description: 'Show the large widget timeline with work and rest segments, plus the statistics window with a weekly chart, BRS and work and rest totals.', caption: 'Compare your planned day with recorded activity and explore your break habits.' }] },
    { title: 'A history grounded in recorded activity', paragraphs: [
      'Reading, watching videos, calls, games and a lack of keyboard input do not stop work tracking on their own. During a running break, keyboard or mouse input counts as work. Sleep and system lock are excluded, and unknown intervals are not added to work or rest.',
      'Link Breaks with LaunchMe Pomodoro to share one timer, coordinated work and rest periods, and synchronized controls. Your history stays locally on this Mac with no time limit until you delete it. Export it as JSON or delete it while preserving your schedule and reminder settings. There is no automatic cloud sync.',
      'Choose system, light or dark panel appearance. Breaks supports 18 interface languages. For screenshots and videos, a demo mode supplies work, rest or paused values in every widget size while real tracking continues separately. Enable it from the context menu or with Shift–Command–T while hovering over the widget; it resets when you quit LaunchMe.',
    ] },
    { title: 'What is BRS? Break Rhythm Score explained', paragraphs: [
      'BRS is a 0–100 habit score created by LaunchMe to make your recorded work and break rhythm easier to understand. It combines the length of work sessions between qualifying breaks with the amount of rest relative to computer work. Regularity contributes 70% of the score, and rest volume contributes 30%.',
      'One long rest does not replace regular pauses throughout the day in this calculation. Breaks shorter than two minutes contribute to rest duration but do not reset a continuous work session for regularity. Use BRS alongside tracked time, your longest work session and the individual work and rest metrics. Days without data are not counted as zero.',
    ], note: 'BRS is an approximate LaunchMe habit score. It has not undergone clinical validation and does not measure blood pressure, disease risk or overall health. Computer activity cannot establish whether you are sitting, standing or walking.' },
    { title: 'Why take movement breaks during computer work?', paragraphs: [
      'A break reminder for Mac can help you make room for movement during a busy day. WHO recommends limiting sedentary time and replacing it with physical activity of any intensity. LaunchMe Breaks provides reminders and recorded-time feedback; it cannot verify what you do during a pause.',
      'A large 2024 observational study in JACC associated greater sedentary time with higher risks of heart failure and cardiovascular mortality, including among people meeting recommended exercise levels. An association does not prove that a particular desk routine causes disease, or that a break timer prevents it.',
    ], sources: [
      { title: 'WHO — Physical activity and sedentary behaviour', url: 'https://www.who.int/news-room/fact-sheets/detail/physical-activity' },
      { title: 'Ajufo et al. — Sedentary behavior and cardiovascular outcomes, JACC (2024)', url: 'https://www.jacc.org/doi/10.1016/j.jacc.2024.10.065' },
    ] },
    { title: 'What research says about short, frequent walking breaks', paragraphs: [
      'In a small randomized crossover trial with 11 adults, Duran and colleagues tested several walking-break patterns. Five minutes of walking every 30 minutes improved the post-meal glucose response compared with uninterrupted sitting; several tested patterns reduced systolic blood pressure. These were short-term laboratory results, not evidence of long-term disease prevention.',
      'A 2024 systematic review by Yin and colleagues examined how often sitting should be interrupted. The authors noted that precise conclusions about the optimal frequency remain poorly defined. Breaks lets you customize your schedule; its default timer is not a clinically established prescription.',
    ], sources: [
      { title: 'Duran et al. — Breaking up prolonged sitting: randomized crossover trial (2023)', url: 'https://pubmed.ncbi.nlm.nih.gov/36728338/' },
      { title: 'Yin et al. — Frequency of sitting interruptions: systematic review and meta-analysis (2024)', url: 'https://pubmed.ncbi.nlm.nih.gov/39630056/' },
    ] },
    { title: 'Walking breaks, energy, mood and cerebral blood flow', paragraphs: [
      'In a 2018 crossover study of 15 adults, Carter and colleagues found that two-minute walking breaks every 30 minutes prevented the reduction in cerebral blood flow seen during four hours of uninterrupted sitting. This does not establish that breaks prevent dementia or improve cognition in everyone.',
      'A 2016 randomized crossover study of 30 sedentary adults also examined short hourly walking bouts and reported improvements in self-perceived energy and mood compared with prolonged sitting. Individual responses and real-world routines can differ from laboratory conditions.',
      'Use Breaks to notice long recorded work sessions and plan regular pauses. A higher BRS has not been shown to lower disease risk. Reminders complement overall physical activity, appropriate ergonomics and individual medical care.',
    ], sources: [
      { title: 'Carter et al. — Walking breaks and cerebral blood flow (2018)', url: 'https://pubmed.ncbi.nlm.nih.gov/29878870/' },
      { title: 'Bergouignan et al. — Activity breaks, energy and mood (2016)', url: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC5094084/' },
    ] },
  ],
  details: [
    { title: 'Your own work and rest plan.', text: 'Customize work, short breaks and long breaks. Start with 30 minutes of work and 5 minutes of rest, with a longer pause after every fourth session.', size: 'wide' },
    { title: 'A schedule that fits your hours.', text: 'Choose working days, overnight shifts and a lunch interval. Resume manually outside the schedule and get a reminder when your workday ends.', size: 'wide' },
    { title: 'Three Dock widget sizes.', text: 'Keep a compact timer or make room for daily totals, BRS, progress rings and controls. Purple for work, turquoise for rest.', size: 'small' },
    { title: 'Your day on a timeline.', text: 'Compare planned periods with recorded activity. Scroll, use Command + scroll to zoom and hover for the details of each segment.', size: 'wide' },
    { title: 'Live in your Notch and Island.', text: 'Follow time and progress beside your Notch or Dynamic Island, even while music stays in the center. Open the activity for controls.', size: 'wide' },
    { title: 'Full-screen time to unwind.', text: 'Slow waves, stars and a countdown on your connected displays. Step away, snooze, skip or return to work when you are ready.', size: 'wide' },
    { title: 'Flexible reminders.', text: 'Choose a warning 5–120 seconds ahead, optional sounds and automatic or confirmed rest. Snooze for 5 or 15 minutes, or pause tracking for 30 minutes.', size: 'small' },
    { title: 'Understand your break habits.', text: 'Explore work, rest, skipped breaks and your longest session across days, weeks, months and years. BRS measures recorded break habits, not health.', size: 'wide' },
    { title: 'One timer with Pomodoro.', text: 'Link Breaks and LaunchMe Pomodoro for shared work, short rest and long rest periods, with controls that stay in sync.', size: 'wide' },
    { title: 'Your history stays on your Mac.', text: 'Keep your history locally with no time limit until you delete it. Export JSON or clear history while keeping your settings. No automatic cloud sync.', size: 'small' },
  ],
  faqTitle: 'Breaks FAQ',
  faqs: [
    { question: 'When does Breaks track my time?', answer: 'Tracking works while the Breaks widget is in the enabled LaunchMe Dock. Your schedule can pause automatic tracking outside working hours, and you can start or resume manually at any time.' },
    { question: 'Does BRS measure health or physical activity?', answer: 'No. Break Rhythm Score describes the regularity and volume of recorded breaks. It does not assess health, detect walking or sitting, or confirm that you moved away from your Mac. Days without data are not treated as zero.' },
    { question: 'Does inactivity automatically count as rest?', answer: 'No. Reading, video, calls, games and no input do not stop work tracking by themselves. During a running break, keyboard or mouse input counts as work. Sleep and system lock are excluded; unknown intervals are not filled in.' },
    { question: 'Can I postpone a break or start one early?', answer: 'Yes. Start rest early, skip a break, snooze for 5 or 15 minutes, or return to work. You can pause tracking manually or for 30 minutes. After planned rest ends, extra time appears with a + sign until you confirm your return to work.' },
    { question: 'Can Breaks work with Pomodoro?', answer: 'Yes. Link it to LaunchMe Pomodoro to use a shared timer and coordinated work, short rest and long rest periods. Controls synchronize between both features.' },
    { question: 'Where is my history stored?', answer: 'On this Mac, with no time limit until you delete it, without automatic cloud synchronization. Export it as JSON or delete the history; your schedule and reminder settings are kept.' },
  ],
  related: ['dock-time', 'dock-music', 'dock-system-stats', 'dock-weather'],
};
