# What is the least costly way to obey a speed limit?

[Chapter 127, section 8](../../opposites/wiki/text/chapter-127.md#section-127-8) transfers an optimization problem from fluid flow to motion. Figure 99 supplies a feasible trapezoid after a speed limit is added. This extension from the reading notes solves the new optimization problem.

## Try it

Travel one unit in one unit of time. Start and finish at rest. Speed cannot exceed 4/3. Minimize the integral of squared acceleration. Allow absolutely continuous speed profiles with square-integrable derivative.

The uncapped parabola v(t) = 6t(1 − t) reaches 3/2. Simply clipping its peak loses distance. A trapezoid with linear ramps each lasting 1/4 restores the distance. Can you improve it by rounding the corners?

## Solution

Let m = 4/3. On 0 ≤ t ≤ a take

$$
v(t) = m\left(2\frac{t}{a}-\frac{t^2}{a^2}\right).
$$

Hold v = m until 1 − a and reflect the first arc about t = 1/2 to finish. This construction starts and ends at zero and has zero slope at both joins. Each arc covers 2ma/3, so the total distance m(1 − 2a/3) is one precisely when a = 3/8. The plateau therefore lasts 1/4.

For the first arc the derivative is (2m/a)(1 − t/a). Squaring and integrating gives 4m²/(3a). The second arc costs the same and the plateau adds zero.

| Profile | Peak | Cost | Meets the cap |
|---|---:|---:|---|
| Uncapped parabola | 3/2 | 12 | No |
| Linear ramps and plateau | 4/3 | 128/9 | Yes |
| Parabolic ramps and plateau | 4/3 | 1024/81 | Yes |

## Why no other feasible profile beats it

Write another admissible speed as v + d. Equal distances imply that d integrates to zero. On the plateau d ≤ 0, hence the integral of d over the two arcs taken together is nonnegative.

The endpoint values of d are zero, and the slope of v is continuous at both joins. Integration by parts therefore gives

$$
\int_0^1 v'd'\,dt
= \frac{2m}{a^2}\int_{\text{arcs}} d\,dt \ge 0.
$$

Expanding the square shows that the cost increases by

$$
2\int_0^1 v'd'\,dt + \int_0^1 (d')^2\,dt \ge 0.
$$

Equality forces d′ = 0 almost everywhere. Absolute continuity and the endpoint conditions give d = 0 everywhere. This proves uniqueness. Requiring nonnegative speed leaves the same optimum.

## Check the arithmetic

From the meetings directory run `python3 examples/speed_limit.py`. The [program](../examples/speed_limit.py) uses rational coefficients in local time, integrates the polynomials and their squared derivatives, and checks the endpoint and distance conditions. This computation compares the three examples. The inequality above covers all admissible alternatives.

**Extension.** For 1 < m ≤ 3/2, try a = 3(1 − 1/m)/2 and repeat the proof. What happens to the length of the plateau as m increases? Why can no continuous speed starting at zero achieve the required distance when m = 1?
