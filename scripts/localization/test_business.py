import unittest
from business import assert_business_unchanged

class BusinessTests(unittest.TestCase):
    def test_rejects_changed_price(self):
        source='<p class="dock-plan__price">$2.99</p>'
        with self.assertRaisesRegex(ValueError,'prices'):assert_business_unchanged(source,source.replace('2.99','1.99'),'/pricing/')
    def test_rejects_changed_callback_and_download(self):
        for href in ('launchme://paddle-checkout/complete?_ptxn=abc','/paddle/?_ptxn=abc','/updates/LaunchMe.dmg'):
            source=f'<a href="{href}">Download</a>'
            with self.assertRaisesRegex(ValueError,'links'):assert_business_unchanged(source,source.replace(href,href+'x'),'/pricing/')
    def test_rejects_changed_inline_checkout_logic(self):
        source='<script>checkout.open({id:123});</script>'
        with self.assertRaisesRegex(ValueError,'inlineScripts'):assert_business_unchanged(source,source.replace('123','456'),'/pricing/')
    def test_allows_translated_labels_with_same_sales(self):
        source='<a href="/paddle/?_ptxn=abc">Buy</a><p class="dock-plan__price">$2.99</p>'
        assert_business_unchanged(source,source.replace('Buy','Acheter'),'/pricing/')
    def test_rejects_changed_theme_download_and_filename(self):
        source='<a href="/spaces/theme/a.launchmetheme" download="a.launchmetheme">Download</a>'
        for changed in (source.replace('/spaces/theme/a.launchmetheme','/spaces/theme/b.launchmetheme'), source.replace('download="a.launchmetheme"','download="b.launchmetheme"')):
            with self.assertRaisesRegex(ValueError,'downloads'):assert_business_unchanged(source,changed,'/spaces-themes/')

    def test_rejects_changed_offer_currency(self):
        source='<script type="application/ld+json">{"offers":{"price":"2.99","priceCurrency":"USD"}}</script>'
        with self.assertRaisesRegex(ValueError,'offers'):assert_business_unchanged(source,source.replace('USD','EUR'),'/pricing/')

if __name__=='__main__':unittest.main()
