# B2081 — A state on a closed odd history needs four places more than it has hands before a word can be told from its reverse; for two matrices whose commutator has rank two or less give every word the trace of its reverse

**Verdict: PROVED** (a lemma on matrices and a theorem on closed odd histories, by hand; exact; data-free). **The SM seat's** (its page of 2026-12-25, harvest row 2268, written against an earlier page of its own), gone through by main step by step and tried on pairs and states of main's own. **Read hostilely by agy-exp** (M117, harvest row 2272; its expectations first): the lemma is whole, with one step to be said more plainly; it has a second and shorter proof for most pairs; the theorem holds with an axis as well, which main and the SM seat had only for three places; and the bound is reached for every number of hands. All of it is in the text. The question of P-904. A weave result: every closed odd history. **0 of 19.**

## The question

The author asked what could be the reason for three copies of matter. The SM seat's first answer (row 2256): three is the least number of copies with which a history can be told from the same history run backwards. With one or two places every word in two records has the same trace as the word read backwards; with three, a a b a b b tells. *Could the three copies then be the three places of one state that stands on a closed history?*

## What is put in

- A state of the two records on a closed odd history H: matrices a and b of size n, and T with T a = H(a) T, T b = H(b) T, and T T = 1, or T T of finite order if there is an axis.
- *To tell* a word from its reverse is to give the two different traces.
- *Not put in:* which history, which n.

## Seen first

- **Swept** (2026-12-25): `VERDICT topic-sweep /commutator.{0,40}rank (one|two|2|1)|rank.{0,20}(one|two).{0,40}commutator/: 0 of 1821 arcs on main match (none); 1 register rows match (DONE 1)` (on another subject); `VERDICT topic-sweep /(word|trace).{0,80}(read|run) backwards|(reversed|reverse of (a|the)) (word|run).{0,80}trace/: 0 of 1821 arcs on main match (none); 0 register rows match (none)`; `VERDICT topic-sweep /told from (its|the) (reverse|same)/: 0 of 1821 arcs on main match (none); 1 register rows match (QUEUED 1)` (P-904, this question).
- **B2064** (what a hand is on a closed history: half the sum of the traces of T at the two special points). **B2061, B2063** (where a three was sought before).
- **Literature** (two searches, 2026-12-25; extracts only). That two masses need three generations before matter and its opposite can differ is Kobayashi and Maskawa's (1973), and the one number that tells for size three is Jarlskog's determinant. Pairs with a commutator of rank one can be brought to triangular form at once, and those of rank two need not be (Laffey 1978 and 1980, Guralnick 1979); for size three the one trace that tells is known (Aslaksen, Drensky and Sadikova, arXiv:math/0405389, and before them Sibirskii, Teranishi). The lemma below was not found, by the SM seat, by main or by agy-exp.

## 1. The lemma

**Lemma (the SM seat's). If ab - ba has rank two or less, every word in a and b has the same trace as the word read backwards.** (Over any field in which no whole number is 0.)

*Proof.* Write ab - ba = X Y^t with two columns each, and for a word v let m(v) = Y^t v X, a matrix of size two; then tr((ab - ba) v) = tr m(v). For v = p ab q the exchange of this ab for ba takes m(p) m(q) from m(v). For a matrix M of size two let M' = tr(M) - M, so that (M N)' = N' M' and M'' = M.

*Claim:* m(v read backwards) = -m(v)'. For the empty word it says that tr(ab - ba) = 0. Let it hold for all shorter words, and let D(v) = m(v backwards) + m(v)'. When an ab in v becomes ba, the first part gains m(q backwards) m(p backwards) = m(q)' m(p)' and the second loses the same; so D(v) stays. So it depends only on how many a's and b's there are in v, and is the same for v read backwards; hence D' = D, and D is a number c.

Now take a word w with one a and one b more. Each time an ab in it becomes ba, tr(w) - tr(w backwards) falls by tr D = 2 c. It is 0 for a...a b...b, and it is 0 for b a...a b...b, which is the same ring of letters. Between the two lie as many exchanges as there are a's in w, and that is one at least. So c = 0. That is the claim for v, and since tr(w) - tr(w backwards) now never changes and is 0 at one word of each kind, it is 0 for w. QED

*A second proof, for most pairs: a with n different numbers, and no row of X nothing (agy-exp's).* Take a diagonal. Then X Y^t has nothing on its diagonal, so the i-th column of Y^t is c_i (x_i2, -x_i1), and b_ij = c_j (x_i1 x_j2 - x_i2 x_j1)/(a_i - a_j). Exchange i and j, and above and below the line the sign changes. So with S = diag(c_1, ..., c_n) both S a and S b are symmetric, and S v is the transpose of S (v backwards) for every word v. *Such a pair is, but for a change of basis, a pair of symmetric matrices, and to read backwards is to transpose.* This one holds over every field. (That every pair with a commutator of rank two can be reached from such ones is not shown; the first proof needs nothing of the kind.)

*For size three it can be turned round:* tr aababb - tr bbabaa = -det(ab - ba). So there the first word that could tell does tell, or nothing does.

## 2. The theorem

**Theorem (the SM seat's; with an axis agy-exp's). On a closed odd history a state in which any word can be told from its reverse has at least |h| + 4 places, h its net number of hands.** (With an axis: for a state that keeps lengths, and matter that is the forms.)

*Proof, no axis.* Let l = a b a^-1 b^-1 be the loop round both records. An odd history turns it round, T l = l^-1 T, and T T = 1. So g' = l T has g' g' = 1 as well, and l = g' g with g = T: these two are T at the two special points. With p and p' the numbers of their minus ones, h = n - p - p'. Where both are 1, l is 1; so l - 1, and with it ab - ba = (l - 1) b a, has rank p + p' = n - h at most. (If h is negative, turn T round.) The determinant of l is 1, so p + p' is even. If it is two or less, the lemma holds. QED

*Proof, with an axis.* Now T T is not 1, but it goes with l, since T turns l into its inverse and T done twice turns it back. So the state falls into the part where T T = 1 and the rest, and l keeps both. The hand of the forms is counted on the first part alone, and there T and l T are what they were, two involutions: so l is 1 on |h| places at least, and l - 1 has rank n - |h| at most. The numbers of l other than 1 come in pairs with their inverses, and those that are -1 are even in number since the determinant is 1; so that rank is even. With fewer than |h| + 4 places it is two or less, and the lemma holds. QED

- **Three places never tell,** on any closed odd history.
- **One hand needs five places, three hands need seven, and the bound is reached for every number of hands** (agy-exp): on L P L L P L L L P, the shortest odd run that is not its own reverse, there are states in one piece with four places and no hand, five and one, six and two, that tell (floating numbers; the first two by the SM seat and by main as well); and one place with one hand can be set beside them as often as one likes.

## 3. What it says

- **The three copies are not the three places of one state of the records.** That was the simplest way in which "three is what it takes" could have been a reason, and it is shut.
- *What a state that cannot tell means* (the SM seat): the mirror of one further direction, the exchange of the five and its opposite, and the half-turn of the history, done together, are then a symmetry of the whole, whatever the lengths are. Matter and its opposite are alike.
- **The history alone does not tell either.** Nothing runs along it on this line (E16); the forms, their law and what the run does to them are real, and so is every mass made of their waves alone, however different its lengths are (B2079).
- All five histories of level five are their own reverse.
- *What is left:* two masses on three copies, with something of four places or more beside them, or a ground state that breaks the mirror by itself. Neither is on the list.
- *Could a state of the least size stand here?* (agy-exp) As the five of SU(5) itself it cannot: in one piece it leaves no force, and as four and one it has an anomaly. Beside SU(5), with no force of its own, it can: seven places for three hands. In six further dimensions with a field of forms three hands is the least, since only threes stand there (B2078, theorem 2, which has nothing on the records; for the forces that are left it does not matter what is there).

## 4. What stands against it

1. It is about states without a place in space, flat ones. A field that is not flat was not looked at.
2. That a history should be told from its reverse at all is a reading of the principle, and the author's to take or to leave.
3. With spinors in the place of forms an axis can do with fewer places (agy-exp).

## Not claimed

- Why there are three copies. Any number of nature.
