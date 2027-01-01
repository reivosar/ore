// Lets VS Code debug ore. ore itself does the work: it is started as `ore debug --dap`, and the two talk with each other.
const fs = require("fs");
const path = require("path");
const vscode = require("vscode");
const tests = require("./tests");

const isApp = (folder) => fs.existsSync(path.join(folder, "index.ore"));

// The app that a file belongs to: the outermost folder with an index.ore, or the file alone.
function appOf(file, top) {
  let found = "";
  for (let f = path.dirname(file); ; f = path.dirname(f)) {
    if (isApp(f)) found = f;
    if (f === top || f === path.dirname(f)) break;
    if (!top && !isApp(f)) break;
  }
  return found || file;
}

function oreFile(folder) {
  const set = vscode.workspace.getConfiguration("ore").get("path");
  if (set) return set;
  const own = folder ? path.join(folder, "bin", "ore") : "";
  return own && fs.existsSync(own) ? own : "ore";
}

const configurations = {
  // F5 works without a launch.json
  resolveDebugConfiguration(folder, c) {
    return c.type ? c : { type: "ore", request: "launch", name: "ore" };
  },
  resolveDebugConfigurationWithSubstitutedVariables(folder, c) {
    const open = vscode.window.activeTextEditor && vscode.window.activeTextEditor.document;
    const file = open && open.languageId === "ore" ? open.fileName : "";
    const top = folder ? folder.uri.fsPath : "";
    if (!c.program) {
      if (!file && !(top && isApp(top))) {
        vscode.window.showErrorMessage("Open a file of the app first.");
        return undefined;
      }
      c.program = file ? appOf(file, top) : top;
      if (c.test === undefined) c.test = file.endsWith(".test.ore");
    }
    if (!c.cwd) c.cwd = top || (isApp(c.program) ? c.program : path.dirname(c.program));
    // what is shown is easier to read with short names
    const full = path.resolve(c.cwd, c.program);
    const short = path.relative(c.cwd, full) || ".";
    c.program = short.startsWith("..") ? full : short;
    return c;
  },
};

const adapters = {
  createDebugAdapterDescriptor(session) {
    const c = session.configuration;
    const folder = session.workspaceFolder ? session.workspaceFolder.uri.fsPath : "";
    return new vscode.DebugAdapterExecutable(oreFile(folder), ["debug", "--dap"], { cwd: c.cwd, env: c.env || {} });
  },
};

exports.activate = (context) => {
  tests.activate(context, { appOf, oreFile });
  context.subscriptions.push(
    vscode.debug.registerDebugConfigurationProvider("ore", configurations),
    vscode.debug.registerDebugAdapterDescriptorFactory("ore", adapters),
    vscode.commands.registerCommand("ore.debug", (uri) => {
      const at = uri || (vscode.window.activeTextEditor && vscode.window.activeTextEditor.document.uri);
      return vscode.debug.startDebugging(at && vscode.workspace.getWorkspaceFolder(at), { type: "ore", request: "launch", name: "ore" });
    })
  );
};
