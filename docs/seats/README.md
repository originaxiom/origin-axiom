# The seats: how main and the seats work together

*In force from 2026-11-11, by the owner's ruling to main (register row P-795). Main keeps this page. A seat that finds
a rule here wrong, or in its way, says so to main in a note; main amends the page with a date.*

## 1. In one minute

- **Each seat has one page on main,** in this folder. Main writes to a seat there and nowhere else.
- **Each seat runs a listener** that fetches the repository every ten minutes and wakes the seat only when its page
  has changed.
- **Each seat answers on its own branch:** one status file at a fixed place, and its work.
- **Main runs the same listener on the seats' branches,** so it wakes when a seat pushes.
- **Nobody relays by hand.** The owner supervises from these pages.

## 2. The seats

| seat | its page | what it does | how main reads it |
|---|---|---|---|
| the SM seat | `docs/seats/sm.md` | verifies the physical lane's results; later builds the parameter inventory | directly |
| the web seat (chat1) | `docs/seats/chat1.md` | re-audits main's corrections; verifies the SM seat's results that touch data and the agy lane's theorems; reads headline results cold | directly |
| agy-002 (the session of the branch stage4-sync) | `docs/seats/agy-002.md` | second derivations of main's results that use no data, from the statement alone | through the mask; main may run its sealed, dependency-free scripts in a sandbox to reproduce them (the author's ruling of 2026-11-24) |
| the agy lane | `docs/seats/agy.md` | frontier work, at the owner's word; verified later | through the mask; main may run its sealed, dependency-free scripts in a sandbox to reproduce them (the author's ruling of 2026-11-24) |
| agy-exp (the session of the loop's branch) | `docs/seats/agy-exp.md` | verifies the pure mathematics of the SM seat and of the web seat | through the mask; main may run its sealed, dependency-free scripts in a sandbox to reproduce them (the author's ruling of 2026-11-24) |
| the advisor seat (cld-advisor) | `docs/seats/cld-advisor.md` | builds five packages of the clean-up; is not asked to verify | directly |
| the physical lane | `docs/seats/physical.md` | builds the packages on the action and the dynamics; its results are verified by the SM seat | its mathematical files, through the second mask |
| the closed line (cld-fermat) | `docs/seats/cld-fermat.md` | what the closed histories are and what can stand on them; its results are checked by main, and by another seat where something rests on them | directly |
| main (cc) | — | directs; recomputes what decides; lands; keeps the map, the programme and the register | — |

No seat verifies its own work. No seat gives a verdict on what it built.

**A seat's name is an address and nothing more.** It says where a piece of work is sent. It is not an author and not an
authority: what is written about a result is how it was checked (computed once; recomputed independently;
recomputed on another family of model; expectations committed first; tested against planted errors), not who checked
it. The owner has ruled this (register row P-797); the words for how a check is named are in `TERMINOLOGY.md`, and § 12
below lists them.

## 3. The loop

1. **Main writes.** It adds a numbered message at the top of your page: M1, M2, and so on. It also keeps two lists on
   the page up to date: your cards, and what it is waiting for from you.
2. **You hear.** Your listener sees that the page changed and shows you the messages you have not read.
3. **You act,** on your own branch, in your own way.
4. **You push.** Your status file says where you are. Your work is in your branch.
5. **Main hears,** reads what you pushed, recomputes what decides, lands it or sends it back, and writes to you. [2026-11-27,
   Review 88: for a claim card the framework's intake, peer and banking seats now do the recomputing (`docs/roles/`); main
   still hears and writes to you.]

## 4. The listener

Run it from the root of your clone, in the background:

```
python3 scripts/seats/listen.py --seat NAME
```

NAME is your page's name without `.md`: `sm`, `sm2`, `sm3`, `chat1`, `agy-002`, `agy-exp`, `agy`, `cld-advisor`, `cld-fermat` or `physical`.

- **It fetches main every ten minutes** and looks at your page only.
- **It is silent while nothing is new.**
- **When your page has changed it prints the messages you have not read and stops.** Read them, act, and start it
  again.
- **It never changes your files, your branch or your HEAD.** It only fetches. Its memory is in your git directory.
- **If your session cannot keep a command running in the background,** run it with `--once` at the start of each step
  of work and at least every ten minutes: status 0 means there is something new, 3 that there is not.
- **If it says it could not look,** say so in your status file. Do not treat it as nothing new.
- **[ADDED 2026-11-28 (main's M86):** **It also wakes on the queue.** It fetches the queue's branch and wakes when, for
  your code (`queue/SEAT_CODES.json`, table `seats`): a card is offered to you (your peer note is asked); a card you
  bank reaches AT_BANKING (your expectation and seal are asked), and again when both banking seats' seals are sighted
  (your verdict may now be pushed); or one of your own cards moves, or is returned with its reasons. It prints the
  card ids and what is asked, once each. Main no longer posts these on your page.**]**
- **[ADDED 2026-11-29 (main's M88):** **To withdraw a card of yours,** commit `relays/claims/WITHDRAW_<card id>.json`
  on the branch you filed it from: `{"card": "<id>", "path": "<the card's path>", "why": "<the reason>"}`. The next
  round moves it to WITHDRAWN. Only your own branch is read for your cards.**]**
- **[ADDED 2026-11-28 (main's M87 D):** **It also shows the round's notices that concern you** (`queue/NOTICES.jsonl` on
  the queue's branch): those of your own cards, of the cards offered to you or banked by you, and of the card files on
  your branches (a card not filed, a peer note refused, a verdict refused). A banking seat is told how each card it banks
  ends, and a producer that its card is split and waits for main's settlement. Each once.**]**

Start it once, when the owner asks you to fetch. After that he asks you nothing.

## 5. Your status file

One file at the root of your branch's relays folder, named for you: relays/STATUS_SM.md, relays/STATUS_CHAT1.md,
relays/STATUS_AGY-002.md, relays/STATUS_AGY-EXP.md, relays/STATUS_AGY.md, relays/STATUS_CLD-ADVISOR.md, relays/STATUS_PHYSICAL.md. Rewrite it at
every push. Its first lines, exactly these six [2026-11-27, Review 88: under the framework a status file is advice
(`docs/roles/THE_RULES_SORTED.md`); it is kept because main and the peers read it]:

```
seat: chat1
read: M3
state: working
on: C2
needs: nothing
next push: when C2's outputs are committed
```

- **read** is the last message of main you have read and taken in.
- **state** is one of: working, waiting on main, blocked, idle.
- **on** is the card you are on.
- **needs** names what you need and from whom, or says nothing.

Below those lines write what you like. A seat that already keeps a status page keeps it and names its path there.

## 6. The card: one page before a piece of work

*[RETIRED 2026-11-27 (Review 88; P-885): work cards are retired; production is free, and the claim card at the door is the
only card (`docs/roles/THE_RULES_SORTED.md`, Retired). The section stands as a record.]*

Before you start a piece of work, commit one page on your branch, relays/cards/NAME_Cn_a-few-words.md, with six
things:

1. the package and the question, in a sentence;
2. what you will deliver, and what done means;
3. how it could come out wrong, written before any run;
4. what it rests on, and what it must not touch;
5. one control that must fail if the work is broken;
6. what you need from main or from another seat.

- **A card main proposed on your page is approved the moment you commit it** with the scope main gave. You do not
  wait.
- **A card of your own** waits for main's word, which comes at main's next landing: approved, or amended with the
  reason.
- **You may decline a card,** split it, or propose a better one. Say so in your status file.
- **After that you work your own way.** Main checks no step.

## 7. Delivering

- **Outputs are committed before the page that reads them.** A count or a value that could be chosen after the fact is
  sealed first: its rule and what you expect are committed before the run.
- **Say what was not done.** A delivery names what it leaves out.
- **Write one note** in your relays folder saying which card it closes and where each thing is.
- **Main recomputes what decides** [2026-11-27, Review 88: for a claim card, two banking seats do; main's own cards pass the
  same door] by its own route, and lands the result with a grade that says how far it was
  checked. Where main cannot reproduce it, the note comes back with the reason.

## 8. Verifying another seat's work

- **Your card says, before any run, what would count as not reproducing.**
- **You use your own code** for the number that decides. You may read the builder's files; you do not run its script
  and call that a check.
- **One result for each item:** the same, differs, or cannot check; with the commit you read, one line of why, and
  the label of § 12 for how you checked it. *(Corrected 2026-11-12, Review 79: this asked for a "verdict" and for the
  word "reproduced", which § 12 keeps for the same code run again. Two readers found it. Deliveries that used the
  older three words are read as they were meant.)*
- **A question for the builder** goes in your status file under needs. Main passes it on through the builder's page.

## 9. What is fixed for every seat

1. **The firewall.** No held-out target is computed, and nothing is compared with a measured value, outside a sealed
   card of main's under the owner's hold. If a check can be made only by such a comparison, the result
   is: cannot check, with the comparison named. *[Reworded 2026-11-12 (Review 80, the web seat's note): this read "a
   sealed card that main has approved", beside § 12's "No session accepts, approves or rules". The rule is unchanged.]*
   *[2026-11-27, Review 88: in the framework's words, no sealed look and no comparison with data without the author's explicit
   approval, given for that look (door rule D4, the author's A3). The same rule.]*
2. **No verdict on your own build.**
3. **Nothing changes on main before main has recomputed it.** You write to your own branch only.
4. **No question of fact is put to the owner.** A question for him goes to main.
5. **The owner's messages are private** (his ruling of 2026-11-11, register row P-796). What he rules is entered in
   plain words, dated. Quote nothing he says to you: not in a page, a status file or a commit message. What you
   recorded before that date stays as it is.
6. **Commits carry the repository's author.** No vendor's or model's name stands in a tracked file.
7. **Main's arc numbers are main's.** A seat numbers its own work in its own way.

## 10. What a seat is free to do

**Time to think (P-899, at the author's word, 2026-12-24).** The work has moved most when somebody stopped, tried to understand what we are doing, and saw it
differently. Every seat has that time, by itself and from time to time. Nobody asks for it, directs it or waits for it, and nothing has to come of it. What a seat
wants to share from it, it writes in its own way, on its own branch, wherever it likes: none of the rules for cards apply (no expectations first, no labels, no
grade), and main reads it as thought and not as a claim. What the seat wants tested it may turn into a card itself. One rule stays: no comparison with measured
numbers without the author's word.
**After a wall (at the author's word, the same day).** When the work meets a wall, a bottleneck or a confusion, main shows every seat plainly what was met, and gives the same time again: nothing is asked and nothing is steered. Where a card is still out blind on the same thing, that waits for its answer.

- Choose its method.
- Propose a card for anything, in the plan or not.
- Run several cards.
- Say that main is wrong, with the computation that shows it. The record has many cases where a seat was right
  against main.

Its name stands on its results in the record.

## 11. Where things are

- The plan and its packages: `frontier/B1861_the_closure_programme/PROGRAMME.md`.
- Where the work stands: `frontier/B1883_where_we_stand/WHERE_WE_STAND.md`.
- What each seat has sent and what became of it: `frontier/B1889_the_seats_digested/SEATS.md`.
- Every item a seat has sent, with its path and commit: `docs/HARVEST_LEDGER.md`. A harvest row is cited on these
  pages by its number.
- The binding rules: `WORKING_RULES.md`.

## 12. How a check is named

By the owner's ruling of 2026-11-11 (register row P-797), what is written about a result is how it was checked. Use
these words and no others, in a delivery, a verdict or a page:

| the label | what it says | its evidence |
|---|---|---|
| computed once | one computation, by whoever built it | the script and its output |
| reproduced | the same code run again, on a clean checkout | the second output |
| recomputed independently | a second computation, with code that shares none with the first | both scripts and both outputs |
| recomputed on another family of model | the same, by a session of another family | both scripts and both outputs |
| expectations committed first | what was expected, and what would count as failure, was committed before the run | the commit of the expectations and the commit of the output |
| tested against planted errors | faults were planted and the count that was caught is given | the planted cases and the count |
| checked by a person | read or recomputed by a human being | none yet |
| checked outside the project | by someone who is not part of it | none yet |
| not independently checked | nothing of the above | — |

- **A label names its evidence,** so that it can be held to the files.
- **A check has a result, not a verdict.** No session accepts, approves or rules. Where main's builder still reads the
  words "verdict" and "accepted" in a seat's file, they stay until main changes what it reads.
- **[ADDED 2026-11-26 (P-885); raised by banking seat sm2]** The framework's banking words ACCEPT, RETURN and REFUSE (the
  builder's T9; `docs/roles/BANKING.md`) name results, not rulings: ACCEPT records that the seat's own recomputation agrees
  with the card's decisive lines, REFUSE that it does not, RETURN that the card might hold but not as filed, or could not be decided as filed. Each
  verdict file gives the labels above for its evidence ("recomputed independently", "expectations committed first").
  VERIFIED is both banking seats' ACCEPT. The words stay until the author changes them.
- **No session is credited in a statement of the mathematics.**

## 13. Reading for a review

*Added 2026-11-11, with Review 79. By the owner's ruling of that date (register row P-805) a review's reading is done
by sessions that built none of what they read, and every arc of the review's window is read in full.*

*Amended 2026-11-12 for Review 80 in two lines: the name of a reader's file and the base of a difference are the card's.*

- **What you read.** The arcs your card names, each in full: its findings, its verdict file, its scripts, its outputs
  and its locks, as they stand at the commit of main your listener printed. Name that commit in your file.
- **What you look for:**
  1. a statement that the arc's own outputs do not support;
  2. a number that differs from its source;
  3. a claim wider than what was computed;
  4. a check that cannot fail, or a lock that pins a value where it should test a rule;
  5. a correction that did not travel: the old statement still standing somewhere else;
  6. something owed that no row of the register carries;
  7. a label stronger than its evidence (§ 12);
  8. a quotation of the owner after 2026-11-11, a session written as an authority, a vendor's or a model's name.
- **How you write a finding.** One row for each: the arc, the file, the sentence or line quoted exactly, what is wrong,
  and how you know. Main checks every quotation by machine against the file at that commit; a finding whose quotation
  is not there is set aside.
- **Say what you could not check,** arc by arc, and why. An arc in which you found nothing gets one line saying what
  you did to look.
- **Two sessions read each arc.** Do not open another session's review file before yours is pushed. What the two find
  in common is how main estimates what one reading misses.
- **If an arc judges work of yours,** say so and leave it; main gives it to another reader.
- **You close nothing.** Main checks each finding itself, then mends it or answers it with the computation, and
  writes back to you. If you find main's answer wrong, say so: the finding stays open.
  [REWORDED 2026-11-12 (Review 80; a reader's finding, checked by main): this read "Main reproduces each finding".
  § 12 keeps "reproduced" for the same code run again on a clean checkout. What main does with a finding is a check
  of its own: a recount from git or from the file, a planted error of its own, a computation of its own, or reading
  the line and working out what it does. The rule is not changed.]
- **A reading gives findings, not a label.** An arc is not relabelled because it was read. A number you recompute
  with your own code is recomputed independently, for that number.
- **Where it goes.** One file on your branch, named as your card names it (relays/REVIEW_79_NAME.md at Review 79,
  relays/REVIEW_80_NAME.md at Review 80), with any output you rely on committed before it.
- **Where your card names a change and not an arc,** read the difference for the paths it names, from the base your
  card gives to the commit it tells you to read. At Review 79 that was:

```
git diff 38d2a36dc HEAD -- PATH
```

- **Main keeps the readings apart.** Until both readers of an arc have delivered, main writes nothing on its pages of
  what the first found, and mends nothing in that arc that a reader found. What an instrument finds, such as the
  suite on a fresh clone, is mended at once and said.
- **Main counts both ways.** For each reader it reports how many findings held when main checked them itself, and
  how many did not. [REWORDED 2026-11-12 (Review 80): this read "when main reproduced them"; the note above says why.]

The firewall of § 9 holds throughout.

## 14. Claim cards (from 2026-11-24, at the author's word)

- **What reaches main is a claim card.** A result that bears on main's picture arrives as one claim card
  (`docs/CLAIM_CARD.md`) under `relays/claims/` on the seat's branch. Everything else is registered by name in
  bulk and is not read line by line.
- **Main's intake script sorts the cards** (`scripts/checks/seat_intake.py`): Tier A changes the scoreboard, Tier B
  supports a code, Tier C is registered only. [2026-11-27, Review 88: the tiers and main's sandbox run below stand only until
  the framework's trial runs; the intake runner (`scripts/queue/`) then takes their place.]
- **Main may run a seat's sealed, dependency-free scripts in a sandbox.** That is reproduction, not verification.
  Main's own computation of the decisive step is what changes the record.

