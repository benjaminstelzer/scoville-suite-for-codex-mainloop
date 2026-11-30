import importlib.util
import unittest
from pathlib import Path

SHARED = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('description_builder', SHARED/'build/build_suite.py')
builder = importlib.util.module_from_spec(spec)
spec.loader.exec_module(builder)


class DescriptionContractTests(unittest.TestCase):
    def test_workflow_chart_is_rendered(self):
        root=SHARED.parent/'scoville-suite'
        config=builder.load(root, 'codex')
        workflow=next(m for m in config['members'] if m['name']=='scoville-workflow-for-codex')
        text=builder.readme(root,workflow,config=config).decode()
        self.assertRegex(text, r'```mermaid\n(?:%%[^\n]*\n)*flowchart TD\n')

    def test_descriptions_fit_what_codex_shows(self):
        # Codex shows a model about the first 246 characters of a description; see skills/AGENTS.md.
        root = SHARED.parent / 'scoville-suite'
        for profile, layout in [('general', 'standalone'), ('general', 'suite'), ('codex', 'suite'), ('codex', 'standalone')]:
            config = builder.load(root, profile, layout)
            for member in config['members']:
                with self.subTest(profile=profile, layout=layout, member=member['name']):
                    skill = builder.payload(root, member, config)[member['name'] + '/SKILL.md'].decode('utf-8')
                    line = next(l for l in skill.splitlines() if l.startswith('description:'))
                    description = line[len('description:'):].strip().strip('"').strip("'")
                    self.assertLessEqual(len(description), 240, description)


if __name__=='__main__':
    unittest.main()
