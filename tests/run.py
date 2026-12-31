#!/usr/bin/env python3
"""Runs the cases in *.case against an ore executable, whatever that ore is made of.

  python3 tests/run.py path/to/ore [name ...]

A case is a small app, what is done with it, and the answer that is right:

  === the name of the case
  --- file index.ore        a file of the app
  --- example todo          the app is examples/todo, or the one file examples/rank.ore
  --- type                  what is typed at the prompt
  --- ore .                 run ore with these arguments; the lines below are what it should say. One with a space in it goes in ' '
  --- serve .               start it, and leave it running
  --- ask GET /big          a request; below is the status and what comes back
  --- mirrors               start two servers that answer with the request they got; MIRROR and OTHER say where
  --- wait 300              milliseconds
  --- said                  what the running app has said so far
"""
import http.client, http.server, os, re, shlex, shutil, socket, subprocess, sys, tempfile, threading, time

HERE = os.path.dirname(os.path.abspath(__file__))


def cases(path):
    out, part = [], None
    for line in open(path, encoding="utf-8").read().split("\n"):
        if line.startswith("=== "):
            out.append((line[4:], []))
        elif line.startswith("--- "):
            part = [line[4:], []]
            out[-1][1].append(part)
        elif out and part:
            part[1].append(line)
    return out


def plain(t, port):
    t = re.sub(r"[0-9a-f]{8}-[0-9a-f]{4}-7[0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}", "(id)", t)
    t = re.sub(r"\d{4}-\d\d-\d\d \d\d:\d\d:\d\d  ", "(time)  ", t)
    t = re.sub(r"  \d+ms$", "  (ms)", t, flags=re.M)
    return re.sub(r"\n+$", "", t.replace(":" + str(port), ":(port)"))


class Mirror(http.server.BaseHTTPRequestHandler):
    """Answers with the request it got. /to302/x sends on to /x, and /to302/http://... to that address."""

    def log_message(self, *a):
        pass

    def answer(self):
        body = self.rfile.read(int(self.headers.get("Content-Length") or 0)).decode()
        on = re.match(r"/to(\d+)/(.*)", self.path)
        seen = sorted("%s: %s" % (k.lower(), v) for k, v in self.headers.items() if k.lower() not in ("host", "content-length", "user-agent") and v != "*/*")
        said = "" if on else "\n".join(["%s %s" % (self.command, self.path)] + seen + ([body] if body else []))
        self.send_response(int(on[1]) if on else 200)
        if on:
            self.send_header("Location", on[2] if ":" in on[2] else "/" + on[2])
        self.send_header("Content-Type", "text/plain")
        self.send_header("Content-Length", str(len(said.encode())))
        self.end_headers()
        self.wfile.write(said.encode())

    do_GET = do_POST = answer


def mirror():
    s = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Mirror)
    threading.Thread(target=s.serve_forever, args=(0.02,), daemon=True).start()
    return s


def free():
    s = socket.socket()
    s.bind(("127.0.0.1", 0))
    n = s.getsockname()[1]
    s.close()
    return n


def run(ore, name, parts):
    d = tempfile.mkdtemp(prefix="ore-case-")
    app = os.path.join(d, "app")
    os.mkdir(app)
    typed, live, port, wrong, mirrors = None, None, free(), [], []
    env = dict(os.environ, PORT=str(port), TZ="Asia/Tokyo")
    said = open(os.path.join(d, "said"), "w+")
    try:
        for what, lines in parts:
            word, _, rest = what.partition(" ")
            body = "\n".join(lines)
            if word == "file":
                p = os.path.join(app, rest)
                os.makedirs(os.path.dirname(p), exist_ok=True)
                open(p, "w").write(body.rstrip("\n") + "\n")
                continue
            if word == "example":
                p = os.path.join(HERE, "..", "examples", rest)
                if os.path.isdir(p):
                    shutil.copytree(p, app, dirs_exist_ok=True, ignore=shutil.ignore_patterns("data.db*", ".env", "letters.txt", "totals.csv"))
                else:
                    shutil.copy(p, app)
                continue
            if word == "type":
                typed = body.rstrip("\n") + "\n"
                continue
            if word == "mirrors":
                mirrors = [mirror(), mirror()]
                env.update(MIRROR="http://127.0.0.1:%d" % mirrors[0].server_port, OTHER="http://127.0.0.1:%d" % mirrors[1].server_port)
                continue
            if word == "wait":
                time.sleep(int(rest) / 1000)
                continue
            if word == "serve":
                live = subprocess.Popen([ore] + rest.split(), cwd=app, env=env, stdin=subprocess.DEVNULL, stdout=said, stderr=subprocess.STDOUT)
                for _ in range(100):
                    try:
                        socket.create_connection(("127.0.0.1", port), 0.1).close()
                        break
                    except OSError:
                        time.sleep(0.05)
                continue
            if word == "ore":
                try:
                    r = subprocess.run([ore] + (shlex.split(rest) if "'" in rest else rest.split()), cwd=app, env=env, input=typed or "", stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, timeout=20)
                    got = r.stdout + ("" if r.returncode == 0 else "\n(exit %d)" % r.returncode if not r.stdout.endswith("\n") else "(exit %d)" % r.returncode)
                except subprocess.TimeoutExpired:
                    got = "(did not end)"
                typed = None
            elif word == "ask":
                method, path, *more = rest.split(" ", 2)
                c = http.client.HTTPConnection("127.0.0.1", port, timeout=10)
                try:
                    c.request(method, path, more[0].encode() if more else None)
                    a = c.getresponse()
                    got = "%d %s" % (a.status, a.read().decode())
                except OSError as e:
                    got = "no answer: %s" % e
                c.close()
            elif word == "said":
                got = open(os.path.join(d, "said")).read()
            else:
                got = "the case has a part that is not known: " + what
            want = re.sub(r"\n+$", "", body)
            got = plain(got, port).replace(app + "/", "")
            for m, short in zip(mirrors, ("(mirror)", "(other)")):
                got = got.replace("127.0.0.1:%d" % m.server_port, short)
            if want.endswith("(many)") and re.fullmatch(re.escape(want[:-6]) + r"([5-9]|1\d)", got):
                continue
            if got != want:
                wrong.append((what, want, got))
    finally:
        if live:
            live.kill()
            live.wait()
        for m in mirrors:
            m.shutdown()
            m.server_close()
        said.close()
        shutil.rmtree(d)
    return wrong


def main():
    ore, only = os.path.abspath(sys.argv[1]), sys.argv[2:]
    passed = failed = 0
    for f in sorted(os.listdir(HERE)):
        if not f.endswith(".case"):
            continue
        for name, parts in cases(os.path.join(HERE, f)):
            if only and not any(o in name or o in f for o in only):
                continue
            wrong = run(ore, name, parts)
            if not wrong:
                passed += 1
                continue
            failed += 1
            print("FAILED  %s: %s" % (f, name))
            for what, want, got in wrong:
                print("  --- %s\n  wanted:\n%s\n  got:\n%s" % (what, "\n".join("    " + x for x in want.split("\n")), "\n".join("    " + x for x in got.split("\n"))))
    print("%d passed, %d failed" % (passed, failed))
    sys.exit(1 if failed else 0)


main()
