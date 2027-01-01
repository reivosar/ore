// Shows the tests of ore beside their lines, runs them, and colours what they have reached. `ore test` does the work.
const fs = require("fs");
const os = require("os");
const path = require("path");
const { spawn } = require("child_process");
const vscode = require("vscode");

// Lines written together are one test, and an empty line begins the next one: [{ first, last, name }], counted from 0
function testsIn(text) {
  const found = [];
  let open;
  text.split(/\r?\n/).forEach((line, i) => {
    if (!line.trim()) open = undefined;
    else if (open) open.last = i;
    else if (!line.trim().startsWith("#")) found.push((open = { first: i, last: i, name: line.trim() }));
  });
  return found;
}

// What ore test says about a test that failed: where, and the lines with more space in front that follow
function failuresIn(said) {
  const found = [];
  for (const line of said.split(/\r?\n/)) {
    const at = /^(\S.*\.test\.ore) line (\d+)$/.exec(line);
    if (at) found.push({ file: at[1], line: Number(at[2]) - 1, text: [] });
    else if (/^ {2}/.test(line) && found.length) found[found.length - 1].text.push(line.slice(2));
  }
  return found;
}

// From the lcov file: a colour for every line, and the branches that belong to it
function coverageIn(text, app) {
  return text.split("end_of_record").filter((part) => part.includes("SF:")).map((part) => {
    const lines = [...part.matchAll(/^DA:(\d+),(\d+)$/gm)].map((m) => new vscode.StatementCoverage(m[2] !== "0", new vscode.Position(m[1] - 1, 0), []));
    for (const m of part.matchAll(/^BRDA:(\d+),0,(\w+) \d+,(\d+)$/gm)) {
      const at = new vscode.Position(m[1] - 1, 0);
      const owner = lines.filter((l) => l.location.line <= at.line).pop() || lines[0];
      if (owner) owner.branches.push(new vscode.BranchCoverage(m[3] !== "0", at, m[2]));
    }
    return { file: vscode.FileCoverage.fromDetails(vscode.Uri.file(path.join(app, /^SF:(.*)$/m.exec(part)[1])), lines), lines };
  });
}

exports.activate = (context, { appOf, oreFile }) => {
  const all = vscode.tests.createTestController("ore", "ore");
  const known = new WeakMap();
  const topOf = (uri) => (vscode.workspace.getWorkspaceFolder(uri) || { uri: { fsPath: "" } }).uri.fsPath;

  const read = (uri, text) => {
    const file = all.createTestItem(uri.toString(), vscode.workspace.asRelativePath(uri), uri);
    file.children.replace(testsIn(text).map((t) => {
      const one = all.createTestItem(uri + "#" + t.first, t.name, uri);
      one.range = new vscode.Range(t.first, 0, t.last, 1000);
      return one;
    }));
    all.items.add(file);
  };
  const readFile = async (uri) => read(uri, Buffer.from(await vscode.workspace.fs.readFile(uri)).toString());
  const find = async () => Promise.all((await vscode.workspace.findFiles("**/*.test.ore", "**/node_modules/**")).map(readFile));

  const run = (covers) => async (request, stop) => {
    const r = all.createTestRun(request);
    const wanted = [];
    const add = (t) => {
      if ((request.exclude || []).includes(t)) return;
      if (t.children.size) t.children.forEach(add);
      else if (t.range) wanted.push(t);
    };
    request.include ? request.include.forEach(add) : all.items.forEach(add);
    const apps = new Map();
    for (const t of wanted) {
      const app = appOf(t.uri.fsPath, topOf(t.uri));
      apps.set(app, [...(apps.get(app) || []), t]);
      r.started(t);
    }
    for (const [app, tests] of apps) await one(r, app, tests, covers, stop);
    r.end();
  };

  // ore runs all tests of an app. What was not asked for is left out of the answer
  const one = async (r, app, tests, covers, stop) => {
    const place = fs.mkdtempSync(path.join(os.tmpdir(), "ore-"));
    const lcov = path.join(place, "lcov.info");
    const { code, said, wrong } = await new Promise((end) => {
      const p = spawn(oreFile(topOf(tests[0].uri)), ["test", ".", ...(covers ? ["--lcov=" + lcov] : [])], { cwd: app });
      let said = "", wrong = "";
      p.stdout.on("data", (d) => (said += d));
      p.stderr.on("data", (d) => (wrong += d));
      p.on("error", (e) => end({ code: -1, said, wrong: e.message }));
      p.on("close", (code) => end({ code, said, wrong }));
      stop.onCancellationRequested(() => p.kill());
    });
    r.appendOutput((wrong + said).replace(/\r?\n/g, "\r\n"));
    const failed = failuresIn(said);
    for (const t of tests) {
      const mine = failed.filter((f) => path.join(app, f.file) === t.uri.fsPath && f.line >= t.range.start.line && f.line <= t.range.end.line);
      if (stop.isCancellationRequested) r.skipped(t);
      else if (code !== 0 && code !== 1) r.errored(t, new vscode.TestMessage(wrong || "ore stopped"));
      else if (!mine.length) r.passed(t);
      else {
        r.failed(t, mine.map((f) => {
          const m = new vscode.TestMessage(f.text.join("\n"));
          const part = (word) => (f.text.find((l) => l.startsWith(word)) || "").slice(word.length).trim();
          if (part("wanted")) [m.expectedOutput, m.actualOutput] = [part("wanted"), part("got")];
          m.location = new vscode.Location(t.uri, new vscode.Position(f.line, 0));
          return m;
        }));
      }
    }
    if (covers && fs.existsSync(lcov)) {
      for (const c of coverageIn(fs.readFileSync(lcov, "utf8"), app)) {
        known.set(c.file, c.lines);
        r.addCoverage(c.file);
      }
    }
    fs.rmSync(place, { recursive: true });
  };

  const debug = async (request) => {
    const first = (request.include && request.include[0]) || [...all.items].map(([, t]) => t)[0];
    if (!first) return;
    const program = appOf(first.uri.fsPath, topOf(first.uri));
    await vscode.debug.startDebugging(vscode.workspace.getWorkspaceFolder(first.uri), { type: "ore", request: "launch", name: "ore: tests", program, test: true });
  };

  all.resolveHandler = (item) => (item ? undefined : find());
  all.refreshHandler = find;
  all.createRunProfile("Run", vscode.TestRunProfileKind.Run, run(false), true);
  all.createRunProfile("Debug", vscode.TestRunProfileKind.Debug, debug, true);
  const covering = all.createRunProfile("Coverage", vscode.TestRunProfileKind.Coverage, run(true), true);
  covering.loadDetailedCoverage = async (_, file) => known.get(file) || [];

  const watcher = vscode.workspace.createFileSystemWatcher("**/*.test.ore");
  context.subscriptions.push(
    all,
    watcher,
    watcher.onDidCreate(readFile),
    watcher.onDidChange(readFile),
    watcher.onDidDelete((uri) => all.items.delete(uri.toString())),
    vscode.workspace.onDidChangeTextDocument((e) => e.document.fileName.endsWith(".test.ore") && read(e.document.uri, e.document.getText()))
  );
  find();
};
exports.parts = { testsIn, failuresIn };
