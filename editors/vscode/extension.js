// The Lazuli extension: starts `lazuli lsp` for editor features and adds Run / Build.
const vscode = require('vscode');
const { LanguageClient, TransportKind } = require('vscode-languageclient/node');

let client = null;

function lazuliPath() {
    return vscode.workspace.getConfiguration('lazuli').get('path') || 'lazuli';
}

async function startServer(context) {
    if (!vscode.workspace.getConfiguration('lazuli').get('languageServer')) return;
    const command = lazuliPath();
    client = new LanguageClient(
        'lazuli',
        'Lazuli',
        { command, args: ['lsp'], transport: TransportKind.stdio },
        { documentSelector: [{ scheme: 'file', language: 'lazuli' }] }
    );
    try {
        await client.start();
    } catch (err) {
        client = null;
        const pick = await vscode.window.showErrorMessage(
            `Lazuli: couldn't start "${command} lsp". Is Lazuli installed? You can set its path in the settings.`,
            'Open Settings'
        );
        if (pick) vscode.commands.executeCommand('workbench.action.openSettings', 'lazuli.path');
    }
}

// Run or build the current file as a task: no shell quoting, and the problem matcher
// turns compile errors into entries in the Problems panel.
async function lazuliTask(verb) {
    const editor = vscode.window.activeTextEditor;
    if (!editor || editor.document.languageId !== 'lazuli') {
        vscode.window.showWarningMessage('Lazuli: open a .lzu file first.');
        return;
    }
    if (editor.document.isDirty) await editor.document.save();
    const file = editor.document.uri.fsPath;
    const folder = vscode.workspace.getWorkspaceFolder(editor.document.uri);
    const task = new vscode.Task(
        { type: 'lazuli', verb, file },
        folder || vscode.TaskScope.Workspace,
        `${verb} ${require('path').basename(file)}`,
        'lazuli',
        new vscode.ProcessExecution(lazuliPath(), [verb, file], { cwd: require('path').dirname(file) }),
        '$lazuli'
    );
    task.presentationOptions = { reveal: vscode.TaskRevealKind.Always, focus: verb === 'run', clear: true };
    vscode.tasks.executeTask(task);
}

async function activate(context) {
    context.subscriptions.push(
        vscode.commands.registerCommand('lazuli.run', () => lazuliTask('run')),
        vscode.commands.registerCommand('lazuli.build', () => lazuliTask('build')),
        vscode.commands.registerCommand('lazuli.restartServer', async () => {
            if (client) await client.stop();
            await startServer(context);
        }),
        vscode.workspace.onDidChangeConfiguration(async (e) => {
            if (e.affectsConfiguration('lazuli')) {
                if (client) await client.stop();
                await startServer(context);
            }
        })
    );
    await startServer(context);
}

async function deactivate() {
    if (client) await client.stop();
}

module.exports = { activate, deactivate };
