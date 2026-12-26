# Expectation for main's card M62 (B2103, P-950), hostile: all paths at once (seat fam1-v1-unset-06)

Read: the card, B2103's FINDINGS, P-945 to P-950, B2064 and B2068 on main. Not read: B2103's programs and their outputs. From memory: McShane's
and Bowditch's identities; Mirzakhani's and Tan, Wong and Zhang's for a hole with a length. No data. Before any run.

By hand already:

1. **Theorem 3 is right, and is half a statement.** What the round does to a path turns its share into the conjugate, so only the real part of a
   sum over one round has a meaning; the rest hangs on which path of each ring one takes. *But there is a natural choice:* a round with an odd number
   of exchanges takes the one side of the track to the other. So "all paths, one round" can be read as "one side, two rounds", and then what is
   left is Bowditch's own number for one side. So theorem 3 follows from his theorem in two lines, and also says why that number has no real part.
2. *What cannot cancel has a size there:* true with the hole open. But it is the size of the end that was there before anybody added up paths.
3. **P-950.** When the hole is closed the loop l round both records is no point any more but a closed way with a length L. Then the weight of a path is another one,
   h = log((e^(L/2) + e^p) / (e^(-L/2) + e^p)) for a path of length p, and its share is h over L/2. I expect: over two rounds nothing; **one side, or one round, gives half of what the turn done twice
   does along l. Closed, that is a full turn, or an n-th of one with an axis of order n: so pi i / n, the same for every history.** The size is gone and a
   count is left. As a share it is 2 pi i / (n L): one over the length of the loop.
4. *Where this line lives there is nothing to add up:* on the round and the two flat histories the paths have no such lengths, and the sum has no end.

To be run: theorem 1 at lengths of my own; the open ends of five histories; then closed ones, with axis and without, as long as they are curved the right way. What would
prove me wrong on 3: a closed history whose one side gives a number that knows its size.
