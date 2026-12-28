# Oxygen. Worked answers

The entry check gives $0.200\,\mathrm{mol/m^3}$ of water, $-50\,\mathrm{mol/m^4}$, arrows down at both faces and $0.16\,\mathrm{mol/m^3}$ of sediment. One cubic meter holds 1000 liters. Only 800 liters here contain dissolved oxygen.

## O2-E01 (10 points) {#o2-answer-e01}

At 0, 1.4 and 2.8 cm down the vertical axis the values are $1,e^{-1},e^{-2}$, about 1, 0.368 and 0.135. The negative slope gives downward flux. At fixed diffusivity and porosity a curve turning towards the vertical means less leaves each slice than enters. At steady state a sink accounts for the difference. Its identity is still open. Measure absolute oxygen versus depth and effective diffusivity, and determine porosity to express the flux per sediment area.

One caption would read “Separate functions give the three relative profiles. The crossing of sulfate and methane belongs to this sketch and has no measured depth.”

## O2-E02 (15 points) {#o2-answer-e02}

Storage changes by inflow minus outflow and consumption.

$$\partial_t(\phi C\,dx)=F(x)-F(x+dx)-\phi kC\,dx.$$

Divide by $dx$ and shrink the slice to get O2-Q01. $C$ and $\phi C$ are mol/m³ of water and sediment respectively. $q$ and $R$ have the corresponding units per second, with $R<0$ for consumption. $F$ is mol/(m² s) of sediment area, positive for a falling profile. Substitute the flux into O2-Q01 and divide every term by the constant $\phi$ to get O2-Q02. Storage and flux still need $\phi$.

With $a=L/\ell$ the derivatives are

$$C_x=-\frac{C_0}{\ell}\frac{\sinh((L-x)/\ell)}{\cosh a},\quad C_{xx}=\frac{C}{\ell^2}.$$

Since $D_s/\ell^2=k$, diffusion balances reaction. The top stays at $C_0$ and the derivative vanishes at the bottom. The initially empty interior fills from above. As $k\to0$, both hyperbolic cosines tend to one. Imposing zero bottom concentration instead would allow export.

## O2-E03 (20 points) {#o2-answer-e03}

Compare **Grid**, **Time** and **Profile** in that order. The first table halves cell width, the second halves the step and the third waits longer after startup. Each $p$ here compares its row with the row below. In the sheets it stands beside the finer of the two.

| $N$ | max $\Delta C$ (mol/m³) | $\Delta C/C_0$ | $p$ |
|---:|---:|---:|---:|
| 20 | 0.0005065490592 | 0.002532745296 | 1.922799 |
| 40 | 0.0001335984115 | 0.0006679920576 | 1.962616 |
| 80 | 3.427638673e-05 | 0.0001713819337 | 1.981614 |
| 160 | 8.678999273e-06 | 4.339499637e-05 |  |

| $h$ (s) | max $\Delta C$ (mol/m³) | $p$ |
|---:|---:|---:|
| 1000 | 2.497275664e-05 | 0.994499 |
| 500 | 1.253407739e-05 | 0.997239 |
| 250 | 6.279042141e-06 | 0.998617 |
| 125 | 3.142531848e-06 |  |

| $t$ (s) | max $\Delta C$ (mol/m³) | $\Delta C/C_0$ |
|---:|---:|---:|
| 10000 | 0.07864734208 | 0.3932367104 |
| 100000 | 0.01351627898 | 0.06758139489 |
| 1000000 | 3.427809325e-05 | 0.0001713904663 |

Both orders lie inside the requested ranges. In column C the error levels off near $2.20\times10^{-5}$ mol/m³. A shorter step cannot remove the error of dividing the mud into 100 cells. The startup differences also include real filling time.

Integrating O2-Q03 gives

$$\begin{gathered}M_{ss}=\phi C_0\ell\tanh a,\\ kM_{ss}=F(0)-F(L)=1.59208761\times10^{-8}\,\mathrm{mol\,m^{-2}\,s^{-1}}.\end{gathered}$$

At startup the excess of input over consumption accumulates. The longest run gives maximum instantaneous and final cumulative residuals of $2.9977\times10^{-21}$ mol/(m² s) and $3.8164\times10^{-16}$ mol/m². Both pass. Values stay between zero and $C_0$. With no sink the steady solution is uniform. A leaky bottom or reversed sign could fail these checks. A stable calculation could still use the wrong sink.

The grid test solves a steady problem directly. It has no final time. Only the time test needs the same elapsed time for every step size. The first cell center lies below the surface, and the deepest cells fill last.

## O2-E04 (15 points) {#o2-answer-e04}

Use the finite layer. Lengths below are in mm except the input $L$ in m. Concentrations at 10 mm are in mol/m³ of water. Empty depth cells mean the profile never falls to 5%.

| Case | $\ell$ | $C(L)/C_0$ | C(10 mm) |
|---|---:|---:|---:|
| Baseline | 10.000000 | 0.099327927 | 0.074738220 |
| $2k$ | 7.071068 | 0.028733259 | 0.048783139 |
| $2D_s$ | 14.142136 | 0.236350243 | 0.102962842 |
| $2C_0$ | 10.000000 | 0.099327927 | 0.149476440 |
| $\phi=0.6$ | 10.000000 | 0.099327927 | 0.074738220 |
| $L=0.01$ | 10.000000 | 0.648054274 | 0.129610855 |
| $2L$ | 10.000000 | 0.004957474 | 0.073578776 |

| Case | F(0) (mol/(m² s)) | F(0) (mmol/(m² d)) | 5% depth |
|---|---:|---:|---:|
| Baseline | 1.59208761e-08 | 1.375563691 |  |
| $2k$ | 2.26180745e-08 | 1.954201634 | 21.854707 |
| $2D_s$ | 2.19863354e-08 | 1.899619378 |  |
| $2C_0$ | 3.18417521e-08 | 2.751127383 |  |
| $\phi=0.6$ | 1.1940657e-08 | 1.031672769 |  |
| $L=0.01$ | 1.21855065e-08 | 1.052827761 |  |
| $2L$ | 1.59998034e-08 | 1.382383013 | 29.981929 |

The minimum ratio is $1/\cosh a$. Only when it is at most 0.05 can we write

$$x_{0.05}=L-\ell\operatorname{acosh}(0.05\cosh a).$$

A shallower closed layer consumes less and its concentration drops less per centimeter. Doubling supply leaves the relative crossing unchanged but a fixed sensor limit is now a smaller fraction of $C_0$. Positive $C_0$ gives no exact zero at finite depth.

At baseline the bottom still has 9.93% of the surface concentration. There is no 5% depth to report.

## O2-E05 (20 points) {#o2-answer-e05}

Minimizing $\sum_j(C_{ss}(x_j)-C_j)^2$ gives $9671.840685391\,\mathrm{m^{-2}}$, a recovery error of $-3.281593\%$. The sum falls from $3.891443004\times10^{-5}$ at 10000 to $2.603122386\times10^{-5}\,\mathrm{mol^2/m^6}$. The residuals change sign.

| x (mm) | Fitted C (mol/m³) | Residual (mol/m³) |
|---:|---:|---:|
| 3 | 0.149227746 | 0.002497491 |
| 6 | 0.111539754 | -0.001233663 |
| 9 | 0.083631549 | -0.002340772 |
| 12 | 0.063056144 | 0.000335590 |
| 15 | 0.048009491 | 0.001368094 |
| 18 | 0.037172301 | -0.000821563 |
| 21 | 0.029594372 | 0.002870078 |
| 24 | 0.024611273 | -0.001139776 |
| 27 | 0.021786085 | 0.000097629 |
| 30 | 0.020871098 | -0.000766412 |

The 95% interval from 200 refits, $[9372.17710, 10033.39587]\,\mathrm{m^{-2}}$, assumes this model, independent Gaussian scatter and known $C_0,L,\sigma$. Doubling both coefficients preserves $\ell$, doubles flux and halves both characteristic times. An independent tracer experiment could constrain $D_s$ and hence $k=\alpha D_s$. Check pore volume, geometry, surface oxygen and resistance of the water layer before transferring that estimate.

## O2-E06 (15 points) {#o2-answer-e06}

A single vertical line misses lateral gradients over rough sediment. Map the surface and measure nearby profiles. Similar gradients normal to a nearly flat surface support one dimension. Systematic lateral differences call for a new geometry. The factor 2.5 belongs to that site. Compare water above the boundary layer with the interface as flow varies. A changing drop would challenge fixed surface concentration.

Agreement with the formula checks the program. Synthetic fitting tests recovery under known assumptions. Reserve a field core and predict its flux without refitting. Even agreement there would need independent donor or product measurements to identify respiration.

## O2-E07 (5 points) {#o2-answer-e07}

The new steady profile and flux are exactly half as large by linearity. The old profile persists inside at first. If the profile was steady before the drop, the pores just below still hold more oxygen than the new surface value, so the surface flux reverses at once. With these inputs it points up for about 2.7 h. A run with 80 cells and 1000 s steps places the turn between 10000 and 11000 s. At the new steady state each depth retains the same fraction of the surface value. The baseline minimum is 9.93%, so there is no 5% crossing in either steady state. A positive fixed threshold may move up or exceed the new surface value. If the measured interface fails to follow the imposed change, the boundary assumption needs testing.

Next, follow a pulse in flowing water, then study saturation and energy. The station comparison is optional.
