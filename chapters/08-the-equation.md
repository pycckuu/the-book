---
title: "Modeling the Invisible"
---

How far down into the mud can you still find oxygen? From March 1988 to May 1989 Hanne Rasmussen and Bo Barker Jørgensen kept returning to one spot in Denmark's Aarhus Bay. Back in the laboratory they lowered a tiny oxygen probe into the mud they had brought up. In winter they could follow oxygen 5.1 mm down. In spring, and again in early fall, the layer with oxygen shrank to as little as 1.2 mm.[^rasmussen1992_eq]

Why did it shrink? Perhaps less oxygen was coming in, perhaps the mud was using it up faster, or perhaps it was both.

A probe brings back a curve: concentration against depth. The answer has to be read from it, so let us first find out how much a curve can tell us at all. Here are three of them, for oxygen, sulfate and methane in an imagined mud. The deeper a point lies on the page, the deeper it lies in the mud. Each substance has its own horizontal scale.

![Schematic. Three curves for oxygen, sulfate and methane in a mud, each drawn from its own function on its own scale. They show no measurements or model results.](../sources/img/ch8_porewater_profile.png){#fig-porewater-profile}

Look at the place where methane crosses sulfate. Now stretch the scale for methane, and the crossing moves. Yet not one molecule in the mud has moved. So the crossing on this page means nothing by itself. But in real mud there is a zone where methane coming up meets sulfate going down, and there they disappear together:

$$
\text{CH}_4 + \text{SO}_4^{2-} \longrightarrow \text{HCO}_3^- + \text{HS}^- + \text{H}_2\text{O}
$$

We even know who does it: archaea and sulfate-reducing bacteria, living in tight clumps.[^knittel2009] And still we cannot say how deep the zone lies, ten centimeters or two meters, or what would move it up or down. Names do not answer that. We have to follow the material: how much comes in, how much goes out, and what happens to it on the way. One equation is enough to begin.

## Conservation: the framework for the model

To follow what comes in and what goes out, we have to be able to count what is there. Take a cubic meter of wet mud. Suppose the pores take up four fifths of it, and water fills them all. If each cubic meter of that water holds 0.2 mol of oxygen, how much is in our mud? Four fifths of 0.2, or 0.16 mol. The share of pores is called the porosity, $\phi$. We write $C$ for the concentration in the water and $\hat C=\phi C$ for the amount per cubic meter of the whole sediment, grains included. The little hat reminds us which volume we counted.

Now take a thin slice of that mud. Its top is at depth $x$, and its thickness is $\Delta x$. Whatever enters the slice must leave it, react inside it or stay there. There are no other options: **mass is conserved**.[^berner1980] Is the stock of oxygen in the slice growing? The answer has three parts, and the equation puts them on one line.

$$
\frac{\partial \hat C}{\partial t}=-\frac{\partial F}{\partial x}+\sum R_i
$$

**1. Watch the slice.** The left side tells how fast the stock per cubic meter changes as time $t$ passes.

**2. Compare the two faces.** The flux $F$ tells how much oxygen crosses a square meter each second. Count downward as positive. Take the flux at the top, subtract the flux at the bottom, and divide by the thickness. That is the net delivery per cubic meter per second. For a thinner and thinner slice it becomes the first term on the right, minus sign and all.

**3. Count the reactions.** Give a plus sign to every reaction that makes oxygen and a minus sign to every one that uses it. The large $\sum$ says: add them up.[^volume8]

![Schematic. A thin slice of mud under magnification. The dots are the dissolved substance. Here more comes in through the top than leaves through the bottom, so the upper arrow is wider.](../sources/img/ch8_sediment_slab.png){#fig-sediment-slab}

Cover the left side of the equation with your hand. Can you tell just from the two arrows in @fig-sediment-slab whether oxygen is piling up in the slice? You cannot. Suppose microbes use up exactly the difference between the two fluxes. Then fresh oxygen keeps arriving, and the stock stays the same. That is called a steady state.

So we need to know two things. How does oxygen get across the slice, and how fast is it used up inside?

## What moves: transport

There are two ways across: under its own steam, or with the water.

**1. Diffusion.** Molecules in water jostle in all directions. Where one side holds more of them than the other, more cross over from that side. The steeper the drop in concentration, the larger the flux. For mud this rule, Fick's law, reads:[^fick1855]

$$
F_{\text{diff}} = -\phi D_s \frac{\partial C}{\partial x}
$$

The porosity is there because only the pores are open to traffic. The diffusion coefficient $D_s$ is smaller than in open water, because the molecules have to wind their way around the grains.[^convention8] And the minus sign says: from much to little.

How long does the trip take? For a distance $L$, roughly

$$
\tau_{\text{diff}} \sim \frac{L^2}{D_s}.
$$

With $D_s = 10^{-9}$ m²/s, a round number for substances dissolved in mud,[^ligregory1974] a centimeter takes about 100,000 seconds, a little over a day. And a meter? It is a hundred times farther, so you might expect a hundred days. But the distance is squared. A hundred times a hundred makes ten thousand days and more, about thirty years.

**2. Advection.** On a sandy beach nobody has to wait thirty years. Waves and tides push seawater through the sand, and it brings its oxygen along.[^auer2025_eq] Flowing water carries everything dissolved in it:

$$
F_{\text{adv}} = \phi u C
$$

Here $u$ is the speed of the water in the pores. Under a quiet sea floor it is mostly slow burial: new particles settle on top, and the mud sinks away from the surface together with its water.[^solids8] In an aquifer it is groundwater flowing between the grains.

Put both fluxes into the balance:

$$
\frac{\partial (\phi C)}{\partial t} = \frac{\partial}{\partial x}\left(\phi D_s \frac{\partial C}{\partial x}\right) - \frac{\partial (\phi u C)}{\partial x} + \sum R_i
$$

It looks fearsome, but you have already met every piece. Read the right side as a list of things that can happen: diffusion spreads the substance, water carries it along, reactions make it or use it up. The left side says what this does to the stock. This is the reaction-transport equation.

## Start with one species

Let us set up an experiment. Imagine dark mud with water in all its pores. The water above always has the same concentration of oxygen, $C_0$. The bottom of the layer, at depth $L$, is sealed. At the start there is no oxygen inside at all. And let the mud use oxygen by the simplest rule we can think of: twice as much oxygen, twice as fast.[^zero8] In each cubic meter of porewater $kC$ disappears per second. With constant $\phi$ and $D_s$ and no flow, the balance becomes

$$
\frac{\partial C}{\partial t}=D_s\frac{\partial^2C}{\partial x^2}-kC.
$$

How far can oxygen spread before the mud has used up a good share of it? The constant $k$ is a clock. Take $k=10^{-5}$ s$^{-1}$: its characteristic time $1/k$ is 100,000 seconds. We have met that number before. It is about the time oxygen needs to diffuse one centimeter.

That is no accident, it is the way to find the answer. Call the distance $\ell$ and set the two times equal, $\ell^2/D_s = 1/k$. Then

$$
\ell=\sqrt{\frac{D_s}{k}},
$$

and with our numbers $\ell$ is that same centimeter.[^shape8] If the mud uses oxygen faster, the length shrinks. How much oxygen is left three such lengths down?

Take a layer 3 cm thick, four fifths of it water, and hold the surface at 0.2 mol/m³, that is, 200 µM. In the picture follow the dashed curve down to the sealed bottom.

![Calculated. Oxygen spreads into the mud. After 11.6 days the curve lies on the dashed steady solution. Both are shown at the centers of the numerical cells. The horizontal axis gives concentration in porewater.](../courses/modeling-guide/figures/en/oxygen-depth-profiles.png){#fig-oxygen-worked-profile}

About a tenth is left there, 19.87 µM. Once the curve has settled, the layer takes in 1.376 mmol of oxygen per square meter each day. Where does it all go? Not through the bottom, that is sealed. Once the stock has stopped growing, the mud must use up every bit that comes in.

Now here is a puzzle. Two layers of mud have exactly the same steady oxygen curve. Yet one of them uses twice as much oxygen as the other. How can that be, and what would you measure to tell them apart?

In the second layer we doubled both $k$ and $D_s$. The mud uses oxygen twice as fast, and it is delivered twice as easily. The curve depends only on the ratio of the two, and the ratio has not changed. You could spend all day measuring oxygen at more and more depths and never see a difference. So measure what crosses the surface: 1.376 mmol per square meter a day in one layer, 2.751 in the other. A separate measurement of $D_s$ would also settle it, and so would watching how fast the curve takes shape.

::: {.content-visible when-format="html:js"}
Now change the layer yourself. Double $k$, and the curve pulls toward the surface. Double $D_s$ as well, and it returns to the dashed original. Look at how much oxygen enters the mud now.

::: {model="oxygen"}
:::
:::

There is a first answer to what a curve can tell us. It shows how delivery and use compare. It does not show how large either of them is.

## What reacts: rate expressions

In our layer, twice as much oxygen meant twice the rate. Real microbes will not follow that rule for long. What if they already have all the oxygen they can use, and are running out of food?

Think of a microbe that breathes oxygen as it feeds. Three questions set its pace.

**1. How much can the cells do at best?** Multiply the biomass in a given volume, $[B]$, by the most that a unit of biomass can process per second. That is their capacity, $k_{\max}[B]$.

**2. Do they get both ingredients?** Food supplies electrons, oxygen accepts them. Remember the enzyme of Chapter 4: at a substrate concentration of $K_m$ it runs at half its top speed.[^michaelis1913_eq] Give food and oxygen each such a half-way mark. If both sit exactly at their marks, half times half leaves a quarter of the capacity. That is the dual-Monod model. It finds the fraction of top speed for food and for oxygen separately and multiplies the two, and its $K_m$ values describe a whole population, not a single enzyme.[^thullner2007]

**3. Is there energy to spare?** Of the energy that respiration releases, a cell stores part in ATP. If storing takes all of it, nothing is left to drive the reaction forward, and the net rate falls to zero even in the midst of plenty.[^jin2003_eq] The factor $F_T$ takes care of that.

Read the whole formula from left to right. Capacity comes first. Then a fraction for food, the electron donor (TED), and one for oxygen, the acceptor (TEA). Last, $F_T$, for the energy to spare.

$$
r=k_{\max}[B]\,\frac{[\mathrm{TED}]}{[\mathrm{TED}]+K_{m,\mathrm{TED}}}\,
\frac{[\mathrm{TEA}]}{[\mathrm{TEA}]+K_{m,\mathrm{TEA}}}\,F_T
$$

This one rate $r$ then enters the balance of every substance the reaction touches, with a minus for what it uses and a plus for what it makes. If each round of the reaction takes two molecules of something, the rate counts twice there.[^sign8]

## Coupling: one organism's waste is another's substrate

So far oxygen had the mud to itself. But look what happens when a microbe uses one mole of sulfate. One mole of sulfide appears. The same rate has gone into two balances.

Follow the sulfide. It wanders through the pores until it meets dissolved iron, and the two of them form iron sulfide, the mineral that turns mud black. Is there enough iron to catch it all? That depends on other microbes, which free iron from grains of rust. And they compete with the sulfate reducers for the same food. So the sulfide depends on the iron, the iron on the food, and the food on the sulfate reducers we started with.

Solve one of these balances, go on to the next and never look back, and you miss this loop. So you write one for each substance and bring them all into agreement, at every depth and at every step in time. That is what reaction-transport models do.[^steefel2005] By the 1990s such models already followed carbon, oxygen, nitrogen, sulfur, iron and manganese through one column of mud.[^vancappellen1996_eq] And what comes out? Curves: concentration against depth. The same kind of thing a probe brings back from the bay.

## The porewater profile, explained

Now we can go back to the three curves, one at a time.

**Oxygen.** Return to the Aarhus cores, and this time watch the reading just before the probe enters the mud. In the thin film of still water there, oxygen can move only by diffusion. From the slope the researchers could work out how much went in. When the spring bloom of 1988 sank to the bottom, the flux rose from 345 to 504 µmol per square meter per hour. Yet over the year as a whole it changed surprisingly little, because two causes pulled it in opposite directions. In summer the mud could use oxygen faster, but the water had less to offer: in September it held as little as 23% of what it could take up from the air.[^rasmussen1992_eq]

So much for the slope in the water. How busy was the thin layer itself? Here the authors fitted a model to the curves inside the mud, for two periods: late summer, when the layer was 1.3 mm thick, close to its minimum of 1.2, and the following March, when it reached 5.1 mm.

![Data. Mud from Aarhus Bay at two times of the year. The blue bands show on one scale how deep the probe still found oxygen. The authors worked out the use per hour from the oxygen curves. Source: [Rasmussen and Jørgensen 1992, Table 3](https://www.int-res.com/articles/meps/81/m081p289.pdf#page=13).](../sources/img/ch8_aarhus.png){#fig-aarhus}

Start on the left. In late summer the mud under one square meter held just 45 µmol of oxygen. The model gives an hourly use of 460 µmol. So the whole stock was turned over in a tenth of an hour, six minutes. In March the use was only 260 and the stock was far larger, so the same thing took more than two hours. The thin layer was the busier one, and it lived on the oxygen arriving at that very moment.

So did less oxygen enter the mud in late summer? In the steady model more did, though the water held less. The inflow from above matches the rate of use, and the mud was using oxygen faster. The thickness of the layer alone would never have told us.

Even the slope does not tell everything. When the researchers sealed the cores and watched the oxygen in the water disappear, more was gone than diffusion could account for, 45% more on average.[^rasmussen1992_eq] Bacteria are not the only ones at work in the mud: animals breathe too, and they pump water through their burrows. And what the bacteria take does not all go into breaking down organic matter; some of them use it to oxidize sulfide.[^oxygen_sinks_eq]

**Sulfate.** Find the yellow curve in the first sketch of the chapter. It reaches much deeper than the blue one. Seawater holds far more sulfate than oxygen, about 28 mmol/L.[^millero2013] That alone does not tell us how fast it is used. To see how sulfate is used, look at the way the curve bends.

Suppose the mud is even, its water stands still and the curve no longer changes. Then the faster the concentration falls with depth, the larger the flux. Run a finger down the yellow curve. Near the top every small step down carries it far to the left; lower down the same step hardly moves it sideways. So more sulfate arrives from above than leaves below, and the difference is used up on the way. Along a straight stretch the slope would be the same at both ends, and as much would leave as arrives. Near its lower end the curve is almost vertical, and there is almost no net flow.[^curvature8]

**Methane.** In our sketch it comes from below, where the sulfate has run out and other microbes make methane. It spreads upward, and on the way it meets the sulfate. How deep? That our sketch cannot say, so it is time to stop drawing and start calculating.

Take the upper four meters of an imagined sea floor. Each year, every square meter receives 1 mol of slowly decaying organic carbon. At the surface, sulfate stays at 28 mmol/L and methane at zero. At four meters diffusion stops, but burial still carries grains and water deeper. Three reactions share the balance. While there is plenty of sulfate, sulfate reducers take most of the carbon. As it runs short, more and more goes to the methane makers. And where methane meets sulfate, the two are used up together.[^coupled_ch8]

![Calculated. Sulfate and methane for three supplies of organic carbon: 0.5, 1 and 2 mol per square meter per year. The dashed line marks the depth where the two concentrations are equal. A few centimeters around it methane oxidation is fastest. The parameters are illustrative, and oxygen is not part of the calculation.](../sources/img/ch8_coupled_profiles.png){#fig-coupled-profiles}

In the middle panel the curves cross at about 90 centimeters. At the start of the chapter we could move the crossing by stretching a scale. This one marks the depth at which the two concentrations really are equal, and the balances put it there. Methane is oxidized fastest close by, within a few centimeters.

Now we can ask what moves this zone. Double the supply of organic matter, and it climbs to about 35 centimeters. The mud uses almost twice as much sulfate, and all of it has to come from above, nearly all by diffusion. Over the first centimeter sulfate now drops by 0.94 mmol/L instead of 0.47, and it runs out nearer the surface. Halve the supply instead, and sulfate stays above methane through all four meters.

And how much of the methane gets out? When the supply doubles, almost all the extra carbon goes to the methane makers, and they produce three times as much. On its way up nearly all of this methane is oxidized, and that is what uses the extra sulfate. Less than one percent reaches the water above. The share even falls, from about 0.09 to 0.06 percent. Does that make the sea floor a smaller source? No. A smaller share of a much larger amount: each square meter now releases about 0.46 mmol of methane a year, twice the 0.23 of the middle case.

Almost all of this escaping methane is made in the top few centimeters, where the sulfate slows the methane makers but does not quite stop them. Methane from the depths hardly gets past the sulfate. How much depends on that guard? Switch off methane oxidation in the middle case. More than nine tenths of the methane made then gets out, 95 mmol per square meter a year instead of 0.23. Calculations of this kind have been used to estimate how much methane leaves real continental margins.[^dale2008_eq]

Our four meters are imaginary. We chose the supply, the speed of decay and the speed of burial. If the carbon decayed twice as fast, the crossing in the middle case would vanish from the picture. There is no oxygen in the calculation, which could oxidize some of the methane at the very top, and there are no gas bubbles: we assume a few hundred meters of water overhead, enough to keep the methane dissolved.

::: {.content-visible when-format="html:js"}
Move the zone yourself. Double the supply of carbon and compare the last two numbers: more methane reaches the water, yet it is a smaller share of what is made. Then press "Back to the chapter's values" and switch off methane oxidation.

::: {model="methane"}
:::
:::

::: {.content-hidden when-format="html:js"}
In the [online chapter](https://pycckuu.github.io/the-book/chapters/08-the-equation.html) you can change both calculations, oxygen and methane, and watch the curves move.
:::

We could say what share of the methane escaped because we knew how much had been made in the mud. What if all we ever see is the water that comes out?

## Let the water move

Pack a meter of tubing with sand and run water through it. For the first 20,000 seconds add a dissolved substance to the water. Then go back to clean water, and do not touch the pump.

When the clean water comes on, hardly anything has reached the far end. Then the concentration there rises, reaches a peak and falls again. The pulse has spread out on the way: some of it took quick paths through the sand, some lagged behind, and diffusion blurred it further. In the calculation one coefficient, $D_L$, stands for all this spreading.[^column8]

Take two samples at the outlet, one while the concentration is rising, one while it is falling. We choose the moments so that both read about the same, 13% of what we fed in. Now run it all again, but with a reaction that uses up the substance. Which of the two samples will change more?

![Calculated. Each row shows the pulse along the same meter of sand, with time counted from the start. The bars on the right give the concentration at the outlet. Compare first the two dashed bars with each other, then the two solid ones. 100% is the concentration of the solution we fed in.](../sources/img/ch8_pulse.png){#fig-moving-pulse}

The early sample drops to about 8%, the late one to 4%. Whatever arrives late has been on the road longer, and the reaction has had more time to work on it. So it cuts more from the tail of the pulse than from its front. Even the peak comes earlier now, after about 79,000 seconds instead of 87,000. Did the water speed up? No. The pump runs as before.

The peak is lower, too, but that alone does not prove a reaction, because spreading can also lower a peak. What spreading cannot do is make any of the substance disappear. So to know how much was really used up, collect all the water that comes out, and check what is left in the sand. We fed in 60 mmol for each square meter of the tube's cross-section. In the first run practically all of it came out in the end. In the second only about 24 mmol did, next to nothing was left inside, and so 36 mmol had turned into something else. Into what? The balance does not say. We would have to go and look for the product.

## One equation, all scales

Our balance has served for mud and for a tube of sand. Let us try it in two more places, under the ground and at sea.

Suppose we took our column, buried it in an aquifer and pulled away the tube. What would we miss first?

The walls. As long as we had them, we knew where to wait for whatever the water carried. In an aquifer part of it can slip past the well on either side. Before we blame a reaction for what is missing, we have to find out where the water went.

The ocean never had any walls, so there we have to draw the boundary ourselves. Draw it around a patch of water. A current carries carbon out of it, and we book that as a loss. Then draw the boundary around the whole ocean. The same current now only shifts carbon from one part of our account to another. But the carbon that crosses the sea surface still counts.

The questions are always the same. How much came in, how much went out, what did the reactions do, and how much stayed? What changes with the scale is how you get the numbers: from a slope in still water, from the speed of groundwater, from a current at sea. Even in the next bay along the coast you would have to check the flow and the rates again, and test the forecast on measurements you had not used to make it.[^boudreau1997]

## What we sacrificed

Come back to the mud once more. Two of our assumptions can be tested without leaving the laboratory.

**1. What if we wait?** Let the mud run out of food, then bring it back. In our rate equation the microbes go to work at once, as if they had never stopped. Living cells may need time to make the right enzymes, or to wake from dormancy.[^stolpovsky2011_eq] Try to predict the first hours after the supply comes back. That is a much harder test than matching the old curve.[^aim8]

**2. What if we move sideways?** Lower two oxygen probes to the same depth. One passes close to a scrap of food. The other just misses a burrow. Will they agree?

![Schematic. Microbes feeding on the particle draw down the oxygen around it. Water flowing through the burrow brings oxygen in from the side. Follow the dashed line from the two tips to the curve: our model has room for only one value at this depth. The curve is illustrative. The two effects were studied separately. Source: [Mügler et al. 2012](https://doi.org/10.1016/j.gexplo.2011.07.008).](../sources/img/ch8_neighbours.png){#fig-neighbours}

The probes disagree, but our calculation gave each depth only one concentration. To follow oxygen through the wall of a burrow we could keep the same balance and add a direction, sideways. But then we would have to know where the burrow goes and how the water moves in it.[^neighbours8]

Rasmussen and Jørgensen knew that one curve is not the mud. Each time they came back from the bay they measured six cores, and in every core four curves at different spots.[^rasmussen1992_eq] When they reached the bottom of one, they drew the probe out, moved it a little to the side, and began again.

## Takeaway

What can a curve tell us? Three answers, and each needs something measured besides the curve.

1. **How delivery and use compare, but not how large they are.** Two layers with the same curve can differ twofold in the oxygen they use. Measure the flux as well. Of the two layers compared in Aarhus Bay, the thinner was the busier.
2. **Where something is used up, but not by whom.** For steady diffusion in a uniform layer, a change of slope reveals net production or consumption. How deep methane meets sulfate follows from the balances of both, solved together, and the crossing moves when the supply of food changes.
3. **What came out, but not what was lost on the way.** A lower peak may only be a wider one. Count what came in, what went out and what stayed. Only then does the difference belong to a reaction.

The balance itself is the same everywhere, from a pore to an ocean: what comes in, minus what goes out, plus what the reactions make, minus what they use, is what the stock gains.

Now try it yourself. At what depth does oxygen fall to 5% of its concentration at the surface? In [Modeling](https://pycckuu.github.io/the-book/modeling-en.pdf), work it out for a layer with a closed bottom. Then let the water move and follow a pulse to the outlet. You can use a spreadsheet for both. The worked answers are at the back.

[^rasmussen1992_eq]: Hanne Rasmussen and Bo Barker Jørgensen, "Microelectrode Studies of Seasonal Oxygen Uptake in a Coastal Sediment: Role of Molecular Diffusion," *Marine Ecology Progress Series* 81 (1992): 289-303, [doi:10.3354/meps081289](https://doi.org/10.3354/meps081289): methods pp. 290-291, depths and bottom water pp. 295-296, total and diffusive uptake pp. 296-297 and 300, spring flux and Table 3 p. 301. In the abstract the 1.2 mm stands under "summer"; the results place it in spring and early fall. [@RasmussenJorgensen1992]

[^knittel2009]: Katrin Knittel and Antje Boetius, "Anaerobic Oxidation of Methane: Progress with an Unknown Process," *Annual Review of Microbiology* 63 (2009): 311–334. [@Knittel2009]

[^berner1980]: Robert A. Berner, *Early Diagenesis: A Theoretical Approach* (Princeton University Press, 1980). The conservation equation framework for sediment geochemistry. [@Berner1980Early]

[^volume8]: Each term is in mol per cubic meter of sediment per second. A rate given per cubic meter of porewater has to be multiplied by $\phi$ first.

[^fick1855]: Adolf Fick, "Ueber Diffusion," *Annalen der Physik* 170 (1855): 59–86. [@Fick1855]

[^convention8]: Some authors fold the porosity into the diffusion coefficient. Mix the two conventions, and porosity is counted twice. See Boudreau (1997). [@Boudreau1997Diagenetic]

[^ligregory1974]: Yuan-Hui Li and Sandra Gregory, "Diffusion of Ions in Sea Water and in Deep-Sea Sediments," *Geochimica et Cosmochimica Acta* 38 (1974): 703-714. The value differs from substance to substance and grows with temperature; for many ions in cold mud it is several times smaller. [@LiGregory1974]

[^auer2025_eq]: F. Auer et al., "Extensive Oxygen Consumption in the Intertidal Infiltration Zone of Beach Aquifers: The Impact of Seasonal Input, Filtration Efficiency, and Morphodynamics," *Journal of Geophysical Research: Biogeosciences* 130 (2025): e2024JG008291. [@Auer2025]

[^solids8]: Grains have their own velocity $w$ and fill the share $1-\phi$ of the volume. In mud that is being compacted they sink faster than the water between them. See Berner (1980). [@Berner1980Early]

[^zero8]: The Aarhus cores followed another rule in winter: a constant rate throughout the layer with oxygen, whatever the concentration (Rasmussen and Jørgensen 1992). We take the proportional rule because it is easy to follow. In both cases the depth is set by supply against use.

[^shape8]: The steady solution for this layer is $C_*(x)=C_0\cosh((L-x)/\ell)/\cosh(L/\ell)$. The hyperbolic cosine makes the slope zero at the sealed bottom. If $L$ is much larger than $\ell$, the curve near the surface is close to an exponential. The concentration never quite reaches zero, so a reported penetration depth needs a stated detection limit: a probe that notices 1 µM would find oxygen all the way down here. [Section D.6](../appendices/d-math-without-pain.md) derives this profile step by step.

[^michaelis1913_eq]: Leonor Michaelis and Maud Menten, "Die Kinetik der Invertinwirkung," *Biochemische Zeitschrift* 49 (1913): 333–369. [@Michaelis1913]

[^thullner2007]: Martin Thullner, Pierre Regnier, and Philippe Van Cappellen, "Modeling Microbially Induced Carbon Degradation in Redox-Stratified Subsurface Environments: Concepts and Open Questions," *Geomicrobiology Journal* 24 (2007): 139--155. Comprehensive treatment of dual-Monod kinetics and biomass dynamics in redox-stratified systems. [@Thullner2007]

[^jin2003_eq]: Qusheng Jin and Craig M. Bethke, "A New Rate Law Describing Microbial Respiration," *Applied and Environmental Microbiology* 69 (2003): 2340-2348, equations 6 and 11. With $f=-\Delta G_r-m\Delta G_p$ the factor is $F_T=1-\exp[-f/(\chi RT)]$, where $m$ is the ATP made per reaction, $\Delta G_p$ the free energy it costs per mole, and $\chi$ depends on the mechanism. It is zero at $f=0$, not at $\Delta G_r=0$. The two calculations in this chapter do not use it. [@Jin2003]

[^sign8]: For substance $j$ the term is $R_j=\nu_j r$ if $r$ is given per volume of sediment, or $\phi\nu_j r$ if it is given per volume of porewater. The coefficient $\nu_j$ comes from the balanced reaction, negative for what is used and positive for what is made. The $k_{\max}$ here, per unit of biomass, is not the $k$ of the oxygen layer.

[^steefel2005]: Carl I. Steefel, Donald J. DePaolo, and Peter C. Lichtner, "Reactive Transport Modeling: An Essential Tool and a New Research Approach for the Earth Sciences," *Earth and Planetary Science Letters* 240 (2005): 539–558. [@Steefel2005]

[^vancappellen1996_eq]: Philippe Van Cappellen and Yifeng Wang, "Cycling of Iron and Manganese in Surface Sediments: A General Theory for the Coupled Transport and Reaction of Carbon, Oxygen, Nitrogen, Sulfur, Iron, and Manganese," *American Journal of Science* 296 (1996): 197--243. A landmark multicomponent reaction-transport model for redox-stratified sediments. [@VanCappellen1996]

[^oxygen_sinks_eq]: Laurine D. W. Burdorf et al., "Electrogenic Sulfur Oxidation by Cable Bacteria in Two Seasonally Hypoxic Coastal Systems," *Estuarine, Coastal and Shelf Science* 297 (2024): 108615; Hannah Beck and Kanchan Maiti, "The Importance of Fauna-Mediated Sediment O2 Consumption in the NGOM Hypoxic Zone," *Frontiers in Marine Science* 12 (2025): 1532999. Attribution depends on the study design and its assumptions. [@Burdorf2024; @BeckMaiti2025]

[^millero2013]: Seawater concentrations from Frank J. Millero, *Chemical Oceanography*, 4th ed. (CRC Press, 2013). [@Millero2013]

[^curvature8]: For steady diffusion with a constant coefficient, $D_s\,\partial^2C/\partial x^2=q$, where $q$ is the rate of use per volume of porewater. Flowing water, changing porosity, burrows or a profile still on the move alter this reading. See Berner (1980). [@Berner1980Early]

[^coupled_ch8]: Sulfate limitation and the methane oxidation constant follow Yifeng Wang and Philippe Van Cappellen, "A Multicomponent Reactive Transport Model of Early Diagenesis: Application to Redox Cycling in Coastal Marine Sediments," *Geochimica et Cosmochimica Acta* 60 (1996): 2993–3014, Table 3. Diffusion coefficients at 4 °C come from Niels Iversen and Bo Barker Jørgensen, "Diffusion Coefficients of Sulfate and Methane in Marine Sediments: Influence of Porosity," *Geochimica et Cosmochimica Acta* 57 (1993): 571–578, corrected here for tortuosity. Appendix B links the model and its saved results. [@WangVanCappellen1996; @IversenJorgensen1993]

[^dale2008_eq]: A. W. Dale, Philippe Van Cappellen, D. R. Aguilera, and Pierre Regnier, "Methane Efflux from Marine Sediments in Passive and Active Margins: Estimations from Bioenergetic Reaction-Transport Simulations," *Earth and Planetary Science Letters* 265 (2008): 329--344. [@Dale2008]

[^column8]: The column starts with clean water. Porosity $\phi=0.30$, water speed in the pores $u=10^{-5}$ m/s, $D_L=10^{-6}$ m²/s including molecular diffusion. The balance is $\partial C/\partial t=D_L\,\partial^2C/\partial x^2-u\,\partial C/\partial x-kC$ with $k=0$ in the first run and $10^{-5}$ s$^{-1}$ in the second. The feed holds 1 mol/m³; at the inlet we prescribe the total flux, at the outlet the concentration gradient is zero and the water carries the substance out. On the difference between the concentration in the pores and in the outflow see van Genuchten and Parker (1984). A coarse grid can spread the pulse by itself; Appendix B and the Modeling volume give the checks. [@vanGenuchtenParker1984]

[^boudreau1997]: Bernard P. Boudreau, *Diagenetic Models and Their Implementation* (Springer, 1997). The definitive reference on implementing reaction-transport models for sediment diagenesis, including detailed treatment of tortuosity corrections, boundary conditions, and numerical solution methods. [@Boudreau1997Diagenetic]

[^stolpovsky2011_eq]: Konstantin Stolpovsky et al., "Incorporating Dormancy in Dynamic Microbial Community Models," *Ecological Modelling* 222 (2011): 3092--3102. [@Stolpovsky2011]

[^aim8]: We gave rates to the microbes, but no goal: nothing in the equations tells them to grow as much as possible. Chapter 9 asks whether getting by is enough.

[^neighbours8]: Mügler and colleagues put a pellet of fish food in one place of a homogenized sediment and an artificial burrow, flushed with aerated seawater, in another. A two-dimensional model reproduced the differences between neighboring spots. [@Mugler2012]
