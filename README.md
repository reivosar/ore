# ore

A programming language where everything is a message.

> Status: philosophy only. There is no implementation, and the syntax is undecided.

## Everything is a message

- Everything is an object: a number, a piece of text, a record, a file, a page, an API.
- There is one thing to do: send a message to an object and get an answer.
- `3 + 4` sends `+ 4` to `3`. Arithmetic is not a special case.
- Choosing and repeating are messages too, not special syntax.
- The receiver decides how to answer. The sender never reaches inside it.
- An answer is an object, so it can take the next message.

## Every object lives alone

- Objects share nothing. The only way to affect another object is to send it a message.
- An object handles one message at a time, so its state is never half changed.
- Many objects work at once. One that is slow does not hold up the others.
- A message is sent the same way whether the receiver is in the same program or on another machine.

## Let it fail

- When something goes wrong, the object stops instead of carrying on with a broken state.
- A failure stays inside the object that failed. The rest keeps running.
- Another object watches it, and starts it again from a known good state.
- Code describes what should happen. It is not buried under defensive checks.
- A failure is always reported. Restarting is not hiding.

## The outside world sends messages too

- A line typed in the terminal, a button pressed on a page, and an HTTP request are the same message, arriving through different doors.
- An API is an object that is open to the outside. It is not a separate layer to write.
- Storage, input checking, and pages come with the language.
- Native commands stay out of sight. People write only in the words of the language.

## Answers come at once

- Send a message, see the answer. There is no setup and no ceremony.
- A message the receiver does not understand is never ignored. It stops, and says what the receiver does understand.

## Names

- A name is a label for an expression, not a box to put things in.

## Simplicity

- Simple means little to remember, not few characters to type.
- One way to read each line: the writer, the reader, and the machine take the same meaning.
- Syntax that needs a lecture does not get in.

## Where it comes from

- Smalltalk: everything is a message.
- Erlang: objects live alone, and failure is expected.
- The shell: type a line, get an answer.
- Haskell: a name stands for an expression.
