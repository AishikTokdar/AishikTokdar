import unittest

from projects import GROUPS, category, update_projects


def project(number, name, **fields):
    return dict(id=number, name=name, owner={'login': 'AishikTokdar'},
                private=False, pushed_at='2026-01-01T15:00:00Z') | fields


class TestProjects(unittest.TestCase):
    template = 'Intro\n' + '\n'.join(
        f'<!-- projects:{key} -->\n<!-- /projects:{key} -->' for key in GROUPS)

    def test_discovery_and_refresh(self):
        repos = [project(1, 'Alpha'), project(2, 'Beta', topics=['fastapi'])]
        page = update_projects(self.template, repos)
        self.assertLess(page.index('Beta'), page.index('Alpha'))
        repos[0].update(pushed_at='2026-02-03T01:00:00Z', description='<b> & \nupdates')
        repos.append(project(3, 'New-project', topics=['fpga']))
        page = update_projects(page, repos)
        self.assertLess(page.index('Alpha'), page.index('Beta'))
        self.assertIn('&lt;b&gt; &amp; updates', page)
        self.assertIn('03 Feb 2026', page)
        self.assertIn('New-project', page)
        self.assertEqual(page, update_projects(page, repos))
        repos[0]['private'] = True
        self.assertNotIn('Alpha', update_projects(page, repos))

    def test_exclusions(self):
        repos = [project(647742485, 'renamed'), project(647747157, 'second'),
                 project(5, 'hidden', private=True), project(6, 'other', owner={'login': 'other'})]
        self.assertEqual(update_projects(self.template, repos), update_projects(self.template, []))

    def test_groups(self):
        for topic, key in [('rag','models'), ('fastapi','software'), ('vlsi','silicon'),
                           ('esp32','devices'), ('study-guide','notes')]:
            self.assertEqual(category(project(1, 'example', topics=[topic])), key)
