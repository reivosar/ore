# API and pages

## API

```
api open shop
```

`shop` needs the interface `Shop`, and only what it lists is open. A single named line, as in `api open big`, needs none.

- `place` is at `/shop/place`: `GET` if it only reads, `POST` if it changes something. Moving a folder changes its address.
- What arrives is turned into its type and held against its [policies](policies.md). All mistakes are answered at once.
- It listens on port 8000 of this machine only. `PORT` and `HOST`, from outside or in [`settings { }`](apps.md#settings), change that.

| Failure | Status |
|---|---|
| input that does not fit, a name given twice, a request that is not clear, text that is not UTF-8 | 400 |
| not found | 404 |
| no size of the content | 411 |
| content over 10 MB | 413 |
| `fail` | 422 |
| a head over 64 KB | 431 |
| not expected. The reason goes only to the log | 500 |

## Pages

`page open` shows an object in a browser, by the same rules as `api open`. [This is how it looks](screens/README.md).

```
page open hana_kitchen
```

| In the interface | On the page, in the order it is written |
|---|---|
| reads, takes nothing, answers a text | the text |
| reads, takes nothing, answers anything else | its name, and the answer below it |
| reads, and takes values | a form, with the answer below it |
| changes something | a form with a button. The answer stands on top |

| What an operation takes | How it is asked for |
|---|---|
| `Date` | a calendar. A day that the policy does not allow cannot be pressed |
| `Number` with a policy of at most 12 whole numbers | the numbers, to be pressed |
| `Bool` | a box to tick |
| `Secret` | a hidden field. It is never a part of the address |
| a type of your own | its attributes, one after the other |
| anything else | a field |

- A list of records is a table. An `id` is not shown, and nothing is `-`.
- The words are the names in the code. `_` is a blank, and the first letter is large.
- Where an API has the same address, a browser gets the page, and everyone else the API.
- Every mistake is told beside its field, and what was typed stays.
- There is no program in the browser. A button counts only when it is pressed on the page itself.
- An operation that takes an object cannot be shown, and that is told before running.
- **There is no login yet.** Everyone who can reach a page can press every button.

## A frame of your own

What stands around a page is a file of HTML beside `index.ore`:

```
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title><!-- title --></title>
  <link rel="stylesheet" href="/ore.css">
  <link rel="stylesheet" href="look/mine.css">
</head>
<body>
  <img src="look/logo.png" alt="Hana">
  <main><!-- content --></main>
</body>
</html>
```

| File | What it is for |
|---|---|
| `page.html` | every page of the app |
| `hana_kitchen.html` | only `page open hana_kitchen` |
| neither | ore brings its own |

- `<!-- content -->` is needed once. `<!-- title -->` can stand anywhere, or nowhere.
- `/ore.css` is the look of ore. Leave it out, and the page has only yours.
- Only files that the frame names with `src` or `href`, or that its stylesheets speak of, are given out. They have to be in the folder of the app, and one that is missing is told at the start.
- After a change, start the app again.
- The frame of ore lets the browser load nothing from elsewhere. Yours may.

## Asking another service

```
"https://example.com/user" fetch
"https://example.com/orders" post {name: "apple"}

orders: "https://example.com/orders" with {authorization: ["Bearer", settings api_key]}
orders fetch
```

- What is in `with { }` goes along as headers. `x_api_key` is sent as `x-api-key`.
- A value is a text, a number, `true` or `false`, a `Secret`, or a list of them, which is sent with spaces between. One with nothing in it is not sent.
- A `Secret` inside a text is only `***`, so `"Bearer $key"` is stopped. Write a list.
- What is sent goes as JSON. With another `content_type`, a text goes as it is.
- JSON comes back as values, anything else as a text. What comes from outside has its type written: `user User: "..." fetch`.
- An answer that is not a success is a failure.
- When the service sends the request on to another place, only `accept` and `content_type` go along, so a key does not leak.
