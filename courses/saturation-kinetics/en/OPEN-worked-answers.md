# Saturation. Worked answers

The entry check gives mol/(m³ s), $M=V_\ell S$ and a negative source $-q$.

## SK-E01 (15 points) {#sk-answer-e01}

With fixed active enzyme and an approximately stationary complex, product formation can be measured in mol/(m³ s). A Monod curve gives fractional biomass growth per second under the chosen growth conditions. The bottle gives disappearance in mol/(m³ s) at fixed capacity. A shape alone cannot identify what was measured.

## SK-E02 (20 points) {#sk-answer-e02}

$K$ is a concentration, $q_{\max}$ a concentration per time and $V_\ell$ a volume. At $S=K$ the rate is $5\times10^{-6}$ mol/(m³ s), or $5\times10^{-9}$ mol/s. For $S>0$, divide $q_{\max}S/K$ and $q_{\max}$ by the exact rate and subtract one. The relative excesses are $S/K$ and $K/S$. Thus the linear limit works up to $S/K=0.05$, the constant limit from 20. A bottle that starts at $S/K\le 0.05$ stays in the linear range, and a history calculated with the linear rate keeps within 5% of the exact one. The concentrated bottle leaves the constant range at $S/K=20$. By then the concentration calculated with the constant rate is already about 8% too low, since $\ln(5)/20\approx0.08$. Under the enzyme approximation $K_m=(k_{-1}+k_{\mathrm{cat}})/k_1$ includes turnover whereas the dissociation constant is $k_{-1}/k_1$.[^enzyme]

Even slow turnover gives only an approximation to $K_d$ when $k_{\mathrm{cat}}\ll k_{-1}$. In the bottle the relative error at $S=0$ is undefined because the rate vanishes.

[^enzyme]: K. Srivastava et al., [*Bulletin of Mathematical Biology* 87 (2025), 73](https://doi.org/10.1007/s11538-025-01451-z). [@Srivastava2025QSSA]

## SK-E03 (25 points) {#sk-answer-e03}

Since $\dot M=-V_\ell q=-\dot B$, the sum stays at $M_0$, respectively $10^{-6}$ and $10^{-2}$ mol of substrate equivalents. No yield follows. Integrating from $S$ to $S_0$ gives the time to fraction $f=S/S_0$.

$$q_{\max}t=\int_S^{S_0}(1+K/s)\,ds=S_0(1-f)+K\ln(1/f).$$

The logarithm grows without bound as $f$ approaches zero. The dilute bottle stays in the linear range. The concentrated one starts at $100K$ and reaches $K$ when 1% remains, still twenty times too much for the linear range. Its absolute initial rate is higher but it takes longer to halve. Compare the times in seconds.

| Case | Fraction remaining | Analytical time | Numerical time |
| --- | --- | ---: | ---: |
| low | $0.5$ | $6981.471806$ | $7015.891276$ |
| low | $0.1$ | $23115.850930$ | $23230.450403$ |
| low | $0.01$ | $46150.701860$ | $46380.068748$ |
| high | $0.5$ | $506931.471806$ | $506931.964486$ |
| high | $0.1$ | $923025.850930$ | $923030.120451$ |
| high | $0.01$ | $1036051.701860$ | $1036085.873868$ |

In the numerical solution the dilute bottle reaches half its initial concentration between 7000 and 7100 s, just after the predicted 6981 s. The concentrated bottle does so between 506900 and 507000 s. For 1% the dilute bottle crosses between 46350.702 and 46450.702 s. The interval for the concentrated bottle is 1036051.702 to 1036151.702 s. Both 1% crossings come after the analytical end of the plot.

## SK-E04 (25 points) {#sk-answer-e04}

Use the endpoint $q$ because the update solves $S_{n+1}+hq(S_{n+1})=S_n$. Keep adding $V_\ell hq$ even when the remaining amount is available independently.

| Quantity | Step 1 | Step 2 |
| --- | ---: | ---: |
| $\Delta Z$ ($10^{-6}$ mol/m³) | 9.804864072151698 | 9.709653089408767 |
| $\Delta B$ ($10^{-9}$ mol) | 9.804864072151698 | 9.709653089408767 |
| Cumulative $B$ ($10^{-8}$ mol) | 0.9804864072151698 | 1.9514517161560465 |
| Remaining $M$ ($10^{-7}$ mol) | 9.90195135927848 | 9.804854828384392 |

The step residuals are $-2.117582368135751\times10^{-22}$ mol and zero. The cumulative residual stays at the first value, within tolerance. The table compares errors relative to $S_0$. The last column gives the results for timing and for halving the step, in that order.

| Step ($\mathrm{s}$) | Snapshot error (% of $S_0$) | Curve | Time / step |
| --- | ---: | --- | --- |
| $400.0$ | $0.723460$ | No | No / No |
| $200.0$ | $0.362901$ | Yes | Yes / Yes |
| $100.0$ | $0.181822$ | Yes | Yes / Yes |
| $50.0$ | $0.090969$ | Yes | Yes / Yes |
| $25.0$ | $0.045509$ | Yes | Yes /  |

At 400 s the state stays positive and the balance closes, but concentration, event times and refinement miss their targets. At 100 s the half-step concentration difference is 0.090951% against 0.25% and the largest fractional time error is 0.496995% against 1%. There is no finer comparison for 25 s. On **Low** the largest difference is $1.8182\times10^{-6}$ mol/m³ in row 93. Divided by $S_0$ it gives 0.0018182, the value in C7 on **Check**.

At 46150.701860 s the reference is nearly $10^{-5}$ mol/m³ and the calculation gives $1.023072369985967\times10^{-5}$. The rate at the end of a step is the lowest within it, so the calculation runs late. The difference is about 2.307237% of the small final value. Column D on **Check** counts only references of at least 1% of $S_0$. Rounding puts the last one just below, so D shows the largest error left, 0.023059 at 46100 s. The extra steps locate the crossing beyond the plot. Interpolated points on the plot add no consumption to the balance.

## SK-E05 (15 points) {#sk-answer-e05}

Here we follow the disappearance of dissolved substrate and assume fixed capacity. We never counted cells or measured active enzyme. At low concentrations the slope mainly constrains $q_{\max}/K$. A change in one factor can compensate for a change in the other. On the plateau the rate hardly responds to $K$. A good fit across both regimes might constrain both numbers, yet tell us little about growth. I would measure biomass independently as the substrate falls and compare its fractional growth with substrate uptake. If biomass changes substantially, I would check whether the capacity per liquid volume really stayed constant. A natural mat adds another question. Did the organisms experience the concentration measured in the overlying water? A depth profile could test that assumption. Agreement with the integrated equation checks the calculation alone.
