#!/usr/bin/env python3
"""42-Examshell — Milestone 2 and 3: local exams and practice with VS Code."""
from m2.i18n import t, language, set_language, subject_path
import argparse
import difflib
import getpass
import json
import os
from pathlib import Path
import random
import tempfile
import uuid

from m2.editor import Editor
from m2.updater import announce, update, Updated
from m2.ai import MODELS, ask
from m2.grader import QUESTIONS, grade, initialize, filename
from m2 import answers

LEVELS = {i: [q for q,p in QUESTIONS.items() if p.parent.name == f'level{i}' and not q.startswith('py_')] for i in range(1,5)}
HELP = """
  /exam                         Sınav: her levelden bir rastgele soru
  /practice [soru...]           Level/soru seç; örn. /practice ft_itoa veya /practice 5,12
  /subject  /path               Soruyu veya teslim yolunu göster
  /check                        Kodu test et, sonraki soruya geçme (analiz için)
  /grade                        Kodu derle ve test et (grademe de geçerli)
  /answer [long|new]  /diff [long|new]  Kısa/uzun/yeni çözümü göster veya karşılaştır
  /addanswer                    Kodunu yeni çözüm olarak kaydet ve GitHub'a gönder
  /lang [en|tr]                 Arayüz ve subject dilini değiştir
  /help                         Komutları göster
  /update                       Yeni sürümü indir ve kur
  /progress                     Level bazında çözülen soru sayıları
  /api-key  /model              Gemini anahtarını veya modeli değiştir
  /ai <soru>                    Subject, teslim ve son test sonucuyla yardım al
  /end                          Oturumu bitir, dosyalarını sakla
  exit                          Oturumu bitir ve çık
  /quit                         Kaydet ve çık; sonraki açılışta devam et
"""


def save(path, data):
    path.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.NamedTemporaryFile(mode='w',dir=path.parent,delete=False) as f:
        json.dump(data,f,indent=2,ensure_ascii=False)
    os.replace(f.name,path)


def read(path, default):
    return json.loads(path.read_text()) if path.exists() else default


def choose(session, solved, previous=None):
    def pick(level, candidates):
        last = (previous or {}).get(str(level))
        return random.choice([q for q in candidates if q != last] or candidates)

    levels = session['levels']
    idx = session['index']
    if session['mode']=='select':
        questions = session['questions']
        return questions[idx] if idx<len(questions) else None
    if session['mode']=='exam':
        return pick(levels[idx], LEVELS[levels[idx]]) if idx<len(levels) else None
    pools = {l:[q for q in LEVELS[l] if session['repeat'] or q not in solved] for l in levels}
    available = [l for l in levels if pools[l]]
    if not available:
        return None
    if session['mode']=='random':
        level = random.choice(available)
    else:
        level = next(levels[(idx+k)%len(levels)] for k in range(len(levels)) if pools[levels[(idx+k)%len(levels)]])
        session['index'] = levels.index(level)
    return pick(level, pools[level])


def solution(name, long=False):
    directory = QUESTIONS[name]
    if long:
        long_solution = directory / filename(name)
        if long_solution.is_file():
            return long_solution
    for candidate in (directory / 'main.py', directory / 'main.c'):
        if candidate.is_file():
            return candidate
    raise FileNotFoundError(f'No reference solution for {name}')


def configure_language(config, path, value=None):
    if value is None:
        value = input("Language / Dil — 1: English [default], 2: Türkçe: ").strip()
    choices = {"": "en", "1": "en", "en": "en", "english": "en",
               "2": "tr", "tr": "tr", "türkçe": "tr"}
    selected = choices.get(value.lower())
    if selected is None:
        print("Choose en or tr / en veya tr seç.")
        return False
    config['language'] = selected
    set_language(selected)
    save(path, config)
    print("Language saved: English." if selected == "en" else "Dil kaydedildi: Türkçe.")
    return True


def load_language(home):
    path = home / 'config.json'
    config = read(path, {})
    if config.get('language') not in ('en', 'tr'):
        while not configure_language(config, path):
            pass
    else:
        set_language(config['language'])
    return config


def parse_questions(raw):
    """Map numbers (as listed by list_questions) or names to question names."""
    names = [q for l in LEVELS for q in LEVELS[l]]
    picked = []
    for x in raw.replace(',',' ').split():
        if x.isdigit() and 1 <= int(x) <= len(names):
            picked.append(names[int(x)-1])
        elif x.lower() in names:
            picked.append(x.lower())
        else:
            return None
    return list(dict.fromkeys(picked)) or None


def list_questions(solved=()):
    n = 0
    for l, qs in LEVELS.items():
        print(f'Level {l}:')
        cells = []
        for q in qs:
            n += 1
            cells.append(f"{n:>2}. {q}{' ✓' if q in solved else ''}".ljust(26))
        for i in range(0, len(cells), 3):
            print('  ' + ''.join(cells[i:i+3]).rstrip())


def select_questions(solved=(), raw=None):
    if raw is None:
        list_questions(solved)
        raw = input(t('Soru numaraları veya adları (örn. 5 veya ft_itoa,12): ')).strip()
    questions = parse_questions(raw)
    if not questions:
        print(t('Geçersiz soru. Listedeki numaraları veya soru adlarını gir.'))
        return None
    return dict(mode='select',levels=[],questions=questions,repeat=True)


def practice(solved=(), arg=''):
    if arg.strip():
        return select_questions(solved, arg.strip())
    choice = input(t('1: level seç · 2: soru seç [1]: ')).strip()
    if choice not in ('','1','2'):
        print(t('Geçersiz seçim.')); return None
    if choice == '2':
        return select_questions(solved)
    raw = input(t('Leveller (örn. 2 veya 1,3,4): ')).strip()
    try:
        levels = list(dict.fromkeys(int(x) for x in raw.replace(',',' ').split()))
        if not levels or any(l not in LEVELS for l in levels):
            raise ValueError
    except ValueError:
        print(t('1 ile {0} arasında level gir.', max(LEVELS)))
        return None
    mode = 'ordered'
    if len(levels)>1:
        choice = input(t('1: girilen sırayla · 2: rastgele [1]: ')).strip()
        if choice not in ('','1','2'):
            print(t('Geçersiz seçim.')); return None
        mode = 'random' if choice=='2' else 'ordered'
    repeat=input(t('Çözülmüş sorular tekrar gelebilsin mi? [e/H]: ')).strip().lower()
    if repeat not in ('','h','hayır','e','evet','y','yes','n','no'):
        print(t('e veya h gir.')); return None
    return dict(mode=mode,levels=levels,repeat=repeat in ('e','evet','y','yes'))


def configure_key(config, path):
    key = getpass.getpass(t('Gemini API anahtarı (gizli; Enter: atla): ')).strip()
    if key:
        config['key']=key
        print(t('Anahtar kaydedildi.'))
    config['onboarded']=True
    save(path, config)


def shell(home, editor=None, milestone=2):
    global LEVELS
    LEVELS = {i: [q for q, p in QUESTIONS.items()
                  if p.parent.name == f'level{i}' and q.startswith('py_') == (milestone == 3)]
              for i in range(1, 7 if milestone == 3 else 5)}
    cfgpath, statepath = home/'config.json',home/'progress.json'
    cfg=load_language(home)
    if milestone == 3:
        home = home / 'm3'
        statepath = home / 'progress.json'
    state=read(statepath,{'solved':[], 'session':None})
    previous = state.setdefault('previous', {})
    def remember(q):
        previous[QUESTIONS[q].parent.name.removeprefix('level')] = q
    if state['session']:
        remember(state['session']['question'])
    print(t('42-Examshell / M{0} · {1} level · {2} soru\n/exam: sınav   /practice: pratik   /help: komutlar', milestone, len(LEVELS), sum(map(len, LEVELS.values()))))
    if not cfg.get('onboarded'):
        configure_key(cfg,cfgpath)

    def directory(s):
        return home/'work'/s['id']/str(s['passed']+1)/s['question']

    def show(s):
        q=s['question']
        path=initialize(q,directory(s))
        new=answers.new_solution(home,q)
        if editor and editor.open(home/'work', path, subject_path(QUESTIONS[q]),
                                  solution(q), solution(q, True), new):
            print(t("[{0} · {1}] VS Code'a gönderildi. Teslim: {2}" ,QUESTIONS[q].parent.name, q, path))
            return
        print(t('\n[{0} · {1}]\n{2}\nTeslim: {3}\nKaydettikten sonra /grade yaz.' ,QUESTIONS[q].parent.name, q, (subject_path(QUESTIONS[q])).read_text(), path))

    def advance(s):
        s['last']=''
        s['question']=choose(s,state['solved'],previous)
        if s['question']:
            remember(s['question'])
        if s['question'] is None:
            print(t('Sınav tamamlandı!') if s['mode']=='exam' else
                  t('Seçilen sorular tamamlandı.') if s['mode']=='select' else
                  t('Seçili levellerde çözülmemiş soru kalmadı.'))
            state['session']=None
            if editor: editor.close()
        save(statepath,state)
        if s['question']:
            show(s)

    if state['session']:
        print(t('Kayıtlı oturuma devam ediliyor.'))
        show(state['session'])
    while True:
        s=state['session']
        raw=(editor.command if editor else input)(f"{s['question'] if s else '42-examshell'} > ").strip()
        if not raw: continue
        cmd, _, arg=raw.partition(' ')
        cmd=cmd.lstrip('/').lower()
        if cmd=='exit':
            state['session']=None
            save(statepath,state)
            print(t('Oturum kapandı. Sonraki açılışta yeni mod seçebilirsin.'))
            break
        if cmd=='quit':
            save(statepath,state)
            break
        if cmd in ('help','?'): print(t(HELP))
        elif cmd=='lang':
            if configure_language(cfg, cfgpath, arg.strip() or None) and s:
                show(s)
        elif cmd=='update':
            update()
        elif cmd=='progress':
            for l,qs in LEVELS.items():
                print(f'Level {l}: {len(set(qs).intersection(state["solved"]))}/{len(qs)}')
        elif cmd=='api-key': configure_key(cfg,cfgpath)
        elif cmd=='model':
            for i,m in enumerate(MODELS,1): print(f'{i}. {m}'+(' *' if m==cfg.get('model',MODELS[0]) else ''))
            value=arg.strip() or input(t('Model numarası: ')).strip()
            if value in ('1','2','3','4'):
                cfg['model']=MODELS[int(value)-1];save(cfgpath,cfg);print(t('Seçildi:'),cfg['model'])
            else: print(t('Geçersiz seçim.'))
        elif cmd in ('exam','practice'):
            if s: print(t('Açık oturum var. Yeni oturum için önce /end yaz.'));continue
            setup=dict(mode='exam',levels=list(LEVELS),repeat=True) if cmd=='exam' else practice(state['solved'],arg)
            if setup:
                s=dict(setup,id=uuid.uuid4().hex,index=0,passed=0)
                state['session']=s;advance(s)
        elif cmd=='end':
            if editor: editor.close()
            state['session']=None;save(statepath,state);print(t('Oturum kapalı. Çözümler ve dosyalar saklanıyor.'))
        elif not s: print(t('Önce /exam veya /practice ile başla. Komutlar: /help'))
        else:
            q=s['question'];d=directory(s);p=d/filename(q)
            if cmd=='subject': show(s)
            elif cmd=='path': print(p)
            elif cmd=='check':
                ok, message=grade(q,d);print(message)
                s['last']=message;save(statepath,state)
                if editor and editor.root:
                    editor.report(ok, message)
                if ok:
                    print(t('Testler geçti. Aynı sorudasın; teslim etmek için /grade yaz.'))
                else:
                    print(t('Aynı sorudasın. Düzenleyip yeniden /check veya /grade yaz.'))
            elif cmd in ('grade','grademe'):
                ok, message=grade(q,d);print(message)
                if editor and editor.root:
                    done = ok and s['mode']=='exam' and s['index']==len(s['levels'])-1
                    editor.report(ok, message + (t(' Sınav tamamlandı!') if done else ''))
                if ok:
                    if q not in state['solved']: state['solved'].append(q)
                    s['index']+=1;s['passed']+=1;advance(s)
                else:
                    s['last']=message;save(statepath,state);print(t('Aynı sorudasın. Düzenleyip yeniden /grade yaz.'))
            elif cmd in ('answer','diff'):
                variant=arg.strip().lower()
                if variant not in ('','long','new'):
                    print(t('Kullanım: /{0} [long|new]',cmd));continue
                ref=answers.new_solution(home,q) if variant=='new' else solution(q,variant=='long')
                if ref is None:
                    print(t('Bu soru için yeni çözüm yok. Eklemek için /addanswer yaz.'));continue
                if editor and editor.root:
                    editor.display(cmd, variant or 'short')
                    continue
                if cmd=='answer': print(ref.read_text())
                else:
                    own=p.read_text(errors='replace') if p.exists() else ''
                    print('\n'.join(difflib.unified_diff(own.splitlines(),ref.read_text().splitlines(),
                              fromfile=t('teslim/')+p.name,tofile=t('çözüm/')+ref.name,lineterm='')) or t('Kodlar aynı.'))
            elif cmd=='addanswer':
                source=p.read_text(errors='replace') if p.exists() else ''
                if not source.strip():
                    print(t('Teslim dosyası boş: {0}',p));continue
                ok,message=answers.validate(q,source)
                if not ok:
                    print(message);print(t('Çözüm testleri geçmedi, kaydedilmedi.'));continue
                answers.save(home,q,source)
                if editor and editor.root: editor.view['new']=source
                print(t('Kaydedildi. Bu soru tekrar geldiğinde /answer new ile görebilirsin.'))
                print(t("GitHub'a gönderiliyor..."))
                try: print(answers.contribute(q,source))
                except answers.ContributionError as error:
                    print(t('GitHub gönderimi başarısız: {0}',error))
            elif cmd=='ai':
                key=cfg.get('key') or os.environ.get('GEMINI_API_KEY')
                if not key: print(t('Önce /api-key ile anahtar ekle.'));continue
                if not arg.strip(): print(t('Örnek: /ai Bu girdi için neden hata alıyorum?'));continue
                code='\n'.join(f'{f.name}:\n{f.read_text(errors="replace")}' for f in sorted(d.glob('*')) if f.suffix in ('.h','.c','.py'))
                prompt=f"Act as a {'Python' if milestone == 3 else 'C'} tutor. Respond in {'Turkish' if language()=='tr' else 'English'}.\nSubject:\n{(subject_path(QUESTIONS[q])).read_text()}\nKod:\n{code}\nSon test:\n{s['last']}\nSoru: {arg}"
                print(ask(key,cfg.get('model',MODELS[0]),prompt))
            else: print(t('Bilinmeyen komut. /help'))


def select_milestone(home):
    print(t('42-Examshell · Milestone seçimi\n1) M2 — Milestone 2\n2) M3 — Milestone 3'))
    while True:
        choice = input(t('Seçim [1] (çıkmak için exit): ')).strip().lower()
        if choice.lstrip('/').split(' ')[0] == 'lang':
            config = read(home / 'config.json', {})
            configure_language(config, home / 'config.json', choice.partition(' ')[2].strip() or None)
            print(t("42-Examshell · Milestone seçimi\n1) M2 — Milestone 2\n2) M3 — Milestone 3"))
            continue
        if choice in ("help", "/help"):
            print(t(HELP))
            continue
        if choice in ("update", "/update"):
            update()
            continue
        if choice in ("", "1", "m2"):
            return shell
        if choice in ("2", "3", "m3"):
            return lambda home, editor=None: shell(home, editor, milestone=3)
        if choice in ("exit", "/exit", "quit", "/quit"):
            return None
        print(t('M2 için 1, M3 için 2 yaz.'))


def default_home():
    # Keep existing profiles usable without moving user data.
    legacy = Path.home() / '.m2-examshell'
    current = Path.home() / '.42-examshell'
    return legacy if legacy.exists() and not current.exists() else current


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--home',type=Path,default=default_home(),help=t('ayar, ilerleme ve teslim dizini'))
    parser.add_argument('--terminal', action='store_true', help=t('VS Code açmadan çalış'))
    args=parser.parse_args()
    editor = None if args.terminal else Editor(save)
    try:
        load_language(args.home.expanduser().resolve())
        announce()
        selected = select_milestone(args.home.expanduser().resolve())
        if selected:
            selected(args.home.expanduser().resolve(), editor)
    except Updated:
        pass
    except (KeyboardInterrupt,EOFError):
        print(t('\nÇıkılıyor. Kaydedilen oturum sonraki açılışta devam eder.'))
    finally:
        if editor: editor.close()
