"""Regression tests for the optional German Sol article check."""

import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[2]
SCRIPT = ROOT / 'members/scoville-clear-prose/scoville-clear-prose/scripts/rhythm.py'
spec = importlib.util.spec_from_file_location('clear_prose_rhythm', SCRIPT)
rhythm = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rhythm)

PASSAGE = (
    'Vorne auf der Bühne stehen zehn Pulte im Halbkreis. Neben jedem Pult steht eine kleine Lampe. '
    'Der Hausmeister schaltet das Licht ein. Im Saal wird es auf einmal sehr hell. '
    'Der erste Geiger sucht in seiner Tasche nach Noten. Eine Kollegin hält ihm die Tür auf.'
)
ARTICLE = (
    'Es ist still. Auf den Stühlen in der letzten Reihe liegen jetzt noch die Mäntel und die '
    'schweren Taschen der Musiker vom Vorabend. ' + PASSAGE +
    ' Die anderen warten mit ihren Instrumenten und den großen Kästen vor der schmalen Treppe '
    'neben dem Eingang zur Bühne. Dann geht es los.'
)


class SolArticleTests(unittest.TestCase):
    def test_only_first_extra_passage_and_offsets(self):
        text = ARTICLE + '\n\n' + ARTICLE
        regular = rhythm.analyze(text, 'de')
        self.assertEqual(regular['status'], 'no_flag')
        extra = rhythm.analyze(text, 'de', sol_article=True)
        self.assertEqual(extra['status'], 'review')
        hit, = extra['passages']
        self.assertEqual(hit['kind'], 'low_variation_six')
        self.assertEqual(hit['passage'], PASSAGE)
        self.assertEqual(hit['start'], text.index(PASSAGE))
        self.assertEqual(text[hit['start']:hit['end']], PASSAGE)
        self.assertEqual(extra, dict(regular, status='review', passages=[hit]))

    def test_ordinary_marks_take_precedence(self):
        repeated = 'Wir holen den Schlüssel ab. Wir bringen den Schlüssel zurück. '
        text = ARTICLE + '\n\n' + repeated * 2
        regular = rhythm.analyze(text, 'de')
        self.assertEqual(regular['status'], 'review')
        self.assertEqual(rhythm.analyze(text, 'de', sol_article=True), regular)

    def test_language_context_and_boundaries(self):
        for language, text in [
            ('en', ARTICLE), ('de', PASSAGE), ('de', '„' + ARTICLE + '“'),
            ('de', ARTICLE.replace('Im Saal', '\n\n# Pause\n\nIm Saal')),
            ('de', ARTICLE.replace('Im Saal', '\n\n> Pause\n\nIm Saal')),
            ('de', ARTICLE.replace('Im Saal', '„Im Saal').replace('hell.', 'hell.“')),
        ]:
            with self.subTest(language=language, text=text):
                self.assertEqual(rhythm.analyze(text, language, sol_article=True),
                                 rhythm.analyze(text, language))

    def test_cli_and_comparisons_agree_on_both_sides(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'Bühne.md'
            path.write_text(ARTICLE, encoding='utf-8-sig')

            def invoke(*args):
                return json.loads(subprocess.check_output(
                    [sys.executable, '-X', 'utf8', SCRIPT, path, '--lang', 'de', *args]))

            full = invoke('--sol-article')
            self.assertEqual(full, rhythm.analyze(ARTICLE, 'de', sol_article=True))
            for mode in ('--agent', '--alternative'):
                self.assertEqual(invoke('--sol-article', mode)['passages'], [PASSAGE])
            self.assertEqual(invoke('--compare', path)['original_status'], 'no_flag')
            pair = invoke('--sol-article', '--compare', path)
            self.assertEqual(pair['original_status'], 'review')
            self.assertEqual(pair['revision_status'], 'review')
            self.assertEqual(pair['remaining_passages'], full['passages'])
            self.assertEqual(pair['lengths_before'], pair['lengths_after'])


if __name__ == '__main__':
    unittest.main()
