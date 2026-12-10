"""User-added ("new") solutions: local copy plus contribution to the GitHub repository."""
from .i18n import t
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import time

from .grader import QUESTIONS, grade, initialize, filename

ROOT = Path(__file__).resolve().parent.parent
NEW = 'new.c'


class ContributionError(Exception):
    pass


def local_path(home, name):
    return home / 'answers' / filename(name)


def new_solution(home, name):
    """The user's own saved answer first, otherwise one merged into the bank."""
    for path in (local_path(home, name), QUESTIONS[name] / ('new.py' if name.startswith('py_') else NEW)):
        if path.is_file():
            return path
    return None


def validate(name, source):
    """Grade the single submission file on its own, so the saved answer is self-contained."""
    with tempfile.TemporaryDirectory() as tmp:
        directory = Path(tmp)
        initialize(name, directory).write_text(source)
        return grade(name, directory)


def save(home, name, source):
    path = local_path(home, name)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(source)
    return path


def run(cmd, cwd=None, timeout=60):
    try:
        result = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=timeout,
                                env=dict(os.environ, GIT_TERMINAL_PROMPT='0'))
    except FileNotFoundError as error:
        raise ContributionError(t('{0} bulunamadı.', cmd[0])) from error
    except subprocess.TimeoutExpired as error:
        raise ContributionError(t('{0} zaman aşımına uğradı.', ' '.join(cmd[:2]))) from error
    if result.returncode:
        raise ContributionError((result.stderr or result.stdout).strip()[-800:])
    return result.stdout.strip()


def slug(url):
    match = re.search(r'github\.com[:/]([^/]+/[^/]+?)(?:\.git)?/?$', url)
    return match and match.group(1)


def can_push(gh, repo):
    if not gh or not repo:
        return None
    try:
        return run([gh, 'api', f'repos/{repo}', '--jq', '.permissions.push']) == 'true'
    except ContributionError:
        return None


def contribute(name, source, root=ROOT, gh=None):
    """Commit bank/<level>/<name>/new.c on top of origin/main in a temporary worktree.

    Pushes to main when allowed, otherwise opens a pull request from a fork.
    The installation's own working tree is never touched, so /update keeps working.
    Returns a message describing what happened.
    """
    if not (root / '.git').exists():
        raise ContributionError(t('Bu kurulum Git ile klonlanmamış.'))
    gh = gh if gh is not None else shutil.which('gh')
    git = ['git', '-C', str(root)]
    url = run([*git, 'remote', 'get-url', 'origin'])
    repo = slug(url)
    run([*git, 'fetch', '--quiet', 'origin', 'refs/heads/main'])
    relative = (QUESTIONS[name] / ('new.py' if name.startswith('py_') else NEW)).relative_to(ROOT)
    branch = f'answer/{name}-{time.strftime("%Y%m%d%H%M%S")}'
    message = f'feat(bank): add new solution for {name}'
    with tempfile.TemporaryDirectory() as tmp:
        tree = Path(tmp) / 'tree'
        run([*git, 'worktree', 'add', '--quiet', '--detach', str(tree), 'FETCH_HEAD'])
        try:
            wt = ['git', '-C', str(tree)]
            (tree / relative).parent.mkdir(parents=True, exist_ok=True)
            (tree / relative).write_text(source)
            run([*wt, 'add', str(relative)])
            if not run([*wt, 'status', '--porcelain']):
                return t('Bu çözüm repoda zaten var.')
            run([*wt, 'commit', '--quiet', '-m', message])
            allowed = can_push(gh, repo)
            if allowed is not False:
                try:
                    run([*wt, 'push', '--quiet', 'origin', 'HEAD:refs/heads/main'])
                    return t('Çözüm GitHub reposuna gönderildi (main).')
                except ContributionError:
                    if allowed or not gh or not repo:
                        raise
            if not gh or not repo:
                raise ContributionError(t('Push yetkisi yok ve PR açmak için GitHub CLI (gh) gerekli.'))
            run([gh, 'repo', 'fork', repo, '--clone=false'])
            login = run([gh, 'api', 'user', '--jq', '.login'])
            fork = f'https://github.com/{login}/{repo.split("/")[1]}.git'
            for attempt in range(5):  # a freshly created fork may take a few seconds to appear
                try:
                    run(['git', '-C', str(tree), '-c', 'credential.helper=',
                         '-c', f'credential.helper=!{gh} auth git-credential',
                         'push', '--quiet', fork, f'HEAD:refs/heads/{branch}'])
                    break
                except ContributionError:
                    if attempt == 4:
                        raise
                    time.sleep(3)
            pr = run([gh, 'pr', 'create', '--repo', repo, '--base', 'main', '--head', f'{login}:{branch}',
                      '--title', message, '--body', f'New solution for `{name}` added with `/addanswer`.'])
            return t('Push yetkin yok; pull request açıldı: {0}', pr.splitlines()[-1])
        finally:
            subprocess.run([*git, 'worktree', 'remove', '--force', str(tree)], capture_output=True)
            subprocess.run([*git, 'worktree', 'prune'], capture_output=True)
