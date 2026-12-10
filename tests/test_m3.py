import io
import json
from contextlib import redirect_stdout
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import examshell as app
from m2.grader import grade, initialize, QUESTIONS
from m2 import answers


class M3Tests(unittest.TestCase):
    def tearDown(self):
        app.LEVELS = {i: [q for q, p in QUESTIONS.items()
                         if not q.startswith('py_') and p.parent.name == f'level{i}']
                      for i in range(1, 5)}

    def test_six_level_exam_resume_and_separate_progress(self):
        with tempfile.TemporaryDirectory() as tmp, redirect_stdout(io.StringIO()):
            home = Path(tmp)
            (home/'config.json').write_text('{"language":"en","onboarded":true}')
            (home/'progress.json').write_text('{"solved":["fizzbuzz"],"session":null}')
            def run(commands):
                with patch('builtins.input', side_effect=commands):
                    app.shell(home, milestone=3)
                return json.loads((home/'m3/progress.json').read_text())
            state = run(['/exam', '/quit'])
            self.assertEqual(state, run(['/quit']))
            self.assertIsNone(app.parse_questions('fizzbuzz'))
            for level in range(1, 7):
                session = state['session']
                q = session['question']
                self.assertIn(q, app.LEVELS[level])
                source = home/'m3/work'/session['id']/str(level)/q/app.filename(q)
                source.write_text(app.solution(q).read_text())
                state = run(['/grade', '/quit'])
            self.assertIsNone(state['session'])
            self.assertEqual(len(state['solved']), 6)
            self.assertEqual(json.loads((home/'progress.json').read_text())['solved'], ['fizzbuzz'])

    def test_failures_timeout_and_saved_python_answer(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            name = 'py_shadow_merge'
            source = initialize(name, root)
            for code in ['def shadow_merge(a, b): return []',
                         'def shadow_merge(a, b): raise ValueError("bad")',
                         'def shadow_merge(:', 'while True: pass']:
                source.write_text(code)
                self.assertFalse(grade(name, root)[0])
            code = app.solution(name).read_text()
            self.assertTrue(answers.validate(name, code)[0])
            saved = answers.save(root, name, code)
            self.assertEqual(saved.suffix, '.py')
            self.assertEqual(answers.new_solution(root, name), saved)
            source = initialize('py_cryptic_sorter', root)
            source.write_text('def cryptic_sorter(strings): return sorted(strings)')
            self.assertFalse(grade('py_cryptic_sorter', root)[0])

    def test_milestone_selection(self):
        with tempfile.TemporaryDirectory() as tmp, redirect_stdout(io.StringIO()):
            with patch('builtins.input', return_value='2'), patch.object(app, 'shell') as shell:
                app.select_milestone(Path(tmp))(Path(tmp))
                shell.assert_called_once_with(Path(tmp), None, milestone=3)
