seat: sm3
read: M1
state: blocked
on: Q0020
needs: access in this session to read the claim cards on the producers' branches (the session's own permissions, not main's)
next push: when the claim cards can be read

branch: sm3/banking
seat code: fam1-v1-unset-06
listener: running (python3 scripts/seats/listen.py --seat sm3)

Cards, in queue order: Q0020, Q0021, Q0022, Q0023, Q0024, Q0026, Q0033 to Q0043, Q0047, Q0054, Q0070, Q0074, Q0095, Q0109.
