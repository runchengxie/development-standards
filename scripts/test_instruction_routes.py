"""Keep the shared entry small and exercise the actual files shipped to agents."""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]


class InstructionRoutes(unittest.TestCase):
    def test_entry_and_routes(self):
        cases = {
            'workspace': 'launcher', 'i18n': 'locale', 'writing': 'uncertainties',
            'lifecycle': 'recovery', 'design': 'license', 'delivery': 'target branch',
            'github': 'Retry-After', 'isolation': 'production', 'config': '0600',
            'data': 'symlinks',
        }
        for suffix in ('', '.zh-CN'):
            entry = (ROOT / f'AGENTS{suffix}.md').read_text(encoding='utf-8')
            with self.subTest(locale=suffix):
                self.assertLessEqual(len(entry.encode()), 7168)
                self.assertEqual(len(re.findall(r'^## ', entry, re.M)), 8)
                self.assertEqual(set(re.findall(r'`([a-z0-9]+\.md)`', entry)),
                                 {f'{key}.md' for key in cases})
                for key, guard in cases.items():
                    body = (ROOT / 'docs/rules' / f'{key}{suffix}.md').read_text(encoding='utf-8')
                    self.assertGreater(len(body.splitlines()), 4)
                    self.assertRegex(body, r'(?m)^- .+')
                    if not suffix:
                        self.assertIn(guard.lower(), body.lower())

    def test_safety_scenarios(self):
        # Keep decisive checks in the files an agent reads for each operation.
        for name, english, chinese in [
            ('delivery', 'reproduce a defect', '复现'),
            ('delivery', 'prospective merge result', '合并结果'),
            ('github', 'query the remote state', '查询远端状态'),
            ('config', 'recovery paths', '恢复路径'),
            ('data', 'never overwrite', '不得覆盖'),
            ('isolation', 'exclude them from automatic task cleanup', '排除自动任务清理'),
        ]:
            for suffix, phrase in [('', english), ('.zh-CN', chinese)]:
                with self.subTest(rule=name, phrase=phrase):
                    path = ROOT / 'docs/rules' / f'{name}{suffix}.md'
                    self.assertIn(phrase, path.read_text(encoding='utf-8').lower())
