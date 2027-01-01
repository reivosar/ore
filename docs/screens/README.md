# A sample of a screen

**This does not run yet.** It shows how a page is meant to be written, and what it is meant to look like. Only the last line of the code is missing from ore today: with `api open hana_kitchen` in its place, the same app runs as an API.

This is everything a small restaurant writes to take bookings:

```
@policy {
  name: not empty
  people: 1 to 10
}
Booking {
  day Date
  people Number
  name String
}

HanaKitchen {
  welcome() String
  book(booking) String
}

@share
hana_kitchen {
  @use(db)
  welcome: "Dinner from six, every day. Tell us when you are coming, and we will keep a table."
  book(booking): {
    db bookings add booking
    "See you on $(booking day), $(booking name)"
  }
}

db tables
page open hana_kitchen
```

And this is what its guests see:

![The booking page: the name of the restaurant, a line of welcome, a calendar, the numbers from 1 to 10 for the people, and a field for the name, with the message in red that it must not be empty](page.png)

On a phone:

<img src="phone.png" width="320" alt="The same page on a phone: the calendar, the people, and the name, one below the other">

The pictures were taken in a browser from [mistake.html](mistake.html), which was written by hand in the way ore is meant to write it. Download this folder and open [book.html](book.html) to press the buttons. They only lead from one page to the next, and nothing is kept.

Nothing in the code says what the page looks like. ore reads it from what is already there:

| On the screen | Where it comes from |
|---|---|
| what is on the page, and in which order | the operations of `HanaKitchen`, in the order they are written |
| the words on it | the names: `hana_kitchen`, `book`, `day`, `people`, `name`. `_` is a blank, and the first letter is large |
| the line of welcome | an operation that only reads, and answers with a text |
| a button | an operation that changes something |
| the calendar | `day` is a `Date` |
| the numbers to press | `people` is a `Number`, and its policy allows 1 to 10 |
| the red message | the policy `not empty`, in the same words an API answers with |
| how everything looks | [ore.css](ore.css), which every page gets without asking |

- The page is made by ore, on the computer where the app runs. There is no program in the browser, and no API that only the page uses.
- A button on the page, a request over HTTP, and a line at the prompt send the same message to the same object.

## The look

The page is white and grey. What is pressed or chosen is blue, and a mistake is red. There is no other colour. Its parts, the fields, the calendar, and the button, come from the [Digital Agency Design System](https://design.digital.go.jp/dads/) of Japan, whose code may be used under the MIT License.

- The folder [dads](dads) holds its styles without a change, taken on 2027-01-02 from [design-system-example-components-html](https://github.com/digital-go-jp/design-system-example-components-html) at `afa2052`, with [its license](dads/LICENSE).
- The arrow in the calendar is from the same place. Some of its icons are [Material Symbols](https://github.com/google/material-design-icons), under the Apache License 2.0.
- [ore.css](ore.css) is made by ore. It makes the blue of the parts lighter, their letters to those of the computer, and their corners to rounder ones. It puts them in their places, and lets a day and a number be chosen without a program in the browser.
- This is not a page of the Digital Agency, and the agency has nothing to do with ore.

## What is open

Names in other languages, such as Japanese, for the words on the page, and how ore knows who is asking.
