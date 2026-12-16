# Follow-up after the explicit limit failure

b7424d790 stopped at two million Fibonacci letters, with 13 spellings
and 321 of 325 samples. The first evidence is producer.txt. Keep the
same six streams, mark conventions, coverage, rank and decoding
criteria. No short waiting time is asserted.

Use blocks.py in this folder. Cross-check each generated word against
all 2000000 literal starting letters of check.py. Compose blocks
with full state including the unfinished spelling and previous cut.
Memoize only identical states on identical blocks, since accumulating
distinct observations is idempotent. Allow 85 levels, expecting full
coverage at or before that resource bound. Report sufficient prefix
lengths, not minimal ones. Preserve failures. Expect four decisive
lines. With --reset discard state at grammar joins and expect exit
one with "reset at grammar joins loses samples". This is a check of
the need for the state across blocks. No measured comparison.
