# How two stable modes can produce growth

Start with two quantities $x$ and $y$. Both decay at rate $g>0$. In the first mode, $y$ also feeds $x$ at rate $b>0$. In the second mode the direction reverses. Each mode has two eigenvalues equal to $-g$.

Hold the first mode for time $t$. Its solution is $e^{-gt}(x+bty,y)$. Now reverse the direction for another $t$. Writing $u=bt$, the matrix for a whole cycle is

$$
C=e^{-2gt}\begin{pmatrix}1&u\\u&1+u^2\end{pmatrix}.
$$

The inner matrix has determinant one and trace $2+u^2$. Its larger eigenvalue is $(\sqrt{1+u^2/4}+u/2)^2$. Taking the logarithm of the larger eigenvalue of $C$ and dividing by $2t$ gives the long-run growth rate

$$
r(t)=\frac{\operatorname{asinh}(bt/2)}{t}-g.
$$

For $g=1$ and $b=3$, [switching.py](switching.py) checks the formula against the matrix eigenvalue and locates the neutral dwell time near 1.622131. Rapid switching gives a limiting rate of $b/2-g$. If $b<2g$, the energy $x^2+y^2$ decreases in either mode because its derivative is at most $(-2g+b)(x^2+y^2)$. This second check works even when the switch times vary.

## An alternative with continuous exchange

Change the model so an isolated pair has one growing component at rate $a$ and a second decaying at rate $g$, with $0<a<g$. Let its matrix be $M=\left(\begin{smallmatrix}a&b\\0&-g\end{smallmatrix}\right)$. Give another pair the reversed matrix $SMS$, where $S$ swaps coordinates. Each pair receives the difference between the other pair and itself scaled by $e>0$.

Try vectors of the form $(v,Sv)$ and $(v,-Sv)$. These split the four-dimensional problem into two blocks $M-eI\pm eS$. Their common trace is $a-g-2e<0$. Their determinants are $-ag+e(g-a\mp b)$. Both blocks decay exactly when $g>a+b$ and $e>ag/(g-a-b)$. The numerical threshold from the first experiment does not apply here because the isolated systems have changed.

## What a shared limit permits

A simpler exercise from capacity-constrained control uses two requests with positive weights $w_1,w_2$. Let their upper limits be $m_1,m_2$ and the shared capacity be $C$. If both requests fit, serve both. Otherwise full use of the available capacity requires $q_1+q_2=C$ and $0\leq q_i\leq m_i$. This forces

$$
\max(0,C-m_2)\leq q_1\leq\min(C,m_1).
$$

Project the proportional target $Cw_1/(w_1+w_2)$ onto that interval and assign the remainder to the second request. For weights $(1,3)$, limits $(5,2)$ and capacity 6, the target 1.5 becomes 4. The second request gets 2. This proves feasibility for a single allocation. Long-term stability would require a model of how the requests change.
