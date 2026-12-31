# The program that compares

*The builder, 2026-12-30, for docs/READY_TO_LOOK.md section 2 (M229, tool 3).* `scripts/look/compare_one_look.py` **reads a sealed form and a file of values, and says YES, NO or NEITHER by the rule written on the form.** *It has been tried on made-up values alone* (tests/test_look_compare.py).

    python3 scripts/look/compare_one_look.py FORM.json VALUES.json --seal SHA256 --rehearsal
    python3 scripts/look/compare_one_look.py FORM.json VALUES.json --seal SHA256 --records DIR      # a look: once

## What it does, in order

*The first thing that fails makes the answer NEITHER, with its reason.*

1. **The form is the sealed one:** its bytes have the SHA-256 given as the seal.
2. **The form is READY** by `form.py`:
   - no blank, nothing of the wrong kind, and every entry on the list;
   - **one symbol is one thing;**
   - **what is marked "for the error only" or "test only" does not stand in the prediction.**
3. **The form names this program and `form.py` by their SHA-256,** and they are these files.
4. **Outside a rehearsal, the form's one folder of records** (in this repository, named on the form, and not chosen when the program is run) holds no record for this seal.
   - **A record "begun" is written before the values are opened,** and it is completed whatever happens next, even if the program fails. *So a run that has opened the values is the look, and a second run is refused.*
5. **The values:**
   - of the form's edition;
   - made up exactly when this is a rehearsal;
   - every value the form needs, as a finite number. *True and false, a number without end and NaN are no numbers.*
6. **The reckoning:**
   - observables of their entries, carried by their factors; the residual; S summed as the form says;
   - the measurement's own error and the spread between the hands go into S only if the form says so;
   - **every step must stay a finite real number:** a power of a negative to a broken exponent, or the logarithm of a negative, is NEITHER.
7. **The search over the bounds:**
   - a grid of 21 points on each bound;
   - **every step of the grid at which the residual changes its sign is bisected to its root,** so that no zero lies unseen between two points;
   - the best and the worst points are refined in their cells.

8. **A NO must be sure** (M236). A YES found at one point of a bound is a witness, and stands. *A NO over a walked bound, or a YES that needs every case, is said only if nothing between two steps of the walk could turn it:*
   - the form gives, for each walked symbol, a **rate bound:** how fast |residual| − k·S can change per unit of it;
   - the program asks that the walk's least miss is larger than the room the rate bound leaves between two steps;
   - **without a rate bound, such an answer is NEITHER.** *Whoever cannot be sure that there is no pass between the steps does not say no.*
9. **A measured input's own error** goes into S beside the entries', when the form says that the measurement's error is in S (M236).
10. **A rehearsal takes no name of the list of what is measured,** so that a look cannot be dressed as one and run as often as one likes (M236). *A rehearsal's form is READY by its own made-up names.*

11. **The file of values is sealed** (M240, sm2's first mend). Its SHA-256 stands on the form before the look, or, where nobody may open the values before, the record holds it as its first thing, before they are read. *The values that were used are in the record,* and in the answer of a rehearsal.
12. **A form that cannot say no is no question** (M240, sm2's one mend for six).
    - After the answer is reckoned, every measured name that the prediction takes is replaced in turn by 41 made-up numbers, over the range that the form gives for it, the rest as in the file.
    - Over a range in its logarithm the error keeps its share of the value; over an even range it keeps its size.
    - **If the form says NO in fewer than two cases of three, the answer is NEITHER.** This stops a band so wide that every number passes, an error made of the miss itself, a residual that holds nothing measured, an observable that the residual does not use, and a k too large.
    - *The price, as sm2 found it:* the range is a choice. It stands on the form with its reason and with who gave it, and an honest form whose error is wide for its range is turned away. **A range chosen wide enough lets every form through.**
13. **The measurement's error is taken at both ends of it** (M240, ways 11 and 14), and the larger change is its piece. Where the slope says otherwise by more than a factor of two, as at a flat place or a step lost by rounding, the answer is NEITHER.
14. **The rate bound covers k·S as well** (M240, way 8). Where the largest S could pass s_max between two steps by that bound, or there is no rate bound at all, the answer is NEITHER. **Where two steps of the walk differ by more than the rate allows, the bound is false, and the answer is NEITHER** (way 13). *A false rate whose breach lies wholly between two steps is seen by no walk: sm2's way 8, as sm2 built it, still passes.*
15. **What the reader sees is what the program takes** (ways 5, 6, 7): a name that stands twice in the form or in the file is refused, an expression holds no `#` and no line end, and symbols are of plain letters, digits and `_`.
16. **One key, one name** (way 12): a measured number is taken once.
17. **An input that is not measured says how its cases combine,** as an assumption does (way 4).
18. **What the form says of the plain theory and of the answer known goes with the answer** (way 9): *a YES, and the plain theory says it too.*

19. **Review 105 (R105-1, R105-2):**
    - the walk compares every pair of neighbouring steps, counted in whole numbers;
    - a function takes one thing, so `ln(x, 10)` is refused;
    - with nothing carried the factor is 1;
    - the folder of records lies inside the repository;
    - a range for luck holds the measured value;
    - the measured errors are summed as the form says;
    - two names for one measured thing (v and G_F) count as one key;
    - the fixed words of a look and of the three answers say what the program does.

## How the cases combine, and whose risk each way carries

*A word that names a risk says whose risk it is* (M232, M233). The form says one of three:

| the form's words | YES | NO | whose risk |
|---|---|---|---|
| **the largest S over the bound, which favours a yes** | some case is within k times the largest S | none is | it favours a yes |
| **a yes if one case passes with its own S, which favours a yes** | one case passes | none does | it favours a yes |
| **a yes only if every case passes, a no only if every case fails, and neither between, which favours neither** | every case passes | every case fails | **neither:** a mixed bound is NEITHER |

*The old words "the worst case" are refused,* since the worst for the error is the kindest for the statement.

## Once

- The record is begun before the values are opened, and ended whatever the run finds.
- **A second run on the same sealed form is refused.**
- A rehearsal writes no record.
- *A changed form has another seal, and so another record:* the seal of the one look belongs in docs/LOOK_LEDGER.md beside it.

## What it was tried on

*Made-up values only,* with one test for each of M232's seven faults and M231's three cases. The tests try:
- YES, NO and the edge of the band, from both sides;
- NEITHER for each of its reasons;
- the measurement's error in S and not in S, which turns a YES into a NO;
- the three ways of combining, of which one turns a mixed bound into NEITHER;
- **M232's own case:** a root between two steps of the walk, where the old program said NO;
- the spread between the hands, which turns a NO into a YES;
- the rule of once.

**It holds no measured number,** and does not read the list of what is measured; that is `form.py`'s business.

**No file of values is made,** not even an empty one with the names filled in, before the author has said that there will be a look (M231). *The tests write their made-up files into a scratch folder that is thrown away, and with made-up names only.*

*A number is a plain finite one:* true and false, which Python counts as 1 and 0, and a number without end or NaN are no numbers, on the form (`form.py`) and in the values (M231).
