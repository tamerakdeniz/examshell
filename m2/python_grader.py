"""Run Python function submissions in isolated, time-limited subprocesses.

Like the C grader, this executes local user code, not a security sandbox.
"""
import ast
import json
from pathlib import Path
import subprocess
import sys
import tempfile

from .grader import run_limits
from .i18n import t

RUNNER = '''import ast, importlib.util, sys
spec = importlib.util.spec_from_file_location('submission', sys.argv[1])
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
call = ast.parse(sys.argv[2], mode='eval').body
actual = getattr(module, call.func.id)(*[ast.literal_eval(a) for a in call.args])
expected = ast.literal_eval(sys.argv[3])
assert type(actual) is type(expected) and actual == expected, f'Expected: {expected!r}; actual: {actual!r}'
'''


def grade_python(name, directory, question):
    source = directory / (name + '.py')
    if not source.is_file():
        return False, t('Teslim dosyası eksik: ') + source.name
    try:
        tree = ast.parse(source.read_text())
    except (SyntaxError, UnicodeError) as error:
        return False, str(error)
    if name == 'py_cryptic_sorter' and any(
        isinstance(n, ast.Call) and (
            isinstance(n.func, ast.Name) and n.func.id == 'sorted' or
            isinstance(n.func, ast.Attribute) and n.func.attr == 'sort')
        for n in ast.walk(tree)
    ):
        return False, 'Forbidden: sorted(), list.sort()'
    cases = json.loads((question / 'cases.json').read_text())
    with tempfile.TemporaryDirectory() as tmp:
        for i, case in enumerate(cases, 1):
            with tempfile.TemporaryFile() as out, tempfile.TemporaryFile() as err:
                try:
                    proc = subprocess.run(
                        [sys.executable, '-I', '-B', '-c', RUNNER, str(source.resolve()),
                         case['input'], case['output']], cwd=tmp, stdin=subprocess.DEVNULL,
                        stdout=out, stderr=err, timeout=2, preexec_fn=run_limits)
                except subprocess.TimeoutExpired:
                    return False, f"Test {i}/{len(cases)}: {case['input']} — timeout (2s)"
                if proc.returncode:
                    err.seek(0)
                    return False, f"Test {i}/{len(cases)}: {case['input']}\n" + err.read(4000).decode(errors='replace')
    return True, t('{0}/{1} test geçti.', len(cases), len(cases))
