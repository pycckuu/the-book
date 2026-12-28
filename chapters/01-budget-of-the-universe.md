---
title: "The Budget of the Universe"
---

How long does it take to fill a liter bottle in a gold mine?

At Mponeng in South Africa, a drill struck a water-filled fracture 2.8 km below the surface. Four days later the hole was still delivering 40 liters a minute.[^lin2006_deep]

A second and a half to fill the bottle. Now look at the bacteria in it. How long would it take them to grow their own weight in new cells?

Li-Hung Lin and his colleagues estimated 45 to 300 years. They worked out how much food the population used in an average year and assumed it grew as efficiently on that food as another bacterium in the laboratory.[^lin2006_deep]

Were the bacteria short of food?

## What a cell needs energy for

One kind of bacterium dominated the sample, *Candidatus* Desulforudis audaxviator. Its genes say it can use hydrogen. The water was rich in it.

But hydrogen has electrons to give away. Who will take them?

In the same water there was sulfate. To turn one sulfate ion into hydrogen sulfide takes four hydrogen molecules. Hydrogen gives up electrons, so it is the **electron donor**. Sulfate takes them in, so it is the **electron acceptor**. Chemists call taking up electrons reduction. Our bacterium can reduce sulfate.[^ch01_genome]

Even in the dark the rock and water could supply both ingredients. Radiation from the rock can split water and release hydrogen. Minerals can supply sulfate. Of the reactions Lin and his colleagues compared in this water, ours offered the most energy.[^lin2006_deep]

What does a cell spend energy on if it is hardly growing?

For one thing, on putting things back where they belong. There are ions, electrically charged particles, on both sides of the thin membrane around the cell. The cell keeps more of some kinds on one side than on the other. The membrane leaks. Even on a day when the cell puts on no weight at all, it has to pump ions back.[^ch01_upkeep]

Four hydrogen molecules per sulfate. That proportion has no clock in it. To tell whether the cell can afford to run its pumps we need two more numbers: how much work it can get from one sulfate ion, and how many it can reduce in a second.

## How much work can a reaction supply?

In the 1870s Josiah Willard Gibbs gave us a way to reckon the cost.[^gibbs1873] At constant temperature and pressure the drop in **Gibbs free energy**, $G$, sets an upper limit on the work we could get for pumping. Subtract the Gibbs energy of the starting materials from that of the products. Call the difference $\Delta G$.[^thermod1994]

The sign gives us three possibilities.

1. **$\Delta G < 0$.** Downhill. The reaction releases free energy. A cell can put some of it to work.
2. **$\Delta G > 0$.** Uphill. The cell must pay to go that way. It can couple the reaction to another that releases more than the first costs.
3. **$\Delta G = 0$.** Equilibrium. This reaction can supply no net work. Others in the same water may still run downhill.

So what is the number for sulfate reduction? That depends on where you took the water from.

## Why the same reaction can give different returns

Picture two pores in a rock. Both hold the same concentrations of hydrogen and sulfate. In each a bacterium reduces sulfate. For now the reaction runs downhill in both. Where would you rather live?

![Schematic. One reaction in two pores. Dots stand for its products. Temperature, pressure and reactants are the same in both. On the right, products have accumulated, and the same reaction gives less energy. The number of dots and the lengths of the arrows are illustrative.](../sources/img/ch1_two_pores.png){#fig-two-pores}

On the left, flowing water washes sulfide away. On the right, sulfide piles up around the cell. The chemical equation is the same. Why is the arrow on the right shorter?

Because the water is different. To allow for that, we add a correction to a value we can look up in a table.

$$
\Delta G = \Delta G^\circ + RT\ln Q
$$

The little circle marks the standard Gibbs energy of reaction, with each substance in its standard state. The second term adjusts it to our water. Here $R$ is the gas constant, $T$ the temperature in kelvins, and $\ln$ means the natural logarithm.

The reaction quotient $Q$ is a fraction with products on top and starting materials underneath. For each substance we use its **activity**, a measure of how much is present that allows for interactions in solution. Activities are relative to standard states, so $Q$ has no units. In dilute water, doubling a concentration often roughly doubles the activity.

With everything else equal, more sulfide on the right means a larger numerator. Up goes $\Delta G$. If it reaches zero, there goes the last of our income.

So the cell on the left gets more per sulfate. Does it get more per second?

## Why a favorable energy balance is not enough

Look at the start of the two trails. You can see your destination far below you. Which way do you have to walk first?

![Schematic. Two trails for one reaction. Height stands for Gibbs energy. Both trails start at the reactants and end at the products. The enzyme opens the lower pass. The change in Gibbs energy, $\Delta G$, is the same. Heights are illustrative.](../sources/img/ch1_activation_barrier.png){#fig-activation-barrier}

Uphill. On their way to becoming products the molecules have to cross an **activation barrier**. With a high pass you may wait a long time for a crossing. A cell can speed things up. It makes a catalyst, an **enzyme**, that opens a trail over a lower pass. The destination stays where it was. The reaction still pays the same.[^atkins2010]

Now let the cell on the left use up its stock of hydrogen. If fresh hydrogen only trickles in, even the best enzyme will have to wait.

Multiply the moles of sulfate reduced per second by the joules released per mole. The answer comes out in joules per second, or watts. That is the **power** the reaction supplies. Even in a fracture rich in hydrogen, power can be tiny if the cells use it slowly. How many cells can live on it? In Chapter 9 we will come back for our liter.

## What changes when cells share an environment?

In the mud at the bottom of a lake a sulfate reducer may have company. A methane maker, a **methanogen**, can use hydrogen to turn carbon dioxide into methane. How many hydrogen molecules does it take to make one methane molecule? Four again.

Lovley and Goodwin compared the hydrogen left in different sediments. Where sulfate reduction predominated they found steady concentrations of about 1 to 1.5 nM. Where methane production predominated they found 7 to 10 nM. One nM is a billionth of a mole per liter.[^lovley1988]

Take the two extremes, 10 and 1. Try that change in a single imaginary pore. Cut the hydrogen concentration tenfold. Let its activity fall by the same factor and hold everything else fixed, including the temperature of 25 °C. What does it cost each neighbor?

Both reactions use four molecules of hydrogen, so its activity enters the denominator of $Q$ to the fourth power. So the denominator shrinks by a factor of $10^4$, and $Q$ grows by that much. With $T = 298.15$ K and $R = 8.314$ J mol$^{-1}$ K$^{-1}$, the increase in $\Delta G$ for either reaction is

$$
\begin{aligned}
RT\ln(10^4) &= 4RT\ln 10 \\
&= 4 \times 8.314 \times 298.15 \times \ln 10
\approx 22\,831\ \mathrm{J/mol}.
\end{aligned}
$$

The sulfate reducer loses about 23 kJ per mole of sulfate. The methanogen loses as much per mole of methane. Equal losses, but what is left to each depends on what it had to start with. The field ranges suggest which reaction predominates. Neither gives a universal stopping concentration.

Suppose now that one group can use a second food. Will it switch as soon as it could grow faster on the other food? Or will it stick with the old one as long as it gets by?

I'll borrow Herbert Simon's word for settling on a good enough solution. Here *satisficing* means staying with the old food as long as it pays for upkeep and enough growth to replace lost cells.[^simon1956]

Could we tell by finding both groups alive? Both groups can survive even in models that maximize growth. But suppose one rule says a group should already have switched and the other says it should still be eating the old food. Now it is worth looking in the pore.

## From deep water to the early Earth

We gave both pores something without a second thought. Water. In it the ingredients could meet, and with it the waste could leave.

How does a whole planet hold on to it at the surface?

## Takeaway

Four things to remember about the two pores.

1. Even a cell that puts on no weight needs energy.
2. A reaction with $\Delta G < 0$ can supply work. As products collect, other things equal, it pays less.
3. An enzyme lowers the barrier. It can still be kept waiting for supplies.
4. Neighbors change the water for one another. To test how they choose a food, watch when they change it.

## Check the numbers {#book-problem-01 .unnumbered}

Two colonies feed on acetate. One passes electrons to the iron in a mineral called goethite. The other passes them to sulfate. If they use up acetate at the same rate, which colony stores more energy each second?

In this model some of the energy released drives the reaction forward. The cells store the rest. Both columns give kilojoules per mole of acetate (kJ/mol).

How much faster, in percent, would the other colony have to consume acetate to draw level?

| Electron acceptor | Released | Left to drive the reaction |
|:---|---:|---:|
| Goethite | 61 | 5 |
| Sulfate | 66 | 21 |

Model values from [Bethke et al. 2011, Table 2](https://doi.org/10.2475/03.2011.01).[^budget-acetate]

[Table (XLSX)](https://pycckuu.github.io/the-book/courses/tables/problems.xlsx) · [CSV](https://pycckuu.github.io/the-book/sources/figures/data/ch9_acetate.csv) · [Answer to Chapter 1](https://pycckuu.github.io/the-book/workbook.html#answer-01), also in [*Modeling* (PDF)](https://pycckuu.github.io/the-book/modeling-en.pdf#nameddest=book-answer-01)

## If you want to check the calculation

You can go straight to Chapter 2 or stay for two questions about the calculation.

::: {.callout-note}
## Sidebar: what enters the energy balance

Where does temperature enter the budget? In $G = H - TS$ it multiplies the entropy $S$. The enthalpy $H = U + PV$ combines internal energy $U$ with pressure $P$ times volume $V$.[^atkins2010]

At constant temperature and pressure, $\Delta G = \Delta H - T\Delta S$. For a closed system $-\Delta G$ bounds the work available apart from expansion work. A reversible process reaches the bound. A living cell exchanges matter and energy with its surroundings. How can it keep order inside and still obey the second law of thermodynamics? To answer Erwin Schrödinger's question we must count the changes in entropy outside the cell as well.[^schrodinger1944]

How much energy can the cell store in molecules of ATP for later use? It depends on how it couples the reactions and under what conditions. We will see an example in Chapter 5.

At equilibrium $Q = K_{\mathrm{eq}}$ and $\Delta G = 0$, so $\Delta G^\circ = -RT\ln K_{\mathrm{eq}}$.

What if we hold pH fixed? The transformed convention gives $\Delta G' = \Delta G^{\circ\prime} + RT\ln Q'$. Match both primed quantities to the same temperature, pH and solution conditions. The exchange of protons with the reservoir is already included. Putting their activity into $Q'$ again would count them twice.[^thermod1994]

What if the donor is an organic molecule? The nominal oxidation state of its carbon can give us a first estimate of the energy of the oxidation half of the reaction.[^ch01_larowe2011] [Section A.6](../appendices/a-energy-toolkit.md) shows how. For the whole reaction we need the acceptor too.

How do the energy levels of a molecule enter thermodynamics? Follow the steps in the online note [Molecular Energy Levels](https://pycckuu.github.io/the-book/notes/molecular-energy-levels.html).
:::

::: {.callout-note}
## Sidebar: what hydrogen can tell us about marine sediments

Here are the two reactions in the unprimed chemical convention, sulfate reduction first, then methane formation.

$$4\text{H}_2 + \text{SO}_4^{2-} + 2\text{H}^+ \longrightarrow \text{H}_2\text{S} + 4\text{H}_2\text{O}$$

$$4\text{H}_2 + \text{CO}_2 \longrightarrow \text{CH}_4 + 2\text{H}_2\text{O}$$

Multiply the activities of the products together on top of $Q$ and those of the reactants underneath. Raise each activity to the power of its coefficient in the equation. For sulfate reduction the denominator therefore also includes the square of the proton activity.

To find the hydrogen activity at which a cell just earns enough per reaction, we have to say how much is enough. In one marine sediment the estimated values of $\Delta G$ at that limit were about $-19$ kJ per mole of sulfate and $-11$ kJ per mole of methane.[^hoehler2001] We also need temperature, pressure, the other activities and standard data for the same substances in the same phases. In estuary mud, methanogens could use methanol or trimethylamine without competing with sulfate reducers for hydrogen.[^oremland1982]
:::

[^budget-acetate]: C. M. Bethke et al. (2011), Table 2, p. 188. Model groundwater at pH 7 and 25 °C. [@Bethke2011]

[^lin2006_deep]: Li-Hung Lin et al., [Long-Term Sustainability of a High-Energy, Low-Diversity Crustal Biome](https://doi.org/10.1126/science.1127376), *Science* 314 (2006), 479-482, Tables 1 and 2 and p. 482. The growth yield comes from experiments on *Desulfovibrio vulgaris*, [Badziong and Thauer 1978](https://doi.org/10.1007/BF00402310). [@Lin2006; @BadziongThauer1978]

[^ch01_genome]: Dylan Chivian et al., [Environmental Genomics Reveals a Single-Species Ecosystem Deep Within Earth](https://doi.org/10.1126/science.1155495), *Science* 322 (2008), 275-278. The team assembled the bacterium's genome from DNA in the water sample. [@Chivian2008]

[^ch01_upkeep]: Tori M. Hoehler and Bo Barker Jørgensen, [Microbial life under extreme energy limitation](https://doi.org/10.1038/nrmicro2939), *Nature Reviews Microbiology* 11 (2013), 83-94. See Box 1 on maintenance and p. 91 on ion leakage. [@HoehlerJorgensen2013]

[^gibbs1873]: Willard Gibbs, "A Method of Geometrical Representation of the Thermodynamic Properties of Substances by Means of Surfaces" (1873). [@Gibbs1873]

[^atkins2010]: Peter Atkins and Loretta Jones, *Chemical Principles: The Quest for Insight*, 5th ed. (W. H. Freeman, 2010). [@Atkins2010]

[^thermod1994]: IUBMB-IUPAC Joint Commission on Biochemical Nomenclature, "Recommendations for Nomenclature and Tables in Biochemical Thermodynamics" (1994), [sections 4.1-4.3 and 5.1](https://iubmb.qmul.ac.uk/thermod/). [@IUPACIUBMB1994]

[^lovley1988]: Derek R. Lovley and Steve Goodwin, "Hydrogen Concentrations as an Indicator of the Predominant Terminal Electron-Accepting Reactions in Aquatic Sediments," *Geochimica et Cosmochimica Acta* 52 (1988): 2993--3003 ([USGS](https://pubs.usgs.gov/publication/70014288)). [@Lovley1988]

[^simon1956]: Herbert A. Simon, "Rational Choice and the Structure of the Environment," *Psychological Review* 63 (1956): 129-138. William R. Harcombe et al., "Metabolic Resource Allocation in Individual Microbes Determines Ecosystem Interactions and Spatial Dynamics," *Cell Reports* 7 (2014): 1104-1115, [DOI](https://doi.org/10.1016/j.celrep.2014.03.070). In the model of Harcombe and colleagues, different species coexist even when growth is optimized. [@Simon1956; @Harcombe2014]

[^schrodinger1944]: Erwin Schrödinger, *What Is Life? The Physical Aspect of the Living Cell* (Cambridge University Press, 1944). [@Schrodinger1944]

[^ch01_larowe2011]: Douglas E. LaRowe and Philippe Van Cappellen, "Degradation of Natural Organic Matter: A Thermodynamic Analysis," *Geochimica et Cosmochimica Acta* 75 (2011): 2030-2042, sections 3.1 and 3.3. The oxidation-half-reaction proxy is not a complete metabolic yield or a universal reactivity law. [@LaRowe2011]

[^hoehler2001]: Tori M. Hoehler et al., "Apparent Minimum Free Energy Requirements for Methanogenic Archaea and Sulfate-Reducing Bacteria in an Anoxic Marine Sediment," *FEMS Microbiology Ecology* 38 (2001): 33-41, [DOI](https://doi.org/10.1111/j.1574-6941.2001.tb00879.x). The estimates for this site were $-19.1 \pm 1.7$ kJ per mole of sulfate and $-10.6 \pm 0.7$ kJ per mole of methane. [@Hoehler2001]

[^oremland1982]: Ronald S. Oremland and Sandra Polcin, "Methanogenesis and Sulfate Reduction: Competitive and Noncompetitive Substrates in Estuarine Sediments," *Applied and Environmental Microbiology* 44 (1982): 1270-1276, [DOI](https://doi.org/10.1128/aem.44.6.1270-1276.1982). [@OremlandPolcin1982]
