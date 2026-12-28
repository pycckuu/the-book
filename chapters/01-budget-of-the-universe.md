---
title: "The Budget of the Universe"
---

How long does it take to fill a liter bottle in a gold mine? At Mponeng in South Africa, a second and a half. A drill there struck a water-filled fracture 2.8 km below the surface, and four days later the hole was still delivering 40 liters a minute.[^lin2006_deep]

The bacteria in that bottle live by a very different clock. Li-Hung Lin and his colleagues estimated that it would take them 45 to 300 years to grow their own weight in new cells. They worked out how much food the population used in an average year, and assumed it grew as efficiently on that food as another bacterium in the laboratory.[^lin2006_deep]

Why so slowly? The simplest guess is that there is nothing to eat. To check, let us see what these bacteria eat and what they spend energy on.

## What a cell needs energy for

One kind of bacterium dominated the sample, *Candidatus* Desulforudis audaxviator. Judging by its genes, it can use hydrogen, and the water was rich in it. But hydrogen alone is not enough: to gain energy, the cell has to pass hydrogen's electrons on to something else.

That something can be sulfate, which was in the same water. As sulfate takes up electrons it turns into hydrogen sulfide, and one sulfate ion needs the electrons of four hydrogen molecules. Hydrogen gives electrons up, so it is the **electron donor**, and sulfate, which takes them in, is the **electron acceptor**. Chemists call taking up electrons reduction, and the genes of our bacterium suggest that it can reduce sulfate.[^ch01_genome]

No sunlight gets that far down, but the rock and water can supply both ingredients. Radiation from the rock can split water and release hydrogen, and minerals can supply sulfate. Better still, of the reactions Lin and his colleagues compared in this water, ours offered the most energy.[^lin2006_deep] So where does the energy go, if a cell is hardly growing?

Some of it goes on simply staying alive. The cell keeps more of some ions, electrically charged particles, inside the thin membrane around it, and more of others outside. But the membrane leaks. So even on a day when it puts on no weight at all, the cell has to keep pumping ions back.[^ch01_upkeep]

Can it afford to run those pumps? So far we know only that one sulfate ion takes four hydrogen molecules. That proportion has no clock in it, and it says nothing about energy either. We need two more numbers: how much work the cell can get from one sulfate ion, and how many it can reduce in a second.

## How much work can a reaction supply?

Josiah Willard Gibbs gave us a way to reckon the first of them in the 1870s.[^gibbs1873] It uses a quantity now called **Gibbs free energy**, $G$. At constant temperature and pressure, the drop in this energy is the most work a reaction can do for our pumps.

To find the change, subtract the Gibbs energy of the starting materials from that of the products. The difference is called $\Delta G$,[^thermod1994] and its sign tells us whether a cell can earn anything. There are three possibilities.

1. **$\Delta G < 0$.** The reaction runs downhill and releases free energy, and a cell can put some of it to work.
2. **$\Delta G > 0$.** The way is uphill, and the cell must pay. It can couple the reaction to another that releases more than the first one costs.
3. **$\Delta G = 0$.** This is equilibrium. The reaction can supply no net work, though others in the same water may still run downhill.

So what is $\Delta G$ for sulfate reduction? There is no single number, because it depends on where you took the water from.

## Why the same reaction can give different returns

Picture two pores in a rock. Both hold the same concentrations of hydrogen and sulfate. In each a bacterium is reducing that sulfate, and for now the reaction runs downhill. The only difference is that on the left flowing water washes the sulfide away, while on the right it piles up around the cell. Where would you rather live?

![Schematic. One reaction in two pores. Dots stand for its products. Temperature, pressure and reactants are the same in both. On the right, products have accumulated, and the same reaction gives less energy. The number of dots and the lengths of the arrows are illustrative.](../sources/img/ch1_two_pores.png){#fig-two-pores}

On the left, by the look of the drawing. The $\Delta G$ arrow on the right is shorter because there the same reaction gives less energy. The equation has not changed, but the water has. Tables give the energy of a reaction for substances in standard states, so we have to add a correction for our own water.

$$
\Delta G = \Delta G^\circ + RT\ln Q
$$

The first term is the value from the table, the standard Gibbs energy of reaction, with a little circle to mark the standard states. The second term is the correction. Here $R$ is the gas constant, $T$ the temperature in kelvins and $\ln$ the natural logarithm, and what is in the water comes in through $Q$.

This $Q$ is a fraction, the reaction quotient, with products on top and starting materials underneath. For each substance we use its **activity**, a measure of how much is present that allows for interactions in solution. Activities are relative to standard states, so $Q$ has no units. In dilute water, doubling a concentration often roughly doubles the activity.

In the right-hand pore there is more sulfide, so with everything else equal the top of the fraction is larger and $\Delta G$ goes up. It started below zero, and the closer it comes to zero, the less the cell gets. At zero there is nothing left to spend. So the cell on the left gets more per sulfate. But does it get more per second?

## Why a favorable energy balance is not enough

The two arrows cannot tell us, because they compare only the beginning of the reaction with its end. Its speed depends on what lies between. In the next drawing two trails lead to one destination far below, and yet both set off uphill.

![Schematic. Two trails for one reaction. Height stands for Gibbs energy. Both trails start at the reactants and end at the products. The enzyme opens the lower pass. The change in Gibbs energy, $\Delta G$, is the same. Heights are illustrative.](../sources/img/ch1_activation_barrier.png){#fig-activation-barrier}

This climb is the **activation barrier**. Molecules have to cross it on their way to becoming products, and with a high pass you may wait a long time for a crossing. A cell can speed things up with a catalyst of its own making, an **enzyme**, which opens another trail over a lower pass. The start and the destination stay where they were, so the reaction pays the same as before.[^atkins2010] Only the wait is shorter.

Yet even the best enzyme is helpless with nothing to work on. If the cell on the left has used up its stock of hydrogen and more only trickles in, the reaction goes no faster than hydrogen arrives.

Now we can put the two numbers together. Chemists count ions in batches, by the mole, and give the energy per mole as well. Multiply the moles of sulfate reduced per second by the joules released per mole, and the answer comes out in joules per second, or watts. That is the **power** the reaction supplies. If the cells use sulfate slowly, power can be tiny even in a fracture rich in hydrogen, so plenty of food and growth that takes decades or centuries do not contradict each other. How many cells can live on that power? In Chapter 9 we will come back for our liter and count.

## What changes when cells share an environment?

Until now each cell has had its own supply of hydrogen. In the mud at the bottom of a lake it may have to share with a methane maker, or **methanogen**, which uses hydrogen to turn carbon dioxide into methane. For one molecule of methane it needs as much hydrogen as its neighbor does for one sulfate ion: four molecules again.

Lovley and Goodwin compared the hydrogen left in different sediments. Where sulfate reduction predominated they found steady concentrations of about 1 to 1.5 nM, and where methane production predominated, 7 to 10 nM. One nM is a billionth of a mole per liter.[^lovley1988]

What does such a difference cost each neighbor? Try it in a single imaginary pore with the two extremes, 10 and 1. Cut the hydrogen concentration tenfold, let its activity fall by the same factor, and hold everything else fixed, including the temperature of 25 °C.

Both reactions use four molecules of hydrogen, so its activity enters the denominator of $Q$ to the fourth power. When it falls tenfold, the denominator shrinks by a factor of $10^4$, and $Q$ grows by that much. With $T = 298.15$ K and $R = 8.314$ J mol$^{-1}$ K$^{-1}$, the increase in $\Delta G$ for either reaction is

$$
\begin{aligned}
RT\ln(10^4) &= 4RT\ln 10 \\
&= 4 \times 8.314 \times 298.15 \times \ln 10
\approx 22\,831\ \mathrm{J/mol}.
\end{aligned}
$$

The sulfate reducer loses about 23 kJ per mole of sulfate, and the methanogen as much per mole of methane. The losses are equal, but what is left to each depends on what it had to start with, and that depends on the rest of the water. So there is no universal concentration at which either reaction stops. The ranges Lovley and Goodwin measured are a clue to which one predominates in sediments like theirs.

Hydrogen is not the only possible food, though. Some methanogens can also use methanol, and when it was added to mud from an estuary, it did not speed up the sulfate reducers, so it seems they hardly competed for it.[^oremland1982] Suppose our methanogen can live on hydrogen or on methanol, one at a time. When will it switch to methanol? Perhaps as soon as it could grow faster on it. Or perhaps it will stick with hydrogen as long as it gets by.

For the second rule I'll borrow Herbert Simon's word for settling on a good enough solution, *satisficing*. Here it means that a population stays with its old food as long as that pays for upkeep and for enough growth to replace lost cells.[^simon1956]

Could we tell whether microbes follow it by finding both groups alive? No, because different species can survive side by side even in some models that maximize growth. We need a case where the two rules disagree. If one says the methanogen should already have switched and the other says it should still be taking hydrogen, it is worth looking in the pore.

## From deep water to the early Earth

We gave both our cells one thing without a second thought: water. In it the ingredients could meet, and with it the waste could leave. Deep underground, a crack in the rock is enough to hold it. How does a whole planet hold on to water at the surface?

## Takeaway

Four things to remember.

1. Even a cell that puts on no weight needs energy.
2. A reaction with $\Delta G < 0$ can supply work. The more of its products collect in the water, the less it pays, other things equal.
3. An enzyme lowers the barrier and speeds the reaction up, but only while supplies keep reaching it.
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

You can go straight to Chapter 2 or stay for two sidebars.

::: {.callout-note}
## Sidebar: what enters the energy balance

Where does temperature enter the budget? The Gibbs energy is defined as $G = H - TS$, where temperature multiplies the entropy $S$. The enthalpy $H = U + PV$ combines internal energy $U$ with pressure $P$ times volume $V$.[^atkins2010]

At constant temperature and pressure, $\Delta G = \Delta H - T\Delta S$. For a closed system $-\Delta G$ is the upper limit on the work available apart from expansion work, and only a reversible process reaches it. But a living cell is not closed: it exchanges matter and energy with its surroundings. How, then, can it keep order inside and still obey the second law of thermodynamics? To answer Erwin Schrödinger's question we must count the changes in entropy outside the cell as well.[^schrodinger1944]

How much of the energy a cell can store in molecules of ATP for later use depends on how it couples the two reactions, and under what conditions. We will see an example in Chapter 5.

The standard Gibbs energy of reaction, $\Delta G^\circ$, is tied to equilibrium. There $Q = K_{\mathrm{eq}}$ and $\Delta G = 0$, so $\Delta G^\circ = -RT\ln K_{\mathrm{eq}}$.

If we hold pH fixed, it is convenient to use a transformed formula, $\Delta G' = \Delta G^{\circ\prime} + RT\ln Q'$. Both primed quantities must be matched to the same temperature, pH and solution conditions. The exchange of protons with the reservoir is already included in them, so putting their activity into $Q'$ again would count them twice.[^thermod1994]

Two questions are left for further reading. If the donor is an organic molecule, the nominal oxidation state of its carbon can give a first estimate of the energy of the oxidation half of the reaction.[^ch01_larowe2011] [Section A.6](../appendices/a-energy-toolkit.md) shows how, though for the whole reaction we need the acceptor too. And the online note [Molecular Energy Levels](https://pycckuu.github.io/the-book/notes/molecular-energy-levels.html) shows how those levels enter thermodynamics.
:::

The second sidebar returns to the two reactions in the mud that share the same hydrogen.

::: {.callout-note}
## Sidebar: what hydrogen can tell us about marine sediments

We write both without primes, first sulfate reduction and then methane production.

$$\begin{aligned}4\text{H}_2 + \text{SO}_4^{2-} + 2\text{H}^+ &\longrightarrow \text{H}_2\text{S} + 4\text{H}_2\text{O}\\ 4\text{H}_2 + \text{CO}_2 &\longrightarrow \text{CH}_4 + 2\text{H}_2\text{O}\end{aligned}$$

To build $Q$, multiply the activities of the products together on top and those of the reactants underneath. Each activity is raised to the power of its coefficient in the equation, so for sulfate reduction the denominator also includes the square of the proton activity.

To find the hydrogen activity at which a cell just earns enough per reaction, we first have to say how much is enough. In one marine sediment the estimated values of $\Delta G$ at that limit were about $-19$ kJ per mole of sulfate and $-11$ kJ per mole of methane.[^hoehler2001] We also need temperature, pressure, the other activities and standard data for the same substances in the same phases.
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

[^ch01_larowe2011]: Douglas E. LaRowe and Philippe Van Cappellen, "Degradation of Natural Organic Matter: A Thermodynamic Analysis," *Geochimica et Cosmochimica Acta* 75 (2011): 2030-2042, sections 3.1 and 3.3. [@LaRowe2011]

[^hoehler2001]: Tori M. Hoehler et al., "Apparent Minimum Free Energy Requirements for Methanogenic Archaea and Sulfate-Reducing Bacteria in an Anoxic Marine Sediment," *FEMS Microbiology Ecology* 38 (2001): 33-41, [DOI](https://doi.org/10.1111/j.1574-6941.2001.tb00879.x). The estimates for this site were $-19.1 \pm 1.7$ kJ per mole of sulfate and $-10.6 \pm 0.7$ kJ per mole of methane. [@Hoehler2001]

[^oremland1982]: Ronald S. Oremland and Sandra Polcin, "Methanogenesis and Sulfate Reduction: Competitive and Noncompetitive Substrates in Estuarine Sediments," *Applied and Environmental Microbiology* 44 (1982): 1270-1276, [DOI](https://doi.org/10.1128/aem.44.6.1270-1276.1982). [@OremlandPolcin1982]
