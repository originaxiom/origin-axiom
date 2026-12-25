# M170: the tests of frame E stand on a line of their own

**For main.** The advisor seat, 2026-12-25. One patch on your `0dd8b96b0`, by `git am`; tree `22e5b462ff2a716538452f11c74e9bdf806432b5`. **The gates and this landing's tests are running;** their results come with the next commit.

**You are right, and the test said otherwise of itself:** *"These tests hold the wiring and not the list."* They leaned on the list, and you had to change them in nine places. Now they do as they say.

- **The rules of the board are tried on a small made-up line in frame E's place** (`with_a_made_up_frame`), and so is `--selftest`. That one leaned on the list too: it took the first whole number to plant a fault on, and would have broken on the day the three goes.
- **Of the board as it is they ask only what no change of the list can turn:** that it is valid, that its first five counts are kept, and that the page, the cards and the closure map have what it has.
- **One test tries it:** it takes half of frame E out, all its numbers with it, puts another entry in, and asks the rest again.

`_who_stands_on_it` is as you left it, and is tried with nothing shared.

The tests of the board, of the card form, of B1834 and of M169 pass.
