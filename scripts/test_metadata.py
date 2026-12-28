import unittest
from unittest.mock import patch

import metadata


class MetadataTests(unittest.TestCase):
    def setUp(self):
        self.repo = dict(name='example', id=1, language='Python', description=None,
                         private=True, pushed_at='2026-01-01', topics=['custom'])
        self.intro = 'This service runs FastAPI and Redis to process incoming search requests.'

    def test_plain_intro(self):
        doc = '# Title\n\n[![CI](image)](url)\n\n' + self.intro
        self.assertEqual(metadata.summary(doc), (self.intro, False))
        self.assertEqual(metadata.summary('# Title only'), ('', False))

    def test_tags(self):
        tags = metadata.topics(self.repo, self.intro + ' PrivateProjectName')
        self.assertEqual(set(tags), {'custom', 'redis', 'python', 'fastapi'})
        self.repo['topics'] = [f'topic-{n}' for n in range(20)]
        self.assertEqual(metadata.topics(self.repo, self.intro), self.repo['topics'])

    def test_regression_tests_are_not_a_statistical_method(self):
        self.assertNotIn('regression', metadata.topics(self.repo, 'Run the software regression suite.'))
        self.assertIn('regression', metadata.topics(self.repo, 'We use linear regression for pricing.'))

    @patch('metadata.api', return_value=[])
    def test_manual_edits_are_preserved(self, api):
        self.repo['description'] = 'Custom introduction'
        self.assertEqual(metadata.changes(self.repo, '/example', 'README.md', self.intro)[0],
                         self.repo['description'])
        text = f'<!-- github-description: {self.intro} -->'
        self.assertEqual(metadata.changes(self.repo, '/example', 'README.md', text)[0], self.intro)

    @patch('metadata.readme')
    @patch('metadata.api')
    def test_generated_summary_follows_readme(self, api, readme):
        api.return_value = [{'sha': 'new'}, {'sha': 'old'}]
        readme.return_value = ('README.md', self.intro)
        self.repo['description'] = self.intro
        new = self.intro.replace('Redis', 'PostgreSQL')
        self.assertEqual(metadata.changes(self.repo, '/example', 'README.md', new)[0], new)

    @patch('metadata.time.sleep')
    @patch('metadata.readme')
    @patch('metadata.api')
    def test_write_and_verify(self, api, readme, sleep):
        readme.return_value = ('README.md', self.intro)
        api.side_effect = [self.repo, {'description': self.intro},
                           {'names': ['python', 'custom', 'redis', 'fastapi']}]
        self.assertEqual(metadata.review(self.repo, True), (True, True))
        self.assertEqual(api.call_args_list[1].args[1:], ('PATCH', {'description': self.intro}))
        self.assertEqual(api.call_args_list[2].args[1], 'PUT')

    @patch('metadata.api')
    def test_exclusions(self, api):
        base = dict(owner={'login':metadata.OWNER}, archived=False, fork=False, disabled=False)
        api.side_effect = [{'login':metadata.OWNER}, [dict(base, id=i) for i in metadata.SKIP]]
        self.assertEqual(list(metadata.inventory()), [])
