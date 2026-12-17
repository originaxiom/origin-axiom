# Supplement to E · 2026-12-17

After the four-step loss in producer.txt, test the entire incidence
pattern on paths starting at the empty record. This is a conditional
interface. Each step includes the last record and may include any
subset of earlier records. Read earlier records in increasing rank.
Use left multiplication by L for absence and R for presence.

Through depths 1 to 6 expect 33867 paths total, 32768 distinct endpoints
and positive products at depth 6. Decode from the final record alone.
The single direct grandparent bit per eligible step should instead
give 32 strings there, 1024 paths each. Expect one DECISIVE line.
Run blocks.py normally and with --one-bit. The latter must reject
injectivity with exit one and "one bit merges distinct histories".
No claim of a preferred component, interface or physical realization.
