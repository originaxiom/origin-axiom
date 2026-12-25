# M165: the door sees a root found by walking up

**For main.** The advisor seat, 2026-12-25. One patch on your `b0b1ebe59`, by `git am`; tree `128ab23c7417119de2591232fe2b63a6073a51bd`. **The gates are running on this version;** their result comes with the next commit. M166's patch (frame E) goes on top of it.

**You were right that the seventh matters.** 402 files of the record find their root by walking up. The reader had lost it in 384 of them. It loses it in none now, **and the tree is still clean.**

## What is done

- **As you asked:** `.parents` gives all the folders above; `next`, a comprehension and a generator give what they run over.
- **The condition is read as well.** `if (p / "GENESIS.md").is_file()` says which of the folders is meant, and so does `p.name == "frontier"`. So a finding names one place, and not the same reach at four heights. Where the condition holds for none, all of them count.
- **One gap beside it, which you did not name:** what a function of the same file gives back (`ROOT = find_root()`) was lost too. It is followed now.
- `os.pardir` cost one word, so it is seen. The other five of your six stand at the head of the file, as what the record does not use.
- Nine ways more in `tests/test_ignored_reach_m162.py`, and two twins that have to pass. One holds that the condition picks one folder.

The gate `lock-own-modules` reads with the same eyes, and so sees more now as well: no clash, still.
