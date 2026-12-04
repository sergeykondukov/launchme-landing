import unittest
from faq import derived_messages

SOURCE='''<script type="application/ld+json">{"@type":"FAQPage","mainEntity":[{"@type":"Question","name":"What is it?","acceptedAnswer":{"@type":"Answer","text":"Old schema answer."}}]}</script><button class="accordion-trigger">What is it?</button><div class="accordion-panel"><p>Use <strong>LaunchMe</strong> for apps &amp; files.</p></div>'''

class FAQTests(unittest.TestCase):
    def test_structured_answer_is_built_from_visible_translation(self):
        messages={'What is it?':'Что это?','Use':'Используйте','LaunchMe':'LaunchMe','for apps & files.':'для приложений и файлов.'}
        result=derived_messages(SOURCE,messages)
        self.assertEqual(result,{'Old schema answer.':'Используйте LaunchMe для приложений и файлов.'})
    def test_incomplete_visible_answer_cannot_generate_schema(self):
        result=derived_messages(SOURCE,{'What is it?':'Что это?','Use':'Используйте','LaunchMe':'LaunchMe'})
        self.assertEqual(result,{})
    def test_translation_cannot_inject_html_into_schema_answer(self):
        messages={'What is it?':'Что это?','Use':'<b>Text</b>','LaunchMe':'LaunchMe','for apps & files.':'& data.'}
        result=derived_messages(SOURCE,messages)
        self.assertEqual(result['Old schema answer.'],'<b>Text</b> LaunchMe & data.')

if __name__=='__main__':unittest.main()
