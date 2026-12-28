# How deep does oxygen go?

## Before you read

Water touches mud. Oxygen is scarce a few millimeters down. Which way does oxygen move? Try four checks on paper. They carry no points.

1. Express $200\,\mu\mathrm{mol/L}$ in $\mathrm{mol/m^3}$.
2. Depth $x$ increases downwards. Find the slope from $C=0.20$ at the surface to $0.10\,\mathrm{mol/m^3}$ at $0.002\,\mathrm m$.
3. Draw arrows at both faces of a thin horizontal slice if concentration keeps falling with depth.
4. A cubic meter of sediment contains $0.8\,\mathrm{m^3}$ of water. At $C=0.20\,\mathrm{mol/m^3}$ of water, how much oxygen is there per cubic meter of sediment?

Stuck twice? Draw the water inside the box. Mark a liter, then the whole water volume. Redo the conversion and the arrows before E02.

Worked examples are in [D.1](https://pycckuu.github.io/the-book/appendices/d-math-without-pain.html#d-units) and the next two sections of Appendix D in the book.

## Oxygen in the pores

At first there is no oxygen inside our layer. At time zero we expose its top to water at concentration $C_0$. We hold that value there. At the bottom $x=L$ the slope is zero. How will the profile change as oxygen enters the layer? Sketch the curves at 10000, 100000 and 1000000 s. Keep the sketch for E03.

Only diffusion moves oxygen here. Flux $F$ is positive downwards per unit sediment area. Water occupies fraction $\phi$. Its oxygen demand per unit water volume is $q=kC$. Per unit sediment volume the signed source is $R=-\phi q$. We lump all sinks together. The model cannot tell respiration from chemical oxidation.

Here are two ways to write the balance. Recover both from your drawing in E02. The second takes $\phi>0$, $D_s$ and $k$ constant. $D_s$ includes the effect of winding paths through pores.

**O2-Q01**

$$\partial_t(\phi C)=-\partial_x F-\phi kC,\qquad F=-\phi D_s\partial_x C.$$

**O2-Q02**

$$\partial_t C=D_s\partial_{xx} C-kC.$$

When the profile stops changing and $k>0$, use the solution for the actual layer.

**O2-Q03**

$$C_{ss}(x)=C_0\frac{\cosh((L-x)/\ell)}{\cosh(L/\ell)},\qquad \ell=\sqrt{D_s/k}.$$

Could a simple exponential $e^{-x/\ell}$ work here? Check its slope at the bottom. For the numerator of the closed-layer solution, set $y=(L-x)/\ell$ and write $\cosh y=(e^y+e^{-y})/2$. For the derivative, start with the first exponential. Its inner argument has slope $-1/\ell$. What happens to the second?

All model inputs are illustrative. Use $L=0.03\,\mathrm m$, $D_s=10^{-9}\,\mathrm{m^2/s}$, $k=10^{-5}\,\mathrm{s^{-1}}$, $\phi=0.8$ and $C_0=0.2\,\mathrm{mol/m^3}$ of water. Start with 80 cells and steps of 1000 s.

## O2-E01. What can a sketch tell you? (10 points) {#o2-e01}

Sketch relative oxygen $f(z)=\exp(-z/1.4)$ with depth $z$ in cm. Tabulate $f$ at 0, 1.4 and 2.8 cm. Label the downward axis. In the Chapter 8 sketch the depth axis has no units. Sulfate and methane each follow a separate illustrative curve on a relative scale.

Submit the table and sketch. Mark the direction of diffusive flux. Under steady diffusion alone, what could changing slope tell you about the sink? What would remain unknown? Caption the Chapter 8 sketch in two sentences. How were its curves drawn, and what does their crossing mean? Name two measurements needed for a field balance. Leave field rates uncalculated.

Use the two arrows in [D.2](https://pycckuu.github.io/the-book/appendices/d-math-without-pain.html#d-slope) to check your flux direction.

## O2-E02. Where does porosity belong? (15 points) {#o2-e02}

Use the balance above. Hand in a drawing and derivation. Take unit area from $x$ to $x+dx$. Mark storage, both fluxes and consumption. Divide your balance by $dx$ and take the limit. Give units and volume or area basis for $C,\phi C,F,q,R$. Explain both signs and the three initial and boundary conditions in words.

Show where $\phi$ cancels and name two reported quantities that still need it. Differentiate O2-Q03 and check the steady equation and both ends. What happens as $k$ tends to zero? What would you change by setting $C(L)=0$?

For the floor condition, follow both derivatives in [D.6](https://pycckuu.github.io/the-book/appendices/d-math-without-pain.html#d-floor).

## O2-E03. Does the calculation work? (20 points) {#o2-e03}

Open [oxygen.xlsx](../../tables/oxygen.xlsx), sheets **Profile**, **Grid**, **Time** and **Start**. They hold a finished calculation. With the inputs listed above E01 you need nothing else. The model ran in Python 3.9.6, with `D` for $D_s$.

Submit the inputs, their origin, a plot and three checks. Say whose run you used.

If you want to repeat the run, use [oxygen_model.py](model/oxygen_model.py) and `python3 oxygen_model.py --out my-run > run.txt`. Compare `my-run/profiles.csv` with the sheet and hand in the command and version. Leave run.txt closed until E05.

1. Plot all three startup profiles against the steady solution at the same cell centers. Give each maximum absolute difference and divide it by $C_0$. The scheme balances each cell using end-of-step rates and half a cell to the top face.
2. Compare two error sequences. **Grid** solves directly for steady state at 20, 40, 80 and 160 cells. **Time** keeps 100 cells and halves the step. It starts them at their discrete steady state plus $0.02\sin(\pi x/(2L))$ and stops after 20000 s. Column B compares two answers on the same cells. Column C uses a reference solution that never divides the mud into cells. Report errors and orders $\log_2(e_{\mathrm{coarse}}/e_{\mathrm{fine}})$ from **Grid** and from column B. Check $1.8<p<2.2$ for space and $0.95<p<1.05$ for time. Now follow B and C down the sheet. Which column still includes the error from dividing the mud up? What else goes into the startup differences you found in the first check?
3. Integrate $\phi k C_{ss}$ over depth and compare with $F(0)-F(L)$. During startup storage changes too. On **Start**, $M$ is storage, $I$ cumulative input, $B$ cumulative consumption and $\varepsilon$ the imbalance. Is its size below $10^{-17}\,\mathrm{mol\,m^{-2}\,s^{-1}}$ per step and $10^{-13}\,\mathrm{mol\,m^{-2}}$ in total? Check $0\le C\le C_0+10^{-14}\,\mathrm{mol/m^3}$. With $k=0$ the steady check at 20 cells found every value within $10^{-12}$ of $C_0$. What errors could these tests catch? What do stability and these checks leave untested in the field?

Compare the three curves with your sketch. Which part of the layer fills last?

Add the cell balances as in [D.3](https://pycckuu.github.io/the-book/appendices/d-math-without-pain.html#d-cell) and see which fluxes remain.

## O2-E04. Does the bottom matter? (15 points) {#o2-e04}

Use O2-Q03. Predict how each change below affects $\ell$, $C(L)/C_0$ and $F(0)$ before opening [oxygen.xlsx](../../tables/oxygen.xlsx), **Depth**. Rebuild the baseline row and fill the other six. Hand in predictions and results side by side. Holding $D_s$ fixed while varying $\phi$ isolates one effect. In real mud the paths through the pores might change too.

First double $k$, double $D_s$, double $C_0$, then set $\phi=0.6$ with $D_s$ fixed. Return to baseline before each change. Include baseline, $\ell$, $C(L)/C_0$, the direction of each change and $F(0)$ in both $\mathrm{mol\,m^{-2}\,s^{-1}}$ and $\mathrm{mmol\,m^{-2}\,d^{-1}}$.

Now change only $L$ to 0.01 m, then to 0.06 m. Compare $C$ at the same depth of 0.01 m and the surface flux with baseline. Explain the effect of bringing the closed bottom closer.

In every case look for the first $C/C_0=0.05$. Test the bottom value before narrowing the interval by halves. Report your method and any missing crossings. Would a detector with a fixed concentration limit respond the same way to changing $C_0$? Distinguish either limit from zero.

For the surface flux use $F(0)=\phi C_0\sqrt{D_s k}\tanh(L/\ell)$. In **Depth** keep $L$ in m. Enter $\ell$ and the 5% depth in mm, and $C$ at 10 mm in mol/m³ of water. Write “none” for a missing crossing.

Check the fraction at the floor in [D.6](https://pycckuu.github.io/the-book/appendices/d-math-without-pain.html#d-floor) before looking for a depth.

## O2-E05. Can one profile give two coefficients? (20 points) {#o2-e05}

Open [oxygen.xlsx](../../tables/oxygen.xlsx), **Fit**. Plot the ten synthetic concentrations. They come from O2-Q03 at 0.003 m intervals through 0.030 m with $\alpha=k/D_s=10000\,\mathrm{m^{-2}}$, baseline $C_0,L$ and independent Gaussian errors of standard deviation $0.002\,\mathrm{mol/m^3}$ (seed 20261010). Explain the scatter.

Hold $C_0,L$ fixed. Use $\ell=1/\sqrt{\alpha}$. Vary the trial value in B3 between $100$ and $10^6\,\mathrm{m^{-2}}$. Start with powers of ten, then subdivide around the smallest sum of squared concentration differences. If you ran the model in E03, its fit is in run.txt. Submit the formula for the sum, your estimate, all signed residuals (model minus data) and the sums at the estimate and true value. Add the estimate’s error, or shift the data and refit. Which uncertainties did you include? If using the program's 200 simulated refits, state what the percentile interval assumes. Search spacing alone gives no confidence interval.

Double both $D_s$ and $k$. Show what happens to normalized steady profiles, physical flux and timing. Propose an independent measurement to separate the two parameters. Explain how porosity, surface concentration, geometry and a boundary layer might affect that test.

In **Fit**, copy D5:F5 through row 14. Sum F5:F14 for each trial, keeping a record of the trial value and sum before changing B3.

Compare sums of squared residuals for trial values as in [D.8](https://pycckuu.github.io/the-book/appendices/d-math-without-pain.html#d-compare).

## O2-E06. What if the surface is rough? (15 points) {#o2-e06}

Use the abstract summary here. At a Danish coastal site, researchers mapped the sediment surface and diffusive boundary layer with microelectrodes. Their three-dimensional estimate of diffusive flux was about 2.5 times the simple one-dimensional estimate.[^surface]

Hand in a critique. Which assumption is at risk? Could you multiply all estimates by 2.5? Design a local observation and give outcomes that would justify keeping or changing the geometry. How could a boundary layer upset fixed $C_0$? Propose a simple test.

Assess this claim. “Our code matches the analytical solution and fits the synthetic profile, so aerobic respiration explains the oxygen loss here.” Separate checking the code, fitting, testing a field prediction and identifying the sink. Name a field measurement to reserve from fitting and the prediction you would compare with it.

[^surface]: J. K. Gundersen and B. B. Jørgensen, [*Nature* 345 (1990), 604-607, abstract](https://doi.org/10.1038/345604a0). [@GundersenJorgensen1990]

## O2-E07. The supply falls (5 points) {#o2-e07}

Use your own results from E01 to E06. Write the memo before opening any worked answers. At $t^*$ the surface concentration halves. All other inputs stay fixed. In at most 150 words predict the eventual profile and upper flux relative to the old steady state. What can you say before then? Compare the 5% depth with an absolute threshold. Give one observation that would overturn an assumption. Separate exact consequences of the equation from expectations in real mud.

Compare the two ways of specifying a threshold in [D.6](https://pycckuu.github.io/the-book/appendices/d-math-without-pain.html#d-floor).

After your memo you can try the optional station comparison. It carries no points.
