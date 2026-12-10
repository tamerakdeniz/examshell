const vscode = require('vscode');
const fs = require('node:fs/promises');
const path = require('node:path');

exports.activate = async function (context) {
    const root = vscode.workspace.workspaceFolders?.[0]?.uri.fsPath;
    if (!root) return;
    const output = vscode.window.createOutputChannel('42-Examshell · Grade');
    const items = [];
    const documents = new Map();
    let current, revision, resultRevision, pending = false;
    const tr = (english, turkish) => current?.language === 'tr' ? turkish : english;
    const shortLabel = () => tr('Short solution', 'Kısa çözüm');
    const longLabel = () => tr('Long solution', 'Uzun çözüm');
    const newLabel = () => tr('New solution', 'Yeni çözüm');
    // alternative: 'short' | 'long' | 'new' (older views used a boolean for long).
    const variantOf = alternative => alternative === true ? 'long' : (alternative || 'short');
    const labelOf = variant => ({long: longLabel, new: newLabel}[variant] || shortLabel)();
    const file = name => path.join(root, name);
    const read = async name => JSON.parse(await fs.readFile(file(name), 'utf8'));
    const show = (uri, column) => vscode.window.showTextDocument(uri, {viewColumn: column, preview: false});
    context.subscriptions.push(output, vscode.workspace.registerTextDocumentContentProvider('m2-exam', {
        provideTextDocumentContent: uri => documents.get(uri.toString()) || ''
    }));

    function reference(label, content) {
        const uri = vscode.Uri.from({scheme: 'm2-exam', path: '/' + current.ticket + '/' + (current.language || 'en') + '/' + label});
        documents.set(uri.toString(), content);
        return uri;
    }
    async function display(action, alternative) {
        if (!current || current.action === 'closed') return;
        const submission = vscode.Uri.file(file(current.ticket));
        const variant = variantOf(alternative);
        const answer = () => reference(labelOf(variant) + path.extname(current.ticket), current[variant] || '');
        if (action === 'diff') {
            await vscode.commands.executeCommand('vscode.diff', submission, answer(),
                tr('Submission ↔ ', 'Teslim ↔ ') + labelOf(variant), {viewColumn: vscode.ViewColumn.One});
        } else if (action === 'answer') {
            await show(answer(), vscode.ViewColumn.One);
        } else {
            await vscode.commands.executeCommand('vscode.setEditorLayout', {
                orientation: 0, groups: [{size: 0.55}, {size: 0.45}]
            });
            const subject = current.subject.replace(/^## (?:Subject|Konu)\s*\n```[^\n]*\n/, '').replace(/\s*```\s*$/, '');
            await show(reference(tr('Subject.txt', 'Konu.txt'), subject), vscode.ViewColumn.Two);
            await show(submission, vscode.ViewColumn.One);
        }
    }

    for (const [action, label] of [['grade','$(play) Grade'], ['check','$(beaker) Check'], ['answer','View solution'], ['diff','Compare'], ['subject','Subject']]) {
        const command = 'm2.' + action;
        const item = vscode.window.createStatusBarItem(vscode.StatusBarAlignment.Left, 110 - items.length);
        item.text = label;
        item.command = command;
        items.push(item);
        context.subscriptions.push(item, vscode.commands.registerCommand(command, async () => {
            try {
                if (!current || current.action === 'closed') return;
                if (action === 'grade' || action === 'check') {
                    if (pending) return;
                    const {ticket, attempt} = current;
                    const shown = vscode.window.activeTextEditor?.document.uri;
                    if (shown?.scheme === 'file' && path.dirname(shown.fsPath) !== path.dirname(file(ticket))) {
                        await display('subject');
                        const button = action === 'check' ? 'Check' : 'Grade';
                        vscode.window.showInformationMessage(tr(`Current submission opened. Review it, then click ${button}.`, `Güncel teslim açıldı. Kontrol ettikten sonra ${button} düğmesine bas.`));
                        return;
                    }
                    pending = true;
                    try {
                        const folder = path.dirname(file(ticket));
                        for (const doc of vscode.workspace.textDocuments) {
                            if (doc.isDirty && doc.uri.scheme === 'file' && path.dirname(doc.uri.fsPath) === folder) {
                                if (!await doc.save()) throw Error(tr('Could not save the submission.', 'Teslim dosyası kaydedilemedi.'));
                            }
                        }
                        const tmp = file('.m2-grade.tmp');
                        await fs.writeFile(tmp, JSON.stringify({ticket, attempt, action}));
                        await fs.rename(tmp, file('.m2-grade.json'));
                        item.text = action === 'check' ? '$(sync~spin) Check' : '$(sync~spin) Grade';
                    } catch (e) { pending = false; throw e; }
                } else if (action === 'subject') {
                    await display(action);
                } else {
                    const variants = ['short', 'long', ...(current.new ? ['new'] : [])];
                    const choice = await vscode.window.showQuickPick(variants.map(labelOf));
                    if (choice) await display(action, variants.find(v => labelOf(v) === choice));
                }
            } catch (e) { vscode.window.showErrorMessage(String(e.message)); }
        }));
    }

    async function refresh() {
        try {
            const result = await read('.m2-result.json');
            if (result.revision !== resultRevision) {
                resultRevision = result.revision;
                pending = false;
                items[0].text = '$(play) Grade';
                items[1].text = '$(beaker) Check';
                output.appendLine(result.ticket + '\n' + result.message);
                if (result.ok) vscode.window.showInformationMessage(result.message);
                else output.show(true);
            }
        } catch (e) { if (e.code !== 'ENOENT') throw e; }
        const next = await read('.m2-view.json');
        if (next.revision === revision) return;
        if (next.attempt !== current?.attempt || next.action === 'closed') {
            pending = false;
            items[0].text = '$(play) Grade';
            items[1].text = '$(beaker) Check';
            const stale = vscode.window.tabGroups.all.flatMap(group => group.tabs).filter(tab => {
                if (tab.isDirty) return false;
                const uri = tab.input?.uri || tab.input?.original;
                if (!uri) return false;
                if (uri.scheme === 'm2-exam') return true;
                const rel = path.relative(root, uri.fsPath);
                return uri.scheme === 'file' && /^[a-f0-9]{32}\/\d+\//.test(rel)
                    && (next.action === 'closed' || path.dirname(rel) !== path.dirname(next.ticket));
            });
            if (stale.length) await vscode.window.tabGroups.close(stale, true);
        }
        current = next;
        items[2].text = tr('View solution', 'Cevabı gör');
        items[3].text = tr('Compare', 'Karşılaştır');
        items[4].text = tr('Subject', 'Konu');
        if (current.action === 'closed') {
            items.forEach(item => item.hide());
        } else {
            items.forEach(item => item.show());
            await display(current.action, current.alternative);
            await fs.writeFile(file('.m2-ready'), current.revision);
        }
        revision = current.revision;
    }
    let queue = Promise.resolve();
    const update = () => {
        queue = queue.then(refresh).catch(e => vscode.window.showErrorMessage('42-Examshell: ' + e.message));
    };
    const watcher = vscode.workspace.createFileSystemWatcher(new vscode.RelativePattern(root, '.m2-{view,result}.json'));
    context.subscriptions.push(watcher, watcher.onDidChange(update), watcher.onDidCreate(update));
    const timer = setInterval(update, 800);
    context.subscriptions.push({dispose: () => clearInterval(timer)});
    update();
};
