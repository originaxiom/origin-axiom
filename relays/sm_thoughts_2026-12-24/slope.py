"""IF_TIME_COMES_WITH_THE_SHAPE.md, section 1: the number before the slope, from B2109's own integral, and beside it the number that is in books"""
import numpy as np
t = np.linspace(-60, 60, 1200001); A = np.trapezoid(np.cosh(t / 2) ** -4., t); print("a bending goes with itself along a way for the time %.6f = 8/3" % A)
th = (np.arange(720) + .5) * np.pi / 360; h = .5 * np.cos(2 * th); print("the change of a length by a bending of size one (a = 1, b = 0): mean square %.6f = 1/8" % np.mean(h * h))
c = np.pi / 2 * A / 8; print("so a change of shape meets itself - %.6f = - pi/6 times the sum of a a + b b over the surface, that is - 2 pi/3 times Weil and Petersson's square (a a + b b = 4 |mu|^2); one over it, the number before the slope: %.6f = 3/(2 pi)" % (c, 1 / (4 * c)))
print("over the crowd's own length, pi/2 times the surface: %.6f = 4/3 of Weil and Petersson's square over the surface, as it is in books (McMullen, from memory)" % (4 * c / (np.pi / 2)))
