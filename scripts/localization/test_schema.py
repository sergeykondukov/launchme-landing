import json
import unittest
from schema import text_spans, encode_text, localize_page_metadata
from catalog import Inventory

class SchemaTests(unittest.TestCase):
    def test_extracts_nested_text_but_not_offer_identifiers(self):
        value={'@type':'SoftwareApplication','name':'LaunchMe','description':'A launcher','offers':{'price':'4.99','priceCurrency':'USD','url':'https://checkout.example.com/'},'featureList':['Widgets','Clipboard']}
        source=json.dumps(value)
        spans=text_spans(source)
        self.assertEqual([value for _,_,value in spans],['LaunchMe','A launcher','Widgets','Clipboard'])
        for start,end,value in spans:self.assertEqual(json.loads(source[start:end]),value)

    def test_inventory_keeps_json_escaping_separate_from_html(self):
        text='<script type="application/ld+json">{"description":"Apps & files"}</script>'
        parser=Inventory(text);parser.feed(text);parser.close()
        self.assertEqual(list(parser.units.values()),['Apps & files'])
        start,end,kind=next(iter(parser.spans.values()))
        self.assertEqual(kind,'json')
        self.assertEqual(json.loads(text[start:end]),'Apps & files')
        encoded=encode_text('A "quote" </script> & <tag>')
        self.assertNotIn('</script>',encoded)
        self.assertEqual(json.loads(encoded),'A "quote" </script> & <tag>')

    def test_localizes_page_identity_and_preserves_commerce(self):
        source={'@graph':[{'@type':'SoftwareApplication','@id':'https://launchmeapp.com/#app','offers':{'price':'4.99','priceCurrency':'USD','url':'https://launchmeapp.com/paddle/'}},{'@type':'Article','url':'https://launchmeapp.com/blog/a.html','mainEntityOfPage':{'@type':'WebPage','@id':'https://launchmeapp.com/blog/a.html'}}]}
        result=localize_page_metadata(source,'de',{'https://launchmeapp.com/blog/a.html':'https://launchmeapp.com/de/blog/a.html'})
        self.assertEqual(result['@graph'][0],source['@graph'][0])
        self.assertEqual(result['@graph'][1]['inLanguage'],'de')
        self.assertEqual(result['@graph'][1]['mainEntityOfPage']['@id'],'https://launchmeapp.com/de/blog/a.html')

    def test_invalid_source_schema_fails(self):
        with self.assertRaises(ValueError):text_spans('{"name":')

if __name__=='__main__':unittest.main()
