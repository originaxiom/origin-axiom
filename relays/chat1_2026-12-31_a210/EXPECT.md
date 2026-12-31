# A210: P-1006, two of three, a first proof for one kind of endless space (expectations and the proof by hand, before any program)

*Known when written:* A209, M213, the row P-1006, B2145's new section (masked). Nobody's answer to P-1006.

**The claim.** One further direction z with the history over it, evenly curved, its size a function of z alone; our four flat, with a warp
that is a function of z; closed things of any kind may lie beside, their sizes functions of z. If nothing there weighs less than nothing along a
ray that runs along the history, and gravity in our four is of finite strength, then

- with nothing closed beside: **the space has an end at a finite distance.** So: at rest, finite, nothing below nothing: not all three;
- with closed flat directions beside: the same for every end that goes like powers.

**The proof by hand.** In the frame where our four are flat without warp: the further space is dz^2 + f^2 h (h of curving -1), U the function of
A209, D = e^-U f^3 the density of the content.
1. Ray along the history: -2/f^2 - f''/f - 2 f'^2/f^2 + U' f'/f >= 0. Where f' = 0, f'' < 0: at most one such place, a top. So towards at
   least one end f falls all the way.
2. There, with p = f' and f as the variable: d/df ln(D p / f) <= -2/(f p^2). With W = the integral of 2/(s p^2) from f up: D p / f >= c e^W.
3. The content is the integral of D df/p, at least c/2 times the integral of f^2 d(e^W). If it is finite, f^2 e^W is bounded: W <= 2 ln(1/f) + C.
4. The true length to that end is the integral of e^(-U/6) dz = of (D/p)^(1/6) f^(-1/2) p^(-5/6) df. By Hoelder it is at most
   content^(1/6) times (integral of f^(-3/5) df/p)^(5/6), and that is finite by 3 and Cauchy and Schwarz. So the end is near. QED

| | expected |
|---|---|
| G1 | the ray's condition and step 2 come out from the metric by program |
| G2 | the space of A209 (one direction without end) sits where it must: its content fails at the end where f falls |
| G3 | among all ends that go like powers, with 0 to 6 closed flat directions beside: none has finite content and no end |
| G4 | drawn at random (f, p by lot, U the least that is allowed): never finite content with infinite length |

**What it would not cover:** a history of uneven lengths, or whose size changes in more than one further direction; closed larger spaces in which
the loops are lost (there is no size as a function of z there); walls. No comparison with data. **0 of 19.**
