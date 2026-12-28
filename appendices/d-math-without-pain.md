# Math Without Pain {#sec-appendix-d}

## How much oxygen is in a liter of mud? {#d-units}

A probe reads 100 µM of oxygen throughout the porewater of a sample. Would a liter of wet mud give us 100 µmol of dissolved oxygen?

It would take a liter of *water* to give us that much. Suppose water fills the pores and occupies six tenths of the mud. Our liter contains 0.6 L of water and therefore 60 µmol of oxygen. These are practice numbers. Try each question before checking the eight answers at the end.

Now change the units. Micro means $10^{-6}$, one divided by a million. A cubic meter holds a thousand liters.[^d-si] Put the two factors together.

$$
100\,\mu\mathrm{M}
=100\,\mu\mathrm{mol/L}
=100\times10^{-6}\times10^3\,\mathrm{mol/m^3}
=0.10\,\mathrm{mol\,m^{-3}}.
$$

To go back from mol/m³ to µM, multiply by 1000. Either way, $C$ refers to water. Per cubic meter of sediment we have $\hat C=\phi C=0.060$ mol/m³, where $\phi$ is the water-filled fraction. In a bottle, multiply concentration or volumetric rate by liquid volume to get moles or moles per second.

In a saturated sand column, water moves through the pores at speed $u$. Its flow per unit of the *whole* cross section is the Darcy flux $v_D=\phi u$. The water carries $\phi uC$ moles per square meter per second.

**Try 1.** At the same reading, how much dissolved oxygen does a liter of mud hold if $\phi=0.8$?

## Which way does oxygen go? {#d-slope}

In another core, lower the probe 2 mm. The reading falls from 100 to 50 µM. Count depth $x$ positive downward. A millimeter is $10^{-3}$ m. The average slope is

$$
\frac{\Delta C}{\Delta x}=\frac{0.050-0.100}{0.002}
=-25\,\mathrm{mol\,m^{-4}}.
$$

Bring the measurement points closer together. The slope they approach at a point on a smooth curve is its derivative. We write $C_x=\partial C/\partial x$ to say that we kept time fixed. Hold the probe still instead and $C_t$ tells how fast the reading changes with time.

Use our slope to estimate the diffusive flux. With $D_s=10^{-9}$ m²/s and $\phi=0.6$, Fick’s law gives $F=-\phi D_s C_x\approx+1.5\times10^{-8}$ mol/m²/s. The minus sign turns a fall into a downward flux. Multiply by 1000 mmol per mole and 86400 seconds per day to get 1.296 mmol/m² per day.

Over the next 2 mm the reading falls from 50 to 25 µM. The slope rises to $-12.5$ $\mathrm{mol\,m^{-4}}$. Divide the change in slope by the distance between midpoints to estimate the **second derivative**, $C_{xx}\approx12.5/0.002=6250$ $\mathrm{mol\,m^{-5}}$. Draw two downward arrows at those midpoints. With the same porosity and diffusivity, less leaves below than enters above. At steady state with diffusion alone, the difference measures net consumption inside. During startup some oxygen can also accumulate.

**Try 2.** What if the second slope were also $-25$? Would diffusion stop?

## What stays in one slice? {#d-cell}

If we mixed all the porewater in a slice, would we get the reading at its center? Imagine a separate 2 mm slice with 100 µM in the upper quarter and 50 µM in the rest. At uniform porosity the mixture gives $100/4+3(50)/4=62.5$ µM. The center gives 50.

A numerical cell is one such slice. The first center lies half a cell below the surface. Add each thin strip’s concentration times its thickness and divide by the cell thickness $h$. In the limit we get the cell average

$$
\bar C=\frac1h\int_x^{x+h} C(s)\,ds.
$$

The stock per unit area is $M=\phi h\bar C$. Here $0.6\times0.002\times0.0625=0.000075$ mol/m². If the mean consumption rate is $k\bar C$ in mol/m³/s of water, the slice loses $kM$ in mol/m²/s. Its balance is

$$
\frac{dM}{dt}=F(x)-F(x+h)-kM.
$$

Divide by $h$ and shrink the slice. The flux difference per thickness approaches $-F_x$. Consumption $q=kC$ per water volume contributes $R=-\phi q$ per sediment volume. With diffusion alone and constant $\phi$ and $D_s$, $-F_x=\phi D_s C_{xx}$. The left side becomes $\phi C_t$. Cancel $\phi$ throughout to get $C_t=D_s C_{xx}-kC$. Keep it in stock and flux.

Add neighboring balances. Each shared flux leaves one cell and enters the next, canceling in the sum. Over time, multiply each rate by the step length. Backward Euler uses the **end** stock for loss. With 75 µmol/m² left and $k=10^{-5}$ s$^{-1}$, the loss in a 1000 s step is $1000\times10^{-5}\times75=0.75$ µmol/m². Check the stock change against input minus export minus loss. Even if the balance closes, check accuracy separately. A final rate times a step only approximates the integral of a varying rate. Power works the same way. A watt is a joule per second.

**Try 3.** If the two face fluxes were equal throughout this step, what was the old stock?

## Why does a bottle need a logarithm? {#d-log}

Take a bottle with a reversible reaction $A\rightleftharpoons B$. Suppose the product activity is a tenth of the reactant activity. How much does that ratio contribute to the reaction energy?

Each activity here is a concentration divided by its standard concentration. Their ratio $Q=a_B/a_A=0.1$ has no units. What power of ten gives that number? Since $10^{-1}=0.1$, $\log_{10}Q=-1$. Equal distances on a logarithmic axis mean equal factors. The natural logarithm uses $e\approx2.718$ and gives $\ln Q=(\ln 10)\log_{10}Q\approx-2.303$.

Why a logarithm? Double all the coefficients in the reaction. The ratios multiply, giving $Q^2$, while the energies add. They agree because $\ln(Q^2)=2\ln Q$. Chapter 1 gives the scale for natural logs, $RT$. Take $R\approx8.314$ J/mol/K and $T=298.15$ K. The correction $RT\ln Q$ is about $-5708$ J/mol, or $-5.71$ kJ/mol. For the full value add $\Delta_rG^\circ$, or use $RT\ln(Q/K_{\mathrm{eq}})$.

Only positive numbers have real logarithms. For a concentration ratio $y$ approaching zero from above, $y\ln y$ approaches zero even though $\ln y$ falls without bound.

**Try 4.** For $Q=K_{\mathrm{eq}}=4$, which vanishes, $\ln Q$ or $\ln(Q/K_{\mathrm{eq}})$?

## When is half gone? {#d-decay}

Seal a bottle with 100 µM of oxygen. If consumption slows in proportion to what remains, how long before the reading first halves?

For a constant $k=10^{-5}$ s$^{-1}$ the slope in time is $dC/dt=-kC$. The exponential $e^z$ is its own derivative. With $z=-kt$, the exponent changes at rate $-k$, so

$$
C=C_0 e^{-kt},\qquad \frac{dC}{dt}=C_0 e^{-kt}(-k).
$$

After $1/k=100000$ s we have $100/e\approx36.8$ µM. Half was gone earlier. Take natural logs of $e^{-kt}=1/2$. Then $-kt=-\ln 2$, so the concentration halves in $(\ln 2)/k\approx69315$ s, the half-life. Each such interval halves what remains. Now the bottle with the reversible reaction. Let both directions be first order, with constants $k_f$ and $k_r$. The gap from equilibrium shrinks as $e^{-\lambda t}$ with $\lambda=k_f+k_r$, and halves every $(\ln 2)/\lambda$.

**Try 5.** What will the probe in the oxygen bottle read after two half-lives?

## Why is there oxygen at a sealed floor? {#d-floor}

Return to mud of thickness $L$ with concentration $C_0$ held at the surface. What must vanish at the floor? The flux, and therefore the slope. Setting $C(L)=0$ would fix the concentration instead. A falling exponential $e^{-x/\ell}$ has slope $-e^{-x/\ell}/\ell$, still negative at any finite depth.

Measure distance back from the floor in units of $\ell=\sqrt{D_s/k}$. Write $u=(L-x)/\ell$ just here. Take two exponentials with opposite slopes at $u=0$ and average them. This is the hyperbolic cosine. Its derivative in $u$ is the hyperbolic sine.

$$
\cosh u=\frac{e^u+e^{-u}}2,\qquad
\sinh u=\frac{e^u-e^{-u}}2.
$$

Differentiating $\sinh u$ brings back $\cosh u$. Each derivative in **depth** also brings a factor $du/dx=-1/\ell$. Set $A=C_0/\cosh(L/\ell)$ so the surface reads $C_0$. Then

$$
C=A\cosh u,\qquad C_x=-\frac A\ell\sinh u,\qquad
C_{xx}=\frac A{\ell^2}\cosh u.
$$

At the floor $\sinh 0=0$ and $\cosh 0=1$. Everywhere $D_s C_{xx}=(D_s/\ell^2)C=kC$, as steady balance requires. As $k$ falls to zero both hyperbolic cosines tend to one and the profile flattens.

Try a layer two diffusion lengths deep. With $D_s=10^{-9}$ m²/s and $k=10^{-5}$ s$^{-1}$, $\ell=\sqrt{10^{-9}/10^{-5}}$ m $=10$ mm and $L=20$ mm. At $C_0=0.10$ mol/m³ and $\phi=0.6$, evaluate the slope at zero and multiply by $-\phi D_s$.

$$
F(0)=\phi D_s\frac{C_0}{\ell}\tanh(L/\ell)
\approx5.78\times10^{-9}\,\mathrm{mol\,m^{-2}\,s^{-1}}.
$$

Here $\tanh=\sinh/\cosh$. Use meters for the length in $C_0/\ell$. Integrating $\phi D_s C_{xx}$ from top to bottom gives $\phi D_s[C_x(L)-C_x(0)]$, the same supply.

Where is half left? Check the floor first. The minimum is $1/\cosh 2\approx0.266$. Lower thresholds are never reached. Half is reached above the floor. For any fraction $\eta$ between that minimum and one inclusive, multiply by $\cosh(L/\ell)$ to recover $\cosh u$. The spreadsheet function `ACOSH` gives the nonnegative $u$. Solve for depth.

$$
x=L-\ell\operatorname{acosh}\big(\eta\cosh(L/\ell)\big).
$$

At $\eta=0.5$ this gives $20-10\operatorname{acosh}(0.5\cosh 2)\approx7.55$ mm. For an instrument limit use $\eta=C_{\mathrm{det}}/C_0$.

![Calculated. Oxygen in a layer with a sealed floor and in deep mud. Depth runs down the page. Where the blue curve turns vertical, concentration stops changing with depth. The dashed exponential still carries oxygen down.](../sources/img/appd_floor.png){#fig-appd-floor}

**Try 6.** Where would you find a quarter of the surface concentration?

## How long will the food last? {#d-separate}

Give each bottle a little more food than the last. The initial rate levels off. Will a single half-life still do?

Call the food concentration $S$ and the maximum consumption rate per liquid volume $q_{\max}$. At $S=K$ the rate is half that maximum. The saturation law gives $\dot S=dS/dt=-q_{\max} S/(K+S)$. When $S$ is far below $K$, the rate is nearly $(q_{\max}/K)S$. Far above it, the rate is nearly $q_{\max}$. For relative error, subtract the exact rate from the approximation and divide by the exact rate.

To cover both regimes, move everything involving $S$ to one side. While $S>0$, multiply both sides by $(K+S)/S=1+K/S$ and by $dt$. This is separation of variables.

$$
(1+K/S)\,dS=-q_{\max}\,dt.
$$

Add up both sides from the start to time $t$. On the left the bounds are $S_0$ and $S$, on the right 0 and $t$. The integral of 1 with respect to $S$ gives the change in concentration. Since $d\ln(S/S_0)/dS=1/S$, the second term gives a logarithm.

$$
S-S_0+K\ln(S/S_0)=-q_{\max}t.
$$

For a remaining fraction $f$, with $0<f<1$, put $S=fS_0$ and change signs.

$$
t_f=\frac{S_0(1-f)+K\ln(1/f)}{q_{\max}}.
$$

Start at $S_0=K=0.1$ mol/m³ with $q_{\max}=10^{-5}$ mol/m³/s. Halving takes $(0.05+0.1\ln 2)/10^{-5}\approx11931$ s. For positive $K$, reaching zero would take forever because $K\ln(1/f)$ keeps growing.

Where did the food go in the calculation? Keep a running tally $Z$ of what has been consumed, starting from zero. Each decrease in $S$ adds as much to $Z$. Multiply both by the same fixed liquid volume to check the total in moles. The rates of change of the two amounts add to zero.

**Try 7.** How long does the next halving take?

## How close was the prediction? {#d-compare}

A bottle catches water leaving a column at constant flow. Suppose we predict 100 µM for a quarter of the collection time and 50 µM for the rest. Which prediction should we compare with the mixed sample?

Weight by time in the bottle's collection window, just as we weighted by thickness in the slice. We get 62.5 µM. To ask *when the solute left*, weight intervals by the amounts exported instead. The median splits the collected amount in half. The width measures spread about the mean time, including spread within each interval.

The oxygen exercise asks what share of uptake diffusion accounts for. Average the shares and each visit to a station counts equally. Divide total diffusive uptake by total uptake across the same visits and those with greater uptake count more.

Suppose the sample reads 60 µM. The residual is prediction minus observation, $+2.5$ µM. Square each residual and add. Try several parameter values, then smaller steps around the lowest sum. For the root mean square error, divide the sum by the number of samples and take the square root.

Relative to the measured 60 µM, the error is 2.5/60, about 4.2 percent. A small absolute error can be large beside a dwindling tail. For a grid check, compare with the same reference on the same footing. If halving the spacing cuts a positive error fourfold, the observed order is $\ln 4/\ln 2=2$.

**Try 8.** What is the root mean square error for residuals of $+2.5$ and $-2.5$ µM?

## Answers {#d-answers .unnumbered}

1. $0.8\times100=80$ µmol.
2. The estimated curvature is zero. Both flux estimates are equal and downward.
3. $75+0.75=75.75$ µmol/m².
4. $\ln(Q/K_{\mathrm{eq}})=\ln 1=0$. The correction cancels the standard term.
5. $100/4=25$ µM. There is still oxygen.
6. Nowhere in this layer. Even the floor has more than a quarter.
7. $(0.025+0.1\ln 2)/10^{-5}\approx9431$ s. Only the first term shrank.
8. $\sqrt{(2.5^2+2.5^2)/2}=2.5$ µM. The mean residual would be zero.

[^d-si]: NIST, *The International System of Units (SI)*, [Table 7](https://www.nist.gov/pml/special-publication-330/sp-330-section-3) and [Table 8](https://www.nist.gov/pml/special-publication-330/sp-330-section-4), prefixes, liter and day. [@NISTSP330]
