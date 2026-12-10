import io
import json
from contextlib import redirect_stdout
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest
from unittest.mock import patch

import examshell as app
from m2 import answers
from m2.cases import FUNCTION, PROGRAM
from m2.grader import QUESTIONS, grade, initialize


class ExamTests(unittest.TestCase):
    def test_compiler_warnings_fail_before_running_cases(self):
        warnings = {
            'unused-variable': 'void warning_probe(void) { int unused; }',
            'unused-parameter': 'void warning_probe(int unused) {}',
        }
        with tempfile.TemporaryDirectory() as tmp:
            for q in ('fizzbuzz', 'ft_atoi', 'do_op'):
                for warning, code in warnings.items():
                    with self.subTest(q=q, warning=warning):
                        d = Path(tmp) / q / warning
                        p = initialize(q, d)
                        shutil.copyfile(app.solution(q), p)
                        if q == 'do_op':
                            (d / 'helper.c').write_text(code)
                        else:
                            with p.open('a') as source:
                                source.write('\n' + code + '\n')
                        with patch('m2.grader.subprocess.run', wraps=subprocess.run) as run:
                            ok, msg = grade(q, d)
                        self.assertFalse(ok, msg)
                        self.assertIn(warning, msg)
                        self.assertEqual(run.call_count, 1, 'Failed builds must not run test cases')

    def test_all_reference_solutions(self):
        self.assertEqual({q for q in QUESTIONS if not q.startswith('py_')}, set(FUNCTION) | set(PROGRAM))
        with tempfile.TemporaryDirectory() as tmp:
            for q in QUESTIONS:
                d=Path(tmp)/q
                p=initialize(q,d)
                new=QUESTIONS[q]/answers.NEW
                for ref in (app.solution(q),app.solution(q,True),*([new] if new.is_file() else [])):
                    with self.subTest(q=q,ref=ref.name):
                        shutil.copyfile(ref,p)
                        ok, msg=grade(q,d)
                        self.assertTrue(ok,msg)

    def test_addanswer_and_answer_new(self):
        q = 'ft_strlen' if 'ft_strlen' in QUESTIONS else 'ft_atoi'
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp)
            (home/'config.json').write_text('{"language":"tr","onboarded":true}')
            state = lambda: json.loads((home/'progress.json').read_text())
            def run(commands):
                out = io.StringIO()
                with redirect_stdout(out), patch('builtins.input', side_effect=commands), \
                     patch('m2.answers.contribute', return_value='PUSHED') as send:
                    app.shell(home)
                return out.getvalue(), send
            run([f'/practice {q}', '/quit'])
            s = state()['session']
            p = home/'work'/s['id']/'1'/q/app.filename(q)
            out, send = run(['/answer new', '/addanswer', '/quit'])
            self.assertIn('/addanswer', out)
            self.assertIn('Teslim dosyası boş', out)
            p.write_text('int nope;')
            out, send = run(['/addanswer', '/quit'])
            self.assertIn('kaydedilmedi', out)
            send.assert_not_called()
            self.assertFalse(answers.local_path(home, q).exists())
            source = app.solution(q, True).read_text() + '\n/* mine */\n'
            p.write_text(source)
            out, send = run(['/addanswer', '/answer new', '/diff new', '/quit'])
            send.assert_called_once_with(q, source)
            self.assertIn('PUSHED', out)
            self.assertIn('/* mine */', out)
            self.assertIn('Kodlar aynı.', out)
            self.assertEqual(state()['session']['question'], q, '/addanswer must not submit')
            self.assertEqual(state()['solved'], [])
            self.assertIn('Kullanım', run(['/answer bogus', '/quit'])[0])

    def test_contribute_pushes_or_opens_pr(self):
        q = 'ft_atoi'
        relative = str((QUESTIONS[q]/answers.NEW).relative_to(answers.ROOT))
        git = lambda *a: subprocess.run(['git', *a], check=True, capture_output=True, text=True).stdout
        with tempfile.TemporaryDirectory() as tmp:
            origin, root = Path(tmp)/'origin.git', Path(tmp)/'install'
            git('init', '--quiet', '--bare', '-b', 'main', str(origin))
            git('clone', '--quiet', str(origin), str(root))
            for k, v in (('user.name', 'T'), ('user.email', 't@example.com')):
                git('-C', str(root), 'config', k, v)
            (root/'README.md').write_text('x')
            git('-C', str(root), 'add', '.'); git('-C', str(root), 'commit', '-qm', 'init')
            git('-C', str(root), 'push', '-q', 'origin', 'HEAD:main')
            msg = answers.contribute(q, 'int a;\n', root=root, gh='')
            self.assertIn('main', msg)
            self.assertEqual(git('-C', str(origin), 'show', f'main:{relative}'), 'int a;\n')
            self.assertEqual(git('-C', str(root), 'status', '--porcelain'), '', 'install tree must stay clean')
            self.assertIn('zaten', answers.contribute(q, 'int a;\n', root=root, gh=''))
            # Without push access a fork branch is pushed and a PR is opened.
            git('-C', str(root), 'remote', 'set-url', 'origin', str(origin))
            calls, real = [], answers.run
            def fake(cmd, cwd=None, timeout=60):
                calls.append(cmd)
                if cmd[0] == 'gh':
                    return {'user': 'octo', 'pr': 'https://github.com/o/r/pull/1'}.get(cmd[1] if cmd[1] != 'api' else 'user', '')
                if 'push' in cmd and 'origin' not in cmd:
                    return ''
                if cmd[-2:] == ['get-url', 'origin']:
                    return 'git@github.com:o/r.git'
                return real(cmd, cwd, timeout)
            with patch('m2.answers.run', side_effect=fake), patch('m2.answers.can_push', return_value=False):
                msg = answers.contribute(q, 'int b;\n', root=root, gh='gh')
            self.assertIn('pull/1', msg)
            self.assertIn(['gh', 'repo', 'fork', 'o/r', '--clone=false'], calls)
            self.assertTrue(any('https://github.com/octo/r.git' in c for c in calls))
            self.assertFalse(any(c[-2:] == ['origin', 'HEAD:refs/heads/main'] for c in calls if 'push' in c))
            self.assertEqual(git('-C', str(origin), 'show', f'main:{relative}'), 'int a;\n')

    def test_exam_retry_resume_and_finish(self):
        with tempfile.TemporaryDirectory() as tmp:
            home=Path(tmp)
            (home/'config.json').write_text('{"language":"tr"}')
            def run(commands):
                out=io.StringIO()
                with redirect_stdout(out),patch('builtins.input',side_effect=commands),patch('getpass.getpass',return_value=''):
                    app.shell(home)
                return out.getvalue()
            state=lambda: json.loads((home/'progress.json').read_text())
            run(['/exam','/quit'])
            q=state()['session']['question']
            path=next((home/'work').rglob('*.c'))
            path.write_text(app.solution(q).read_text() + '\nvoid warning_probe(int unused) {}\n')
            self.assertIn('Derleme hatası:',run(['/grade','/quit']))
            self.assertEqual(q,state()['session']['question'])
            self.assertEqual(state()['solved'],[])
            path.write_text('int main(void){return 0;}')
            self.assertIn('Beklenen:',run(['/grade','/quit']))
            self.assertEqual(q,state()['session']['question'])
            for level in range(1,5):
                s=state()['session'];q=s['question']
                self.assertIn(q,app.LEVELS[level])
                p=home/'work'/s['id']/str(level)/q/app.filename(q)
                shutil.copyfile(app.solution(q),p)
                run(['/grade','/quit'])
            self.assertIsNone(state()['session'])
            self.assertEqual(len(state()['solved']),4)

    def test_exit_starts_fresh_and_quit_resumes(self):
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp)
            (home/'config.json').write_text('{"language":"tr"}')
            def run(commands):
                with redirect_stdout(io.StringIO()), patch('builtins.input', side_effect=commands), patch('getpass.getpass', return_value=''):
                    app.shell(home)
                return json.loads((home/'progress.json').read_text())
            first = run(['/exam', '/quit'])['session']
            self.assertIsNone(run(['exit'])['session'])
            second = run(['/exam', '/quit'])['session']
            self.assertNotEqual(first['question'], second['question'])
            self.assertNotEqual(first['id'], second['id'])
            self.assertEqual(run(['/quit'])['session'], second)

    def test_practice(self):
        s=dict(levels=[3,1],mode='ordered',repeat=False,index=0)
        solved=set(app.LEVELS[3])
        for q in app.LEVELS[1][1:]: solved.add(q)
        self.assertEqual(app.choose(s,solved),app.LEVELS[1][0])
        solved.add(app.LEVELS[1][0])
        self.assertIsNone(app.choose(s,solved))
        s.update(repeat=True,index=0)
        self.assertIn(app.choose(s,solved),app.LEVELS[3])
        s['index']+=1
        self.assertIn(app.choose(s,solved),app.LEVELS[1])
        s.update(mode='random',levels=[4])
        self.assertIn(app.choose(s,solved),app.LEVELS[4])

    def test_practice_select_questions(self):
        first = app.LEVELS[1][0]
        self.assertEqual(app.parse_questions(f'ft_itoa, 1 FT_ITOA'), ['ft_itoa', first])
        self.assertIsNone(app.parse_questions('nope'))
        self.assertIsNone(app.parse_questions('999'))
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp)
            (home/'config.json').write_text('{"language":"tr","onboarded":true}')
            def run(commands):
                out = io.StringIO()
                with redirect_stdout(out), patch('builtins.input', side_effect=commands):
                    app.shell(home)
                return out.getvalue()
            state = lambda: json.loads((home/'progress.json').read_text())
            run(['/practice', '2', 'ft_split', '/quit'])
            self.assertEqual(state()['session']['question'], 'ft_split')
            run(['/end', '/practice ft_itoa,1', '/quit'])
            for q in ('ft_itoa', first):
                s = state()['session']
                self.assertEqual(s['question'], q)
                shutil.copyfile(app.solution(q), home/'work'/s['id']/str(s['passed']+1)/q/app.filename(q))
                out = run(['/grade', '/quit'])
            self.assertIn('Seçilen sorular tamamlandı.', out)
            self.assertIsNone(state()['session'])
            self.assertIn('Geçersiz soru', run(['/practice bogus', '/quit']))

    def test_check_tests_without_advancing(self):
        q = 'ft_atoi'
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp)
            (home/'config.json').write_text('{"language":"tr","onboarded":true}')
            state = lambda: json.loads((home/'progress.json').read_text())
            def run(commands):
                out = io.StringIO()
                with redirect_stdout(out), patch('builtins.input', side_effect=commands):
                    app.shell(home)
                return out.getvalue()
            run([f'/practice {q}', '/quit'])
            s = state()['session']
            p = home/'work'/s['id']/'1'/q/app.filename(q)
            p.write_text('int ft_atoi(const char *str) { (void)str; return 0; }\n')
            out = run(['check', '/quit'])
            self.assertIn('Beklenen:', out)
            self.assertEqual(state()['session']['question'], q)
            self.assertEqual(state()['solved'], [])
            self.assertIn('Beklenen:', state()['session']['last'])
            shutil.copyfile(app.solution(q), p)
            out = run(['/check', '/quit'])
            self.assertIn('test geçti.', out)
            self.assertIn('teslim etmek için /grade', out)
            self.assertEqual(state()['session']['question'], q)
            self.assertEqual(state()['session']['passed'], 0)
            self.assertEqual(state()['solved'], [])
            self.assertIn('test geçti.', state()['session']['last'])

    def test_ai(self):
        from m2.ai import MODELS, ask
        for model in MODELS:
            with patch('urllib.request.urlopen',return_value=io.BytesIO(b'{"candidates":[{"content":{"parts":[{"text":"ok"}]}}]}')) as send:
                self.assertEqual(ask('example',model,'hello'),'ok')
                req=send.call_args.args[0]
                self.assertIn(model+':generateContent',req.full_url)
                self.assertEqual(req.get_header('X-goog-api-key'),'example')
