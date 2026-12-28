# Energy. Worked answers

The entry amount is $0.8\times10^{-3}$ mol. Integrating a rate over time removes the inverse time unit. A real logarithm needs a positive, dimensionless argument so the answer is independent of the unit chosen.

## ENERGY-E01 (15 points) {#energy-answer-e01}

Multiply each concentration by $V_\ell$ to get mol. The first activities are 0.0008 and 0.0002. Dividing the second by the first gives 0.25. For the three starts the energy per mole of reaction follows from $RT\ln(Q/4)$.

| Case | $Q$ | $\Delta_rG\ (\mathrm{J\,mol^{-1}})$ | Interpretation |
| --- | --- | --- | --- |
| 1 | 0.25 | -6870 | Forward tendency |
| 2 | 19.0 | 3860 | Reverse tendency |
| 3 | 4.00 | 0 | Equilibrium |

For the displayed pair $(0.200,0.800)$, $RT\ln(4/4)=0$ exactly. The saved calculation obtained $c_A$ by subtraction, giving $0.19999999999999996$. Its $5.50\times10^{-13}$ J/mol and the tiny net rate in E02 are roundoff. Doubling the written coefficients changes no molecular mechanism.

Writing the reaction twice gives $Q^2,K_{\mathrm{eq}}^2,2\Delta_rG,r/2$. One mole of reaction as written now counts twice as much material. Power $-V_\ell r\Delta_rG$ stays the same. A transformed standard energy includes specified exchanges with reservoirs. Mixing it with the chemical quotient changes what is counted.

## ENERGY-E02 (20 points) {#energy-answer-e02}

Both gross rates are positive in all three starts. Both cumulative counts increase. In the first case $\xi>0$, so $n_A=n_{A0}-\xi$ falls and $n_B=n_{B0}+\xi$ rises. In the second the inequalities reverse. At equilibrium both rates are $1.6\times10^{-5}$ mol/(m³ s) within rounding. The counters grow together, their difference $\xi$ no longer changes, and they yield no net work. The exponential changes with $\lambda$ while the equilibrium ratio depends only on $K_{\mathrm{eq}}$. A stationary ratio alone gives neither the speed of relaxation nor the gross rates.

## ENERGY-E03 (20 points) {#energy-answer-e03}

$\Delta_rG$ measures change per mole of reaction (J/mol). $G_{\mathrm{ex}}$ is what the batch could still give as nonexpansion work on a reversible path to equilibrium at fixed temperature and pressure (J). It decreases from about 2.06 to 1.98 J in 200 s. In this vessel no work is taken out. The decrease $D$ in J is dissipated, at instantaneous power $P_{\mathrm{diss}}$ in W. Power falls from about 0.000412 to 0.000394 W. The heat bath can exchange heat but neither the heat flow nor ATP production was measured. Continued equal exchanges at equilibrium cannot replenish the initial finite supply.

## ENERGY-E04 (30 points) {#energy-answer-e04}

At step one the reverse increment is $0.4118811881\,\mu\mathrm{mol}$. Subtracting it leaves $5.9405940594\,\mu\mathrm{mol}$. At step two add to each gross count separately before subtracting. The following tables show rounded results.

| Field, amount in $\mathrm{mol}$ | Step 1 | Step 2 |
| --- | --- | --- |
| $n_A$ | 0.000794 | 0.000788 |
| $n_B$ | 0.000206 | 0.000212 |
| $\Delta\Xi_+$ | 6.35e-6 | 6.31e-6 |
| $\Delta\Xi_-$ | 4.12e-7 | 4.24e-7 |
| $\Xi_+$ | 6.35e-6 | 1.27e-5 |
| $\Xi_-$ | 4.12e-7 | 8.36e-7 |
| $\xi$ | 5.94e-6 | 1.18e-5 |
| $n_A+n_B-N$ | 0 | 0 |
| $n_A-n_{A0}+\xi$ | 0 | 0 |
| $n_B-n_{B0}-\xi$ | 0 | -2.71e-20 |

Use joules for energy and watts for power.

| Field | Step 1 | Step 2 |
| --- | --- | --- |
| $G_{\mathrm{ex}}$ | 2.02 | 1.98 |
| $\Delta D_{\mathrm{state}}$ | 0.0406 | 0.0396 |
| $P_{\mathrm{diss}}$ | 0.000403 | 0.000394 |
| $W_{\mathrm{end}}$ | 0.0403 | 0.0394 |
| $g$ | 0.000269 | 0.000259 |

Subtracting endpoint power times step length from the state drop gives about 0.2694 and 0.2586 mJ, both positive. Along this step the slope of the available energy as a function of net conversion becomes less negative. Using the final slope for the whole conversion underestimates the drop. The differences of successive states telescope even with inaccurate states.

At 200 s both errors shrink when we halve the step from 100 to 50 s. One early moment flatters the calculation. With 100 s steps the absolute error in $c_B$ grows from 5.84e-5 mol/m³ at 200 s to 0.00110 mol/m³ at 10000 s, about 19-fold. Divided by 0.600 mol/m³, the largest error over all 401 times exceeds 0.005 only at 400 s steps. The largest passing step in that comparison is 200 s. The calculation used 100 s with a separate 50 s check. Comparing against an exponential that never uses the stepping rule tests timing in a way that conservation alone cannot.

Divide the largest material residual by $0.001$ mol to get about $2.71\times10^{-17}$. The last digits may differ with the order of arithmetic.

## ENERGY-E05 (15 points) {#energy-answer-e05}

With only $A$, $Q=0$. With only $B$ its denominator vanishes. Neither start gives a finite $\Delta_rG$ or power. Both have finite availability because $c_i\ln(c_i/c_{i,\mathrm{eq}})$ tends to zero for the absent form. At 100000 s all four quantities are finite for both nonempty runs. The empty system has zero amounts, rates, $G_{\mathrm{ex}}$ and $D$. Its quotient and reaction energy are undefined, and so is the power computed from them. Zero power also earns the mark if you say you took it as a limit in which both forms vanish at a fixed ratio. A missing initial interval has no energy increment.

Suppose two bottles have the same concentrations at equilibrium. Scale both rate constants in just one bottle by the same factor. The equilibrium ratio stays the same, yet relaxation and both one-way rates change by that factor. A label introduced into one form could reveal exchange while total concentrations stay constant. We would need measurements over time to compare those rates. The energy available on the way to equilibrium sets an upper bound on reversible work. In this calculation there is no coupling to ATP synthesis or any other way to store that work. Agreement with the exponential checks our calculation for the chosen law. Testing a cellular yield would require a coupled reaction and independent measurements of what the cells actually conserved.
