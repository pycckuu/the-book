---
title: "Which bottle loses half its substrate first?"
lang: en
---

## Before you read

A solute disappears from a sealed bottle. On paper, give units for the amount lost per volume per second. How would you turn concentration into amount? What sign belongs on a term that removes solute? If two answers give you trouble, label a bottle with its volume and draw its contents a second later. Try again.

Worked examples are in [D.1](https://pycckuu.github.io/the-book/appendices/d-math-without-pain.html#d-units) and D.3 of Appendix D in the book.

## One curve, three experiments

What was measured to draw the vertical axis? An enzyme experiment might follow product formation with a fixed amount of active enzyme. A growth experiment might follow biomass $X$ and ask for its fractional rate of increase $d\ln X/dt$. Both can give a curve that levels off.[^shape] Our third experiment follows dissolved substrate $S$ in a well-mixed liquid. We keep the capacity to consume substrate fixed.

Consider the enzyme experiment more closely. Free substrate binds to the enzyme with rate constant $k_1$. The complex can release the substrate unchanged ($k_{-1}$) or form product ($k_{\mathrm{cat}}$). If the concentration of the complex changes slowly enough, we can balance formation against both exits. Which two rate constants determine the binding equilibrium if no product forms?[^binding]

For growth the Monod relation is empirical. Its half-saturation concentration refers to a growth rate. Our bottle contains no information about how many cells grew.

Write $q$ for the rate of disappearance per liquid volume. In this example

$$q(S)=q_{\max}\frac{S}{K+S},\qquad \dot S=-q(S),\qquad \dot Z=q(S),\qquad Z(0)=0.$$

$Z$ counts substrate consumed per liquid volume. We have no measurements of product or biomass. The remaining and consumed amounts are $M=V_\ell S$ and $B=V_\ell Z$.

Use synthetic inputs $K=0.1\,\mathrm{mol/m^3}$, $q_{\max}=10^{-5}\,\mathrm{mol\,m^{-3}\,s^{-1}}$, $V_\ell=10^{-3}\,\mathrm{m^3}$ and a 100 s step. Start one bottle at $S_0=0.001$ and the other at $10\,\mathrm{mol/m^3}$. Only the initial concentration changes.

[^binding]: K. Srivastava et al., [*Bulletin of Mathematical Biology* 87 (2025), 73](https://doi.org/10.1007/s11538-025-01451-z). [@Srivastava2025QSSA]

[^shape]: K. A. Johnson and R. S. Goody, [“The Original Michaelis Constant”](https://doi.org/10.1021/bi201284u), 2011 [@JohnsonGoody2011]. J. Monod, [“The Growth of Bacterial Cultures”](https://doi.org/10.1146/annurev.mi.03.100149.002103), 1949 [@Monod1949].

## SK-E01. What is on the axis? (15 points) {#sk-e01}

Submit three rows for a reduced single-enzyme model, an empirical Monod growth curve and our bottle. Give the response, its units and one assumption needed to interpret each row. Why would a fitted hyperbola fail to distinguish these explanations?

Check which volume the depletion rate refers to in [D.1](https://pycckuu.github.io/the-book/appendices/d-math-without-pain.html#d-units).

## SK-E02. Where can you simplify? (20 points) {#sk-e02}

Sketch $q$ against $S$ before opening [saturation.xlsx](../../tables/saturation.xlsx), **Rate**. Mark half capacity and derive the low and high limits. Give dimensions of $K,q_{\max},V_\ell$. At $S=K$ convert the rate to mol/s.

Hand in your sketch and the ranges of $S/K$ where the linear and constant approximations each miss the instantaneous rate by at most 5% of the exact positive rate. Check against the sheet. Does that limit the error in a whole history? What else would you need before calling $K$ a binding affinity?

For each approximation divide its excess over $q(S)$ by $q(S)$. What happens to that comparison at $S=0$?

Compare the low and high concentration limits in [D.7](https://pycckuu.github.io/the-book/appendices/d-math-without-pain.html#d-separate).

## SK-E03. What stays in the bottle? (25 points) {#sk-e03}

Draw the closed inventory and derive $\dot M$, $\dot B$ and $M+B=M_0$. What exactly does this count? Predict the histories of rate and fraction remaining for both starts. Save both predictions.

Now separate variables. Until you have the times, leave D.7 and the sheets **Low**, **High** and **Events** closed. Start by collecting $(K+S)/S$ with $dS$. Obtain the relation between concentration and time. From it find the times in seconds to 50% and 1% remaining in each bottle.

Open [saturation.xlsx](../../tables/saturation.xlsx), **Low**, **High** and **Events**. Submit the drawing, derivation and a plot of $S/S_0$ against time for each start. Use separate time axes or label $t/T$ with each bottle's own $T$, your time to 1% remaining. Interpret $q/q_{\max}$ along each curve.

Compare your times with the numerical ones and identify the intervals that contain the crossings. Can $S$ reach zero in finite time for positive $K$? Does the concentrated bottle enter the 5% linear range by its own $T$?

In **Events**, columns G and H bracket the numerical crossing. The independent solution finds a concentration at a given time by solving the integrated equation directly.

For a check on your integral, see the same steps with another starting concentration in [D.7](https://pycckuu.github.io/the-book/appendices/d-math-without-pain.html#d-separate).

## SK-E04. Can the balance close at the wrong time? (25 points) {#sk-e04}

Open [saturation.xlsx](../../tables/saturation.xlsx), **Steps**, **Low**, **Events** and **Check**. To repeat the calculation if you wish, run `python3 saturation.py new-results` in the model directory with [saturation.py](../model/saturation.py) beside [pre-run-plan.json](../model/pre-run-plan.json).

Submit the first two consecutive low steps only. Reconstruct the example, then complete the next row. In step one the endpoint rate times 100 s gives $\Delta Z=9.804864072151698\times10^{-6}\,\mathrm{mol/m^3}$. Multiply by liquid volume for $\Delta B$. Sum both increments independently. Find remaining $M$ from the supplied state. Report signed $M_{\mathrm{new}}+\Delta B-M_{\mathrm{old}}$ and $M_{\mathrm{new}}+B-M_0$. Use the actual step length and a tolerance of $10^{-17}\,\mathrm{mol}$.

In **Steps**, check E5:K5 and finish E6:K6. Calculate total consumption from the increments so that the comparison with the remaining amount is independent.

Add a short comparison of 400, 200, 100, 50 and 25 s. Which checks hold at 100 s and which fail on coarser steps? Every number you need is on **Check**. Recompute one of them. For 100 s take the largest absolute difference between columns S and S ref over the 401 rows of **Low**, divide it by $S_0$ and compare with cell C7 on **Check**. Distinguish errors divided by $S_0$ from those divided by the shrinking reference. Use limits of 0.5% of $S_0$ for trajectory errors and 1% of reference time for events. When you halve the step, allow a change of 0.25% of $S_0$ in concentration and 0.5% in threshold times. On **Check**, compare I to K with the event limit. Column H and columns L to N compare a step with half that step. All these differences are fractions. Check positivity and balance separately. Leave missing comparisons blank.

Explain the last low snapshot and the numerical 1% crossing. Extra steps to find a crossing stay outside the trajectory comparison. Snapshot rates add no steps to the balance. Why might a positive, balanced solution still need a shorter step? Keep negative values visible and physical inputs fixed.

Check when to evaluate the rate for a step in [D.3](https://pycckuu.github.io/the-book/appendices/d-math-without-pain.html#d-cell).

## SK-E05. From bottle to mat (15 points) {#sk-e05}

Use your E02 limits. In about 150 words assess “A fitted depletion curve proves Monod growth, identifies the enzyme mechanism and applies to a natural mat.” Name the observable and capacity assumptions. What combination can low concentrations constrain? How much does a plateau tell you about $K$? Propose an independent measurement to distinguish explanations. Separate solving this equation correctly from testing it in a mat.

Record how long each stage took. Score each part before and after revising.

See which constants appear together at low concentration in [D.7](https://pycckuu.github.io/the-book/appendices/d-math-without-pain.html#d-separate).
