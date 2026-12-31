/-
  One sentence of ours, for all histories at once, and no library is used.

  Two records. Two moves: the second record is added to the first (add), or the two
  change places (exchange). A history is any finite row of such moves.

  THE SENTENCE. If a history keeps each sign and keeps a cube root, and the records have
  been exchanged an odd number of times, then its trace is a multiple of twelve.
-/

/-- A history: nothing yet, or a history and then an add, or a history and then an exchange. -/
inductive History where
  | nothing
  | add (before : History)
  | exchange (before : History)

/-- What the two records hold of the two with which it began, x and y:
    the first holds a * x + b * y, the second c * x + d * y. -/
structure Records where
  a : Int
  b : Int
  c : Int
  d : Int

def after : History → Records
  | .nothing => ⟨1, 0, 0, 1⟩
  | .add h => ⟨(after h).a + (after h).c, (after h).b + (after h).d, (after h).c, (after h).d⟩
  | .exchange h => ⟨(after h).c, (after h).d, (after h).a, (after h).b⟩

def exchanges : History → Nat
  | .nothing => 0
  | .add h => exchanges h
  | .exchange h => exchanges h + 1

def trace (h : History) : Int := (after h).a + (after h).d

/-- Take a root of one of order n. Give x its s-th power and y its t-th.
    The history keeps this if afterwards the first record carries what x did, and the second what y did. -/
def Keeps (h : History) (n s t : Int) : Prop :=
  n ∣ (after h).a * s + (after h).b * t - s ∧ n ∣ (after h).c * s + (after h).d * t - t

/-- There are three signs: on x alone, on y alone, and on both. -/
def KeepsEachSign (h : History) : Prop := Keeps h 2 1 0 ∧ Keeps h 2 0 1 ∧ Keeps h 2 1 1

/-- A cube root, and not the one that says nothing. -/
def KeepsACubeRoot (h : History) : Prop := ∃ s t : Int, ¬ (3 ∣ s ∧ 3 ∣ t) ∧ Keeps h 3 s t

def OddlyExchanged (h : History) : Prop := exchanges h % 2 = 1

/-- The count of the remainder is always one, with a minus after an odd number of exchanges. -/
theorem count (h : History) :
    (exchanges h % 2 = 0 → (after h).a * (after h).d - (after h).b * (after h).c = 1) ∧
    (exchanges h % 2 = 1 → (after h).a * (after h).d - (after h).b * (after h).c = -1) := by
  induction h with
  | nothing => simp [after, exchanges]
  | add h ih =>
    simp only [after, exchanges]
    exact ⟨fun e => by have := ih.1 e; grind, fun e => by have := ih.2 e; grind⟩
  | exchange h ih =>
    simp only [after, exchanges]
    exact ⟨fun e => by have := ih.2 (by omega); grind, fun e => by have := ih.1 (by omega); grind⟩

/-- Each sign kept, and an odd number of exchanges: a multiple of four. -/
theorem four (h : History) (signs : KeepsEachSign h) (odd : OddlyExchanged h) : 4 ∣ trace h := by
  have one := (count h).2 odd
  obtain ⟨⟨h1, h2⟩, ⟨h3, h4⟩, _⟩ := signs
  obtain ⟨p, hp⟩ : ∃ p, (after h).a = 2 * p + 1 := ⟨((after h).a - 1) / 2, by omega⟩
  obtain ⟨q, hq⟩ : ∃ q, (after h).b = 2 * q := ⟨(after h).b / 2, by omega⟩
  obtain ⟨r, hr⟩ : ∃ r, (after h).c = 2 * r := ⟨(after h).c / 2, by omega⟩
  obtain ⟨s, hs⟩ : ∃ s, (after h).d = 2 * s + 1 := ⟨((after h).d - 1) / 2, by omega⟩
  refine ⟨q * r - p * s, ?_⟩
  unfold trace
  rw [hp, hq, hr, hs] at one
  rw [hp, hs]
  grind

theorem three_goes_through (m s : Int) (hs : ¬ 3 ∣ s) (h : 3 ∣ m * s) : 3 ∣ m := by
  have hm : m % 3 = 0 ∨ m % 3 = 1 ∨ m % 3 = 2 := by omega
  have hs' : s % 3 = 1 ∨ s % 3 = 2 := by omega
  have := Int.mul_emod m s 3
  rcases hm with hm | hm | hm <;> rcases hs' with hs' | hs' <;> simp [hm, hs'] at this <;> omega

/-- A cube root kept, and an odd number of exchanges: a multiple of three. -/
theorem three (h : History) (cube : KeepsACubeRoot h) (odd : OddlyExchanged h) : 3 ∣ trace h := by
  have one := (count h).2 odd
  obtain ⟨s, t, hst, ⟨k, hk⟩, ⟨l, hl⟩⟩ := cube
  have hs : 3 ∣ trace h * s := ⟨(after h).b * l - ((after h).d - 1) * k, by unfold trace; grind⟩
  have ht : 3 ∣ trace h * t := ⟨(after h).c * k - ((after h).a - 1) * l, by unfold trace; grind⟩
  by_cases h3 : 3 ∣ s
  · exact three_goes_through _ _ (fun h4 => hst ⟨h3, h4⟩) ht
  · exact three_goes_through _ _ h3 hs

/-- THE SENTENCE. -/
theorem twelve (h : History) (signs : KeepsEachSign h) (cube : KeepsACubeRoot h)
    (odd : OddlyExchanged h) : 12 ∣ trace h := by
  have := four h signs odd
  have := three h cube odd
  omega

/- Now the other side: that it cannot be said stronger, and that nothing in it is idle. -/

def adds : Nat → History → History
  | 0, h => h
  | n + 1, h => .add (adds n h)

/-- A row is so many adds and then an exchange; a run is written by its rows. -/
def rows (l : List Nat) : History := l.foldl (fun h n => .exchange (adds n h)) .nothing

/-- The ring, rows 3, 3, 3, is such a history, and its trace is 36. -/
theorem the_ring : KeepsEachSign (rows [3, 3, 3]) ∧ KeepsACubeRoot (rows [3, 3, 3]) ∧
    OddlyExchanged (rows [3, 3, 3]) ∧ trace (rows [3, 3, 3]) = 36 :=
  ⟨by unfold KeepsEachSign Keeps; decide, ⟨1, 1, by decide, by unfold Keeps; decide⟩,
   by unfold OddlyExchanged; decide, by decide⟩

/-- Twelve is the most that can be said: rows 1, 1, 5 have the trace 12 itself. -/
theorem not_more : KeepsEachSign (rows [1, 1, 5]) ∧ KeepsACubeRoot (rows [1, 1, 5]) ∧
    OddlyExchanged (rows [1, 1, 5]) ∧ trace (rows [1, 1, 5]) = 12 :=
  ⟨by unfold KeepsEachSign Keeps; decide, ⟨1, 0, by decide, by unfold Keeps; decide⟩,
   by unfold OddlyExchanged; decide, by decide⟩

/-- Without the cube root it is false: rows 1, 1, 1, trace 4. -/
theorem the_cube_root_is_needed : KeepsEachSign (rows [1, 1, 1]) ∧
    OddlyExchanged (rows [1, 1, 1]) ∧ ¬ 12 ∣ trace (rows [1, 1, 1]) :=
  ⟨by unfold KeepsEachSign Keeps; decide, by unfold OddlyExchanged; decide, by decide⟩

/-- Without the signs it is false: one row of 3, trace 3. -/
theorem the_signs_are_needed : KeepsACubeRoot (rows [3]) ∧
    OddlyExchanged (rows [3]) ∧ ¬ 12 ∣ trace (rows [3]) :=
  ⟨⟨1, 1, by decide, by unfold Keeps; decide⟩, by unfold OddlyExchanged; decide, by decide⟩

/-- Without the odd number it is false: the ring gone round twice, trace 1298. -/
theorem the_odd_number_is_needed : KeepsEachSign (rows [3, 3, 3, 3, 3, 3]) ∧
    KeepsACubeRoot (rows [3, 3, 3, 3, 3, 3]) ∧ ¬ 12 ∣ trace (rows [3, 3, 3, 3, 3, 3]) :=
  ⟨by unfold KeepsEachSign Keeps; decide, ⟨1, 1, by decide, by unfold Keeps; decide⟩, by decide⟩

/- Added afterwards. Who keeps two of the three signs keeps the third as well. So a history
   keeps three, one or none, and never just two. -/
theorem never_just_two (h : History) :
    (Keeps h 2 1 0 → Keeps h 2 0 1 → Keeps h 2 1 1) ∧
    (Keeps h 2 1 0 → Keeps h 2 1 1 → Keeps h 2 0 1) ∧
    (Keeps h 2 0 1 → Keeps h 2 1 1 → Keeps h 2 1 0) := by
  unfold Keeps
  refine ⟨?_, ?_, ?_⟩ <;> rintro ⟨_, _⟩ ⟨_, _⟩ <;> constructor <;> omega

#print axioms twelve
#print axioms not_more
#print axioms never_just_two
