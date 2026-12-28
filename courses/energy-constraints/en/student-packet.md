---
title: "How much work is left?"
lang: en
---

## Before you read

In $10^{-3}\,\mathrm{m^3}$ of liquid a solute has concentration $0.8\,\mathrm{mol/m^3}$. Find the amount. How does a rate differ from its integral? Why would a logarithm of a dimensional concentration or of zero cause trouble? If two answers are uncertain, write the units at every step and try taking the logarithm of a ratio of two positive concentrations.

For logarithms see [D.4](https://pycckuu.github.io/the-book/appendices/d-math-without-pain.html#d-log) in Appendix D of the book, for units D.1.

## A reaction that can run both ways

Suppose you could count every conversion from $A$ to $B$ and back. Could those counts keep growing after the concentrations stopped changing? Write your prediction.

Our fictional reaction $A\rightleftharpoons B$ takes place in a well-mixed liquid. One molecule of $A$ gives one of $B$ and vice versa. Matter stays inside, heat can pass to a reservoir, and temperature and pressure are fixed. We approximate the liquid volume as constant by treating the solvent as incompressible and the solute volumes as equal. There is no device for extracting work.

Use these illustrative values. Concentrations refer to liquid volume.

$$\begin{gathered}
T=298.15\,\mathrm K,\quad p=10^5\,\mathrm{Pa},\quad V_\ell=10^{-3}\,\mathrm{m^3},\\
R=8.31446261815324\,\mathrm{J\,mol^{-1}\,K^{-1}},\\
c^\circ=1000\,\mathrm{mol/m^3},\quad C_0=c_{A0}+c_{B0}=1\,\mathrm{mol/m^3},\\
K_{\mathrm{eq}}=4,\quad k_f=8\times10^{-5}\,\mathrm{s^{-1}},\quad k_r=2\times10^{-5}\,\mathrm{s^{-1}}.
\end{gathered}$$

Treat the solution as ideal and dilute. For positive concentrations use $a_i=c_i/c^\circ$, $Q=a_B/a_A$. For the chemical reaction written $A\to B$ the energy and the rates follow different rules.[^batch]

$$\begin{gathered}
\Delta_rG^\circ=-RT\ln K_{\mathrm{eq}},\qquad \Delta_rG=RT\ln(Q/K_{\mathrm{eq}}),\\
r_+=k_fc_A,\quad r_-=k_rc_B,\quad r=r_+-r_-,\\
\dot c_B=r=-\dot c_A,\quad k_f/k_r=K_{\mathrm{eq}},\quad
\lambda=k_f+k_r=10^{-4}\,\mathrm{s^{-1}}.
\end{gathered}$$

Here $c^\circ$ cancels in $Q$ because the two species have the same standard concentration and enter one for one. It still matters for each activity. A biochemical experiment might hold pH fixed by exchanging protons with a reservoir. The prime in $\Delta_rG^{\circ\prime}$ tells you to check which exchanges have been included. For this closed reaction the power dissipated is $P_{\mathrm{diss}}=-V_\ell r\Delta_rG$.

For an independent check at any time, use the exact solution.

$$\begin{gathered}
c_{A,\mathrm{eq}}=C_0/(1+K_{\mathrm{eq}}),\quad c_{B,\mathrm{eq}}=K_{\mathrm{eq}}c_{A,\mathrm{eq}},\\
c_B(t)=c_{B,\mathrm{eq}}+(c_{B0}-c_{B,\mathrm{eq}})e^{-\lambda t},\quad c_A(t)=C_0-c_B(t).
\end{gathered}$$

[^batch]: IUBMB and IUPAC, [Recommendations on biochemical thermodynamics](https://doi.org/10.1351/pac199466081641), 1994 [@IUPACIUBMB1994]. R. Rao and M. Esposito, [“Nonequilibrium Thermodynamics of Chemical Reaction Networks”](https://doi.org/10.1103/PhysRevX.6.041064), 2016 [@RaoEsposito2016].

## ENERGY-E01. Which way? (15 points) {#energy-e01}

Use these three initial states. Concentrations are in $\mathrm{mol/m^3}$ of liquid.

| Case | $c_A$ | $c_B$ |
|---|---:|---:|
| 1 | 0.800 | 0.200 |
| 2 | 0.0500 | 0.950 |
| 3 | 0.200 | 0.800 |

Submit the activities and $Q$ for the first case. Use $Q/K_{\mathrm{eq}}$ to infer the direction in each case. Show how to convert concentrations to amounts and give units for $\Delta_rG$ per reaction as written.

Rewrite the same process as $2A\rightleftharpoons2B$. Show how $Q,K_{\mathrm{eq}}$, energy per reaction and rate of progress change. Check physical power. Does the new notation imply a second-order mechanism? Why must a transformed standard energy $\Delta_rG^{\circ\prime}$ go with its own $Q'$ and reservoir conditions?

See what doubling the reaction coefficients does to the logarithm in [D.4](https://pycckuu.github.io/the-book/appendices/d-math-without-pain.html#d-log).

## ENERGY-E02. Count the exchanges (20 points) {#energy-e02}

After E01, use the initial rates below in the same order, in $\mathrm{mol\,m^{-3}\,s^{-1}}$. The last net value retains the rounding of the calculation.

| $r_+$ | $r_-$ | $r$ |
|---:|---:|---:|
| 6.4e-5 | 4e-6 | 6e-5 |
| 4e-6 | 1.9e-5 | -1.5e-5 |
| 1.6e-5 | 1.6e-5 | -3.39e-21 |

Hand in a sign table and explanation. Compare $\Xi_\pm=V_\ell\int r_\pm dt$ with $\xi=\Xi_+-\Xi_-$. Track both inventories in forward and reverse relaxation. At equilibrium, how do both counters and their difference $\xi$ change? Can the system still do work? Use the exact solution to change $\lambda$ symbolically at fixed $K_{\mathrm{eq}}$. What could stationary concentrations alone establish?

In [D.5](https://pycckuu.github.io/the-book/appendices/d-math-without-pain.html#d-decay), find the quantity that halves in a reversible reaction.

## ENERGY-E03. A finite supply (20 points) {#energy-e03}

Take the first start and let the reaction run to equilibrium in small steps. In each step a little more $A$ turns into $B$, by $d\xi$, and the Gibbs energy falls by $-\Delta_rG\,d\xi$. Add up all the steps. The sum is $G_{\mathrm{ex}}$, what the batch still has to give before the forward and reverse rates match. No device could get more work out of it, apart from the work of expansion.

Doing the sum gives the first line below. The equilibrium concentrations follow from the initial $C_0$. If one form is absent, take its $c_i\ln(c_i/c_{i,\mathrm{eq}})$ as zero, the limit as $c_i\to0^+$.

$$\begin{aligned}
G_{\mathrm{ex}}&=RTV_\ell\sum_{i=A,B}[c_i\ln(c_i/c_{i,\mathrm{eq}})-c_i+c_{i,\mathrm{eq}}],\\
D(t)&=G_{\mathrm{ex}}(0)-G_{\mathrm{ex}}(t),\qquad P_{\mathrm{diss}}=-V_\ell r\Delta_rG.
\end{aligned}$$

Interpret these rounded values for the first start. Give meanings and units for $\Delta_rG,G_{\mathrm{ex}},D,P_{\mathrm{diss}}$. Why is $G_{\mathrm{ex}}$ an upper bound on the work, and what kind of path would reach it? How much work is actually extracted? Can $D$ or $P_{\mathrm{diss}}$ tell you the heat released or the yield of ATP? Can continued exchange sustain power? Concentrations below are in mol/m³.

| $t$ (s) | $c_A$ | $c_B$ | $G_{\mathrm{ex}}$ (J) | $P_{\mathrm{diss}}$ (W) |
|---:|---:|---:|---:|---:|
| 0 | 0.800 | 0.200 | 2.06 | 0.000412 |
| 100 | 0.794 | 0.206 | 2.02 | 0.000403 |
| 200 | 0.788 | 0.212 | 1.98 | 0.000394 |

For the difference between joules and watts, compare a quantity with its rate of change in [D.3](https://pycckuu.github.io/the-book/appendices/d-math-without-pain.html#d-cell).

## ENERGY-E04. Check two steps (30 points) {#energy-e04}

For the calculation open [energy.xlsx](../../tables/energy.xlsx), **Steps**. Keep full precision. The rounded values in E03 can even give the wrong sign for a small difference. Reconstruct the example ending at 100 s and complete the step ending at 200 s. Submit both columns and the comparison below.

For each actual step $h$, compute both amounts separately from their concentrations. The first forward increment is $V_\ell h k_f c_{A,\mathrm{new}}=6.3524752475\times10^{-6}\,\mathrm{mol}$. Use the new $B$ concentration for the reverse increment. Sum each direction from the start, then subtract to find $\xi$. Check $n_A-n_{A0}+\xi$, $n_B-n_{B0}-\xi$ and $n_A+n_B-N$ with $N=V_\ell C_0$.

Divide each material residual by the initial total amount. Compare the absolute values with $10^{-11}$.

Subtract new $G_{\mathrm{ex}}$ from old to find $\Delta D_{\mathrm{state}}$. Compare with $W_{\mathrm{end}}=hP_{\mathrm{diss,new}}$ and give the gap $g=\Delta D_{\mathrm{state}}-W_{\mathrm{end}}$. Interpret $\Delta D_{\mathrm{state}}\ge W_{\mathrm{end}}\ge0$. Allow roundoff down to $-10^{-12}RTN$ for the drop and gap. Keep the signs. Why isn't summing state drops an independent accuracy check? How does endpoint power differ from integrating over a step?

Compare with the exact solution at 200 s. Neither run needs interpolation here. The concentrations round to 0.212 mol/m³ and the energies to 1.98 J. The table gives the differences before that rounding, calculation minus reference.

| Step (s) | Error in $c_B$ (mol/m³) | Error in $G_{\mathrm{ex}}$ (J) |
|---:|---:|---:|
| 100 | -5.84e-5 | 0.000391 |
| 50 | -2.93e-5 | 0.000196 |

Which run is closer?

Now judge maximum $c_B$ errors across 401 times from 0 to 80000 s. The limit after division by $0.600\,\mathrm{mol/m^3}$ is 0.005. Explain which steps meet it, why one time is insufficient and how choosing 100 s in advance with a 50 s check differs from finding the largest passing step. What does comparison with an independent solution add to the material balance?

| $h$ (s) | $\lvert\delta c_B\rvert_{\max}$ ($\mathrm{mol/m^3}$) | $\lvert\delta c_B\rvert_{\max}/0.600$ |
|---:|---:|---:|
| 400 | 0.00438 | 0.00731 |
| 200 | 0.00219 | 0.00365 |
| 100 | 0.00110 | 0.00183 |
| 50 | 0.000551 | 0.000918 |
| 25 | 0.000276 | 0.000459 |

Check the endpoint and the step length against [D.3](https://pycckuu.github.io/the-book/appendices/d-math-without-pain.html#d-cell).

## ENERGY-E05. When one form is missing (15 points) {#energy-e05}

Use these separate coarse steps, with concentrations in $\mathrm{mol/m^3}$. Annotate $Q,\Delta_rG,P_{\mathrm{diss}},G_{\mathrm{ex}}$ at each start as zero, finite nonzero or undefined or nonfinite. Explain the first positive-time rows. For the empty vessel include both amounts and $D$. There is no interval before zero. Never insert a small concentration or turn a missing value into zero.

| $t$ (s) | $c_A$ | $c_B$ | $G_{\mathrm{ex}}$ (J) |
|---:|---:|---:|---:|
| 0 | 1 | 0 | 3.99 |
| 100000 | 0.273 | 0.727 | 0.0379 |
| 0 | 0 | 1 | 0.553 |
| 100000 | 0.182 | 0.818 | 0.00262 |
| 0 | 0 | 0 | 0 |

In 120 to 180 words critique “Equilibrium concentrations measure exchange, determine the rate scale and tell us how much energy a cell can use.” Name a tracer or exchange measurement. Distinguish testing the calculation from testing a biological claim and identify the limits of this uncoupled reaction.

Compare the logarithm with the whole product near zero in [D.4](https://pycckuu.github.io/the-book/appendices/d-math-without-pain.html#d-log).
