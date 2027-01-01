# Comparison

Is ore simpler than what already exists? The same tasks, written in several languages and frameworks.

Measured on 2026-12-31. Size is the number of words and symbols, counted by [count.ore](count.ore).

**The ore programs in this folder are early drafts, written before ore could run, in a syntax that has changed since. They were never run. Every other program was run.** For ore as it is today, see [the same tasks in six languages](languages/README.md).

## Small tasks

| Task | ore (early draft) | awk | Perl | Python | Ruby | Node.js |
|---|---|---|---|---|---|---|
| filter | 20 | 20 | 28 | 46 | 49 | 82 |
| total | 15 | 24 | 35 | 51 | 52 | 85 |
| rank | 55 | 46 | 63 | 86 | 93 | 109 |

ore is about even with awk here, so text processing is not the reason to build it.
The `early-draft.txt` files use syntax that has since been dropped or changed.

Run them with `sh small/run.sh`.

## Todo API

Five operations (list, read, create, change, delete), then one custom action (`finish`).

| | Five operations | With `finish` | Invalid input |
|---|---|---|---|
| ore (early draft) | 14 | 47 | rejects all, by design |
| ore (current draft) | 14 | 26 | rejects all, by design |
| json-server | 8 | not possible | accepts most |
| Rails, typed by hand | 27 | 56 | accepts some |
| Rails, including generated code | 272 | 290 | accepts some |
| Django REST framework | 128 | 196 | accepts some |
| FastAPI | 423 | 473 | rejects all |
| Express | 634 | 673 | rejects all |
| Node.js, standard library | 760 | not written | rejects all |
| Python, standard library | 798 | not written | rejects all |

"Accepts some" means that a number for `text`, an unknown field, and `"yes"` for `done` were all accepted with default settings.

`probe.sh` sends the requests to a running server:

```
bash probe.sh fastapi http://127.0.0.1:38481/todo
```

## Limits

- One author wrote every version. An expert in each framework could write some of them shorter.
- FastAPI and Express are strict because strict checks were written into them.
- The Rails counts leave out routes, settings, and the files made by `rails new`.
- `django-rest/` and `rails/` hold only the files that matter for the count. They need a generated project around them to run.
- Pages and login were not compared. For speed, see [ten standard programs](speed/README.md).

## Versions

FastAPI 0.170.8, SQLModel 0.0.66, Django 6.1.4, Django REST framework 3.18.3, Express 5.3.0, Zod 4.6.7, json-server 1.0.0-beta.15, Rails 7.2.4, Python 3.15.2, Node.js 26.0.0, Ruby 3.1.2, Perl 5.34.1.
