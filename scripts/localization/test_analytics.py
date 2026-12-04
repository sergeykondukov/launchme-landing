import json
import unittest

from catalog import ROOT
from rendering import runtime_assets


class AnalyticsTests(unittest.TestCase):
    def test_localized_consent_script_sends_page_language_only_in_existing_config(self):
        messages = json.loads((ROOT / 'localization/messages/de.json').read_text())['messages']
        source = runtime_assets('de', messages)['localized-assets/de/js/cookie-consent.js']
        self.assertIn("window.gtag('config', GA_ID, { content_language: \"de\" });", source)
        self.assertNotIn("window.gtag('config', GA_ID);", source)
        # Still loaded only inside the consent-gated loader.
        self.assertLess(source.index('function loadAnalytics'), source.index('content_language'))

    def test_language_switch_event_uses_reporting_parameters(self):
        source = (ROOT / 'js/site-languages.js').read_text()
        self.assertIn("'language_switch'", source)
        self.assertIn('previous_language', source)
        self.assertIn('target_language', source)


if __name__ == '__main__':
    unittest.main()
