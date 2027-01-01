# ore in VS Code

Click to the left of a line, press F5, and the app stops there. It also stops where something fails and nobody handles it. The tests can be run from beside their lines, and the lines they have reached are coloured. And the code has colours.

## Installing it

From the folder of this repository:

```
mkdir -p ~/.vscode/extensions/ore
cp -R editors/vscode/. ~/.vscode/extensions/ore/
```

Then start VS Code again. Do the same after ore has changed. VS Code has to be 1.88 or newer. Nothing else is needed: there are no packages to fetch, and nothing to build.

VS Code uses `bin/ore` of the folder that is open, or else the `ore` that a terminal would find. If yours is somewhere else, write where in the setting `ore.path`.

## Using it

| What | How |
|---|---|
| stop at a line | click to the left of it |
| stop only when something is true | right-click there, and choose Add Conditional Breakpoint: `count > 100` |
| stop where an `else` handles a failure | in the list Breakpoints, tick "Failures that an else handles" |
| start | F5. It runs the app that the open file belongs to. In a `.test.ore` file, it runs the tests |
| next line, into it, out of it, go on | F10, F11, Shift+F11, F5 |
| see a value | on the left, or by resting the mouse on a name |
| run a test | the sign beside it, or the panel Testing. ore runs all tests of the app, and the ones you chose are shown |
| stop in a test | set a breakpoint, right-click the sign beside the test, and choose Debug Test. It debugs all tests of the app |
| see what the tests reach | Run Tests with Coverage, in the panel Testing. A line is green when it has run, red when it has not, and striped when a `then`, an `else`, or a question in `when` on it has not. A test that fails does not keep the rest from being shown |
| work something out | type it in the Debug Console: `price * count` |

To send one message instead of running `index.ore`, or to give settings, write a `launch.json`:

```json
{
  "configurations": [
    { "type": "ore", "request": "launch", "name": "one message", "program": "${workspaceFolder}", "args": ["shop", "cost", "3", "500"] }
  ]
}
```

What happens when an app stops is in [Tests and the debugger](../../docs/testing.md#stopping-at-a-line).
