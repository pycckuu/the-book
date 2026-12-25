---
title: "Modeling the Invisible"
---

Rasmussen and Jørgensen spent a year measuring oxygen in mud from Aarhus Bay in Denmark. In winter it reached 5.1 mm below the surface. In summer it reached only 1.2 mm.[^rasmussen1992_eq] Did less oxygen arrive in summer? Did the mud use it up faster? Could it have been both?

Now follow oxygen, sulfate and methane down through an imagined sediment, in the sketch below. Depth increases down the page, and each substance has its own horizontal scale. Stretch the scale for methane, and the point where its curve crosses the sulfate curve moves. Redrawing the graph has not moved a single molecule. What would it take to move the zone in the mud where sulfate and methane meet?

![Schematic. The curves are smooth functions, not measurements or solutions of a reaction-transport balance, so their curvature does not show where a substance is produced or consumed. Each has its own relative scale. The point where sulfate and methane cross illustrates a transition; it does not locate a measured sulfate-methane transition.](../sources/img/ch8_porewater_profile.png){#fig-porewater-profile}

Biology offers a familiar explanation for that zone: anaerobic oxidation of methane by archaea associated with sulfate-reducing bacteria. One balanced net reaction is:

$$
\text{CH}_4 + \text{SO}_4^{2-} \longrightarrow \text{HCO}_3^- + \text{HS}^- + \text{H}_2\text{O}
$$

Knowing the organisms and the reaction gives us part of the story. For a measured core, though, we still need to explain the *shape* of the curves: why oxygen drops fast and sulfate drops slowly, why methane rises from below, and why the transition sits here rather than somewhere else. Naming a metabolism does not settle those questions. We need to follow the material as well as the organisms.

Let us follow the material through a small volume of sediment. Track what enters, what leaves, and what is produced or consumed inside. That bookkeeping turns a porewater profile into a quantitative story.

Written once and applied species by species, the same conservation law lets us ask: How far would the boundary move if organic matter delivery doubled? How much methane escapes if transport outruns biology?

One equation is enough to begin.

## Conservation: the framework for the model

Every model in this book -- every profile, every flux, every prediction -- rests on a single principle: **mass is conserved**.[^berner1980] Whatever enters a volume of sediment must either leave it, react within it, or accumulate. There are no other options.

Picture a thin slab of sediment at depth $x$, with thickness $\Delta x$. We will keep track of one dissolved species. Its porewater concentration is $C$; its amount per unit volume of bulk sediment is $\hat{C}=\phi C$, where $\phi$ is the water-filled porosity. The balance records how quickly that bulk concentration changes:

$$
\frac{\partial \hat{C}}{\partial t} = -\frac{\partial F}{\partial x} + \sum R_i
$$

Three terms. Each one does exactly one job. Here $\hat{C}$ is in mol per cubic meter of bulk sediment, $F$ in mol per square meter of sediment per second, and each $R_i$ in mol per cubic meter of bulk sediment per second. A porewater rate must be multiplied by porosity before it enters this bulk balance.

**The left side** ($\partial \hat{C} / \partial t$) is the rate of accumulation. If the concentration in the slab is increasing, this term is positive. If it is decreasing, this term is negative. At steady state -- when the profile is not changing with time -- this term is zero.

**The first term on the right** ($-\partial F / \partial x$) compares what enters with what leaves. $F$ is the flux: the amount of the species passing through a unit area per unit time. With no reactions, the slab gains material when more flows in from above than flows out below, and loses it when more leaves than enters. The mathematical name is the negative divergence of flux. The minus sign and the derivative perform the comparison for us.

**The second term** ($\sum R_i$) is the sum of all reactions that produce or consume the species. A reaction that produces the species contributes a positive $R_i$. A reaction that consumes it contributes a negative $R_i$. If there are multiple reactions acting on the same species -- which there always are -- you add them all up.

That is the entire equation. It says: the rate of change equals what comes in minus what goes out, plus what is produced minus what is consumed. It is an accounting identity, nothing more, nothing less.

![Schematic. The thin slab, magnified. Dots are the dissolved substance. Depth $x$ increases downward, and a downward flux $F$ is positive. Here more flows in than out; whether the stored amount grows also depends on the reactions. Grains, dots, and arrow widths are illustrative.](../sources/img/ch8_sediment_slab.png){#fig-sediment-slab}

Suppose more oxygen enters the slab from above than leaves below. Must its inventory grow? Only if reactions use up less than the difference. When they use exactly that much, the inventory holds steady while oxygen keeps arriving and reacting.

The ledger is in place. Now we need to find out how material crosses the slab and what happens to it inside.

## What moves: transport

Material can cross the slab because a concentration gradient drives diffusion or because flowing water carries it along. In most sediment and groundwater settings, these give the two components of the flux $F$: diffusion and advection.

**Molecular diffusion** moves dissolved species down their concentration gradients. The flux is:

$$
F_{\text{diff}} = -\phi \cdot D_s \cdot \frac{\partial C}{\partial x}
$$

where $\phi$ is porosity (the fraction of the sediment that is porewater), $D_s$ is the effective diffusion coefficient in the sediment (smaller than in free water, because the pore network is tortuous), and $C$ is the porewater concentration. The minus sign means stuff moves from high concentration to low. This is Fick's first law, applied to a porous medium.[^fick1855] Here $D_s$ includes the tortuosity correction, but not the separate porosity prefactor already present in the flux. Some conventions absorb porosity into a bulk diffusion coefficient; mixing the two conventions would count porosity twice.[^boudreau1997]

How long does that journey take? For diffusion over a distance $L$, a useful timescale is:

$$
\tau_{\text{diff}} \sim \frac{L^2}{D_s}
$$

For $D_s \approx 10^{-5}$ cm$^2$/s (a typical value for ions in sediment[^ligregory1974]) and $L = 1$ cm, $\tau \approx 10^5$ seconds -- about a day. For $L = 1$ m, $\tau \approx 10^{9}$ seconds -- about 30 years. Diffusion acts quickly over millimeters and can take decades over meters. This scaling compares distances, but it does not set a universal depth of biological activity. Supply, consumption and boundary conditions must be considered together. Permeable beaches provide a useful counterexample to transferring a diffusion-only picture without checking flow.[^auer2025_eq]

**Advection** moves material with the flowing medium. For dissolved species, the flux is:

$$
F_{\text{adv}} = \phi \cdot u \cdot C
$$

where $u$ is the porewater velocity. For solid species (organic particles, minerals, biomass), the corresponding flux uses the solid-phase velocity $w$ and the solid fraction $(1 - \phi)$.[^berner1980] The distinction between porewater and solid velocities is critical in compacting sediments, where the solid framework moves downward faster than the interstitial fluid.

In a typical marine sediment, advection is burial: the continuous rain of particles from the water column buries the sediment column downward, carrying porewater and solid phases with it. In groundwater systems, advection is groundwater flow, driven by hydraulic gradients.

The total flux combines both:

$$
F = -\phi \cdot D_s \cdot \frac{\partial C}{\partial x} + \phi \cdot u \cdot C
$$

Plug this into the conservation equation and you get:

$$
\frac{\partial (\phi C)}{\partial t} = \frac{\partial}{\partial x}\left(\phi D_s \frac{\partial C}{\partial x}\right) - \frac{\partial (\phi u C)}{\partial x} + \sum R_i
$$

Read the right side as a list of actions: diffusion spreads material, advection carries it along, and reactions produce or consume it. The left side records the resulting change in what is stored. This is the reaction-transport equation for a dissolved species in a porous medium. The notation has grown, but the ledger has not changed.

## Start with one species

Before coupling an ecosystem, let us set up an experiment we can follow from the start. Imagine a dark, fully saturated sediment. Hold oxygen at $C_0$ at the surface and allow no flux through the lower boundary at depth $L$. Let depth $x$ increase downward, and keep porosity $\phi$ and diffusivity $D_s$ constant. There is no oxygen in the interior when we turn on the surface supply at $t=0$. Which steady oxygen profile follows from these boundaries and the sink we choose below?

For this teaching example, let the porewater consumption rate be $q=kC$, where $k$ has units s$^{-1}$. The bulk sink is then $R=-\phi kC$:

$$
\frac{\partial(\phi C)}{\partial t}
=\frac{\partial}{\partial x}\left(\phi D_s\frac{\partial C}{\partial x}\right)-\phi kC.
$$

With constant porosity, $\partial C/\partial t=D_s\partial^2C/\partial x^2-kC$. At steady state the solution is:

$$
C_*(x)=C_0\frac{\cosh((L-x)/\ell)}{\cosh(L/\ell)},\qquad
\ell=\sqrt{\frac{D_s}{k}}.
$$

The length $\ell$ compares diffusive delivery with consumption. More rapid consumption makes the profile thinner. In a deep domain it approaches an exponential near the surface. At a finite sealed lower boundary, its concentration gradient falls to zero. Oxygen approaches low values without an exact zero at finite depth; a reported penetration depth needs a stated detection threshold.

Use $L=0.03$ m, $D_s=10^{-9}$ m$^2$/s, $k=10^{-5}$ s$^{-1}$, $\phi=0.8$, and $C_0=0.2$ mol/m$^3$ of porewater. These are illustrative choices, not observations from a field site. They give $\ell=0.01$ m and a steady inward oxygen flux of about 1.376 mmol/m$^2$/day. The bottom still contains about 19.87 $\mu$M oxygen. A 1 $\mu$M threshold would not be crossed inside this chosen domain.

![Calculated. Oxygen at three saved times after the start, drawn at the numerical cell centers; concentration is per volume of porewater. The dashed line is the analytical steady solution for a layer of finite depth, evaluated at the same points, not averaged over cells and not an exact transient. After 11.6 days the two cannot be told apart at this scale. A curve that looks like zero on this scale does not prove that oxygen is exhausted.](../courses/modeling-guide/figures/en/oxygen-depth-profiles.png){#fig-oxygen-worked-profile}

At first, oxygen accumulates while diffusion feeds the surface layers and the sink consumes it. The profiles approach the dashed steady curve, where inward supply balances consumption. This calculation follows oxygen alone. The sulfate and methane in our opening sketch must wait until several species share the ledger.

Solving the equation correctly is one task. Choosing the right equation for a real core is another, and only observations from that core can settle it.

Here is a puzzle. Two versions of our slab have exactly the same steady oxygen profile, yet one consumes twice as much oxygen as the other. What would you measure to tell them apart?

In the second version we doubled both the diffusivity $D_s$ and the consumption coefficient $k$. The surface concentration, the porosity and the sealed bottom stayed the same. A steady profile depends only on the ratio $k/D_s$, and the ratio has not changed. You could spend all day measuring oxygen at more depths and never see a difference. Measure what crosses the surface instead: the same slope now carries twice the flux. An independent value of $D_s$ would also separate the two, and so would watching how fast the profile settles.

::: {.content-visible when-format="html:js"}
Now change the slab yourself. Double $k$, and the curve pulls toward the surface. Double $D_s$ as well, and it returns to the dashed original. Look at how much oxygen enters the mud now.

::: {model="oxygen"}
:::
:::

## What reacts: rate expressions

The reaction terms $R_i$ are where the biology enters the equation. In a sediment, the major reactions are microbially mediated: aerobic respiration, denitrification, manganese reduction, iron reduction, sulfate reduction, methanogenesis. Each one oxidizes organic matter (or hydrogen, or methane) using a different terminal electron acceptor.

We have solved one profile with a deliberately simple consumption law. Before we couple species, we need to choose how their reactions enter the same ledger. The earlier chapters gave us ways to ask how a rate responds to substrate supply and to the available driving force. Here we bring those expressions together. Each answers a different part of the question: how fast can the reaction proceed?

**Michaelis-Menten kinetics**[^michaelis1913_eq] for a reduced single-enzyme reaction, under suitable approximation conditions:

$$
r = V_{\max} \cdot \frac{[S]}{[S] + K_m}
$$

**Dual-Monod kinetics** for respiration limited by both electron donor and acceptor:

$$
r = k_{\max} \cdot [B] \cdot \frac{[\text{TED}]}{[\text{TED}] + K_{m,\text{TED}}} \cdot \frac{[\text{TEA}]}{[\text{TEA}] + K_{m,\text{TEA}}}
$$

where $[B]$ is biomass concentration. Electron donor (TED) and acceptor (TEA) are represented by a separable empirical product in this closure; independence is an assumption, not a result of the single-enzyme law.[^thullner2007] The retained $K_m$ labels denote half-saturation parameters on each stated substrate basis, not automatically enzyme constants.

**The thermodynamic factor** $F_T$ describes how a specified coupled energy balance can restrict net respiration. We must account for both energy released by the reaction and energy conserved by the cell.

For one published formulation, define the remaining drive $f=-\Delta G_r-m\Delta G_p$, where $m$ is the ATP conserved per reaction and $\Delta G_p$ is the phosphorylation free energy. The factor is:

$$
F_T=1-\exp\left(-\frac{f}{\chi RT}\right)
$$

Here $\chi$ reflects the reaction mechanism. All energies and stoichiometric quantities must use a consistent reaction basis. This expression reaches zero at $f=0$, not generally at $\Delta G_r=0$. Its application needs an explicit domain and treatment of regulation or reverse flux; it is not a universal sediment rate law.[^jin2003_eq] The oxygen teaching model above uses a first-order sink without a thermodynamic factor.

A rate expression for a microbially mediated reaction can then be written:

$$
r = k_{\max} \cdot [B] \cdot \frac{[\text{TED}]}{[\text{TED}] + K_{m,\text{TED}}} \cdot \frac{[\text{TEA}]}{[\text{TEA}] + K_{m,\text{TEA}}} \cdot F_T
$$

Kinetics times thermodynamics. Supply times demand times feasibility. Let $r$ denote reaction progress on a stated volume basis. The substrate-only expressions give a positive forward rate; with an energetic factor, the net rate may be signed. For species $j$, $R_j=\nu_j r$ when $r$ is per bulk sediment volume, or $R_j=\phi\nu_j r$ when it is per porewater volume. The stoichiometric coefficient $\nu_j$ is negative for a reactant and positive for a product. $V_{\max}$ and $k_{\max}[B]$ must have the units of $r$. A positive respiration rate is not itself a positive source of oxygen. The biomass-specific rate constant $k_{\max}$ is distinct from the oxygen pilot's first-order $k$.

## Coupling: one organism's waste is another's substrate

The oxygen example let us follow a single ledger. A real sediment does not stop at three independent species obeying three independent equations. Dozens of species are linked by shared reactions. A product of one reaction can become the reactant of the next.

When aerobic respiration consumes oxygen and organic carbon, it produces CO$_2$ and water. The CO$_2$ affects pH, which affects carbonate equilibria, which affects calcium concentrations. When sulfate reduction consumes sulfate and organic carbon, it produces sulfide. The sulfide reacts with dissolved iron to precipitate iron sulfide minerals. The iron came from the dissolution of iron oxides, which was mediated by iron-reducing bacteria, which were competing with sulfate reducers for the same organic carbon.

Every reaction feeds into every other reaction through the shared pool of chemical species. This coupling is what makes a sediment column behave like an ecosystem rather than a collection of independent reactions.

In the conservation equation, coupling appears naturally. Each species has its own equation, with its own transport terms and its own reaction terms. But the reaction terms for different species share parameters: the rate of sulfate consumption appears (with a stoichiometric coefficient) in both the sulfate equation and the sulfide equation. The rate of organic matter oxidation appears in the equations for oxygen, sulfate, methane, dissolved inorganic carbon (DIC), alkalinity, and ammonium. The equations are not independent. They are a coupled system, and they must be solved simultaneously.

This is what reaction-transport models do.[^steefel2005] Classic early-diagenetic models already used this strategy to couple carbon, oxygen, nitrogen, sulfur, iron, and manganese in a single redox-stratified sediment column.[^vancappellen1996_eq] They solve the coupled system -- all the conservation equations, all the transport terms, all the rate expressions -- simultaneously, in space and time. The output is a set of profiles: concentration as a function of depth (and time, if the system is not at steady state).

## The porewater profile, explained

Return to the sketch of oxygen, sulfate and methane. We can now read its three curves.

**Oxygen drops steeply** where net demand competes with resupply. Aerobic organic-matter respiration can contribute, but reduced inorganic compounds, sulfur oxidation linked to cable bacteria, and fauna can also matter. The O$_2$ profile alone does not apportion these sinks. A diffusion-only surface flux should be compared with diffusive oxygen uptake, rather than automatically equated with total chamber uptake.[^oxygen_sinks_eq] In the first-order example, a thin oxygen profile reflects the ratio $k/D_s$ and a stated boundary condition, not a unique biological mechanism.

So what thinned the oxygen layer in Aarhus Bay? Oxygen in the bottom water fell from full air saturation in winter to 23 percent of it in summer. The mud could potentially respire faster in summer, but less oxygen was there to respire. The two changes pulled in opposite directions, and the flow of oxygen diffusing into the mud varied little over the year.[^rasmussen1992_eq] The thickness of the layer alone would never have told us that.

**Sulfate declines gradually** in this sketch. Seawater sulfate can start at much higher concentrations than oxygen, but concentration alone does not establish a universally smaller rate constant for sulfate reduction. Both supply and net consumption shape a measured profile; the typical seawater concentrations provide context, not measurements represented by this drawing.[^millero2013] Under steady, constant-coefficient diffusion with a positive consumption rate $q$, the relation is $D_s C_{xx}=q$. Curvature can then constrain net consumption if $D_s$ is known. Advection, variable porosity, nonlocal exchange and changing concentrations alter that interpretation.[^berner1980]

**Methane rises from below** in the sketch, suggesting a deeper source such as methanogenesis in sulfate-depleted sediment. Methane diffuses upward, toward lower concentrations. At the sulfate-methane transition zone, it meets the descending sulfate, and the anaerobic oxidation of methane (AOM) consortium consumes both.[^knittel2009] In a measured profile, the width of the overlap zone can constrain reaction relative to transport, given actual concentrations, transport coefficients and boundary conditions. The graphical crossing in this sketch supplies none of those constraints. The classic AOM consortium illustrates a syntrophic partnership: archaea and bacteria associated in methane oxidation under a limited energy budget. This example does not establish an obligatory partnership for every methane-oxidation pathway.[^knittel2009] The same coupled reaction-transport logic has been used to estimate methane escape from passive and active continental margins, where small changes in bioenergetics or transport shift the seafloor methane flux substantially.[^dale2008_eq]

Now we can calculate the lower part of that picture. Take the upper four meters of an imagined marine sediment. Each year, every square meter receives 1 mol of slowly decaying organic carbon. At the surface, sulfate stays at 28 mmol/L, as in seawater, and methane at zero. At four meters diffusion stops, but burial still carries solids and porewater deeper. We look for the steady profiles. Three reactions share the ledger. While sulfate is plentiful, sulfate reducers take most of the carbon; as it runs short, more goes to methanogens. Where methane meets sulfate, anaerobic oxidation consumes both.[^coupled_ch8]

![Calculated. Sulfate and methane for three supplies of organic carbon: 0.5, 1 and 2 mol per square meter per year. Dashed lines mark the depth where the two concentrations are equal; methane oxidation is fastest within a few centimeters of it. The parameters are illustrative, and oxygen is not part of the calculation.](../sources/img/ch8_coupled_profiles.png){#fig-coupled-profiles}

In the middle panel, the two concentrations become equal at about 90 centimeters. This time nobody drew the crossing. The balances put it there.

Now take the question from the start of the chapter and double the supply of organic matter. The boundary climbs to about 35 centimeters. The sediment now consumes nearly twice as much sulfate. It can come only from above, almost entirely by diffusion, so the concentration falls more steeply with depth. Halve the supply instead, and sulfate stays above methane through all four meters.

When the supply doubles, almost all the extra carbon goes to methanogens, and methane production triples. How much of the methane escapes? In all three cases, less than one percent reaches the water above. From the middle case to the doubled one that share even falls, from about 0.09 to 0.06 percent. Does that make the sea floor a smaller source? No. Each square meter now releases about 0.46 mmol of methane a year, twice the 0.23 of the middle case. Nearly all of it is made in the top few centimeters, where sulfate slows the methanogens in our calculation but does not stop them. Oxygen, which could oxidize some of it there, is not part of the calculation. Methane from the depths hardly gets past the sulfate. Switch off methane oxidation in the middle case, and about nine tenths gets out. Porewater carries the rest below four meters.

These depths belong to our imagined sediment. We chose its carbon supply, decay rate and burial speed. Let the carbon decay twice as fast, and the boundary in the middle case disappears from the upper four meters. The calculation leaves out oxygen, sulfide and gas bubbles, and it assumes a few hundred meters of water overhead, enough pressure to keep the methane dissolved. A real core would need its own supply, transport and reaction rates.

::: {.content-visible when-format="html:js"}
Move the boundary yourself. Raise the supply of carbon and compare the last two numbers: more methane reaches the water, yet it is a smaller share of what is made. Then switch off methane oxidation.

::: {model="methane"}
:::
:::

::: {.content-hidden when-format="html:js"}
In the [online chapter](https://pycckuu.github.io/the-book/chapters/08-the-equation.html) you can change both calculations, oxygen and methane, and watch the profiles move.
:::

A measured profile can become a test of this bookkeeping. Transport and reactions together shape its gradients and curvature.

## Let the water move

In our oxygen calculation the water stood still. What changes when it flows through the pores? Imagine a different experiment: a short pulse of a dissolved substance enters a water-saturated column. Collect the water leaving the far end. A concentration curve rises, reaches a peak, and falls. This is a thought experiment, with synthetic results. What would its shape tell us?

Flow carries the substance forward. Different paths through the pore network spread it along the direction of flow. We represent that spreading, together with molecular diffusion, by one longitudinal coefficient $D_L$. This is a combined transport coefficient, distinct from the sediment diffusivity $D_s$ in the oxygen example. It does not include porosity.

Keep the same bookkeeping. Let $C$ be concentration per volume of porewater, $\phi$ the constant water-filled porosity, and $u$ the porewater velocity. The volumetric flow per bulk cross-sectional area, or Darcy flux, is $v_D=\phi u$. With $x$ increasing along the flow, the total solute flux is

$$
F=\phi\left(uC-D_L\frac{\partial C}{\partial x}\right).
$$

Allow an aggregate first-order loss $kC$ per volume of porewater. The bulk sink is $-\phi kC$, and, for these constant coefficients,

$$
\frac{\partial C}{\partial t}
=D_L\frac{\partial^2C}{\partial x^2}
-u\frac{\partial C}{\partial x}-kC.
$$

The equation needs an experiment around it. Our initially empty column receives a known total solute flux for a fixed time. We do not also fix the resident concentration at the inlet. At the exit, we set the dispersive gradient to zero while allowing flowing water to carry solute out. These are explicit finite-column closures, not universal boundaries for an aquifer.[^ad_boundary_ch8]

For the illustrative column, $L=1$ m, $\phi=0.30$, $u=10^{-5}$ $\mathrm{m\,s^{-1}}$, and $D_L=10^{-6}$ $\mathrm{m^2\,s^{-1}}$. Feed at $1$ $\mathrm{mol\,m^{-3}}$ of porewater for 20000 s. The conservative calculation exports almost all the input during a 600000 s observation window. With $k=10^{-5}$ $\mathrm{s^{-1}}$, about 39.76 percent leaves the column and about 60.24 percent is lost from the tracked parent substance; a small amount remains stored. These are calculated fractions of the supplied dose. They do not specify the products of that loss or represent removal measured in groundwater. The Modeling volume follows each amount separately.

The reactive outlet curve also peaks earlier. That does not mean the water flows faster: loss changes the weighting of the material that survives to leave. Nor does a lower peak establish consumption. Spreading alone can lower a peak while conserving the parent. We need the integrated export and the material still inside the column.

A numerical method can spread a pulse as well as transport it. Refining the spatial and time resolution helps distinguish that numerical effect from the physical spreading we chose to model. The Modeling volume gives the checks; Appendix B summarizes the governing balances and their assumptions.

[^ad_boundary_ch8]: M. Th. van Genuchten and J. C. Parker, "Boundary Conditions for Displacement Experiments through Short Laboratory Soil Columns," *Soil Science Society of America Journal* 48 (1984): 703-708. The paper distinguishes resident and flux concentrations and compares finite-column boundary formulations; it does not establish a universal aquifer boundary. [@vanGenuchtenParker1984]

## One equation, all scales

**The conservation framework does not change with scale.**

The same conservation principle that describes oxygen diffusing into a millimeter-thick surface layer of sediment describes sulfate declining over a meter of marine mud. The same principle, expressed through different transport operators (advection-dominated flow instead of diffusion-dominated), describes nitrate attenuation in a kilometer-scale aquifer plume. The same principle, with yet different operators (wind-driven mixing instead of molecular diffusion), describes CO$_2$ uptake by the global ocean.

$$
\frac{\partial \hat{C}}{\partial t} = -\frac{\partial F}{\partial x} + \sum R_i
$$

The accounting survives the change in scale; the model must change with the system. Between a sediment pore and the Southern Ocean, transport operators, boundary conditions, reaction closures and geometry differ. Changing a few coefficients does not turn a pore-scale model into an ocean model. Organisms, minerals and timescales differ too. In each setting, we still account for what enters, what leaves, what reacts and what accumulates.

A model calibrated on one fjord's sediment can provide a starting framework for another fjord.[^boudreau1997] An early-diagenetic framework can also be adapted to groundwater contamination. In either case, useful predictions require checking the new site's transport, boundaries, reaction parameters and independent observations. Biology adapts, and new reactions can matter. Conservation lets us carry the accounting across; it does not remove the need to recalibrate parameters or test the new model.

## What we sacrificed

Before using the equation to interpret a real core, we need to be clear about its limits. The model keeps the bookkeeping explicit. It does not describe every feature of the sediment.

Here is what we assumed and what we set aside:

**Steady-state biology.** The rate expressions treat the microbial community as a fixed catalyst: a set of rate constants and half-saturation constants that do not change with time. Real communities adapt. They shift their gene expression, change their community composition, and enter dormancy.[^stolpovsky2011_eq] For a particular core near steady state, fixed effective rates may be a useful approximation, provided the measurement period and conditions support it. For perturbed systems -- a contaminated aquifer receiving a fresh plume, a sediment exposed to a sudden change in overlying water chemistry -- it is not. Modeling the lag phase and community adaptation remains an open problem.

**No explicit objective function.** The rate laws in this chapter do not tell microbes to maximize growth, yield, or community energy harvest. They encode local constraints: substrate supply, electron acceptors, thermodynamic throttling, biomass, decay. That matters for the argument of this book. The equations already behave more like bookkeeping systems than like optimization problems. A formal satisficing model would need stronger machinery than this chapter provides. What this framework can do, already, is represent overlapping viable metabolisms without pretending that any guild is solving for a global best state.

**Effective rate constants.** The $k_{\max}$ and $K_m$ values in our rate expressions are not fundamental properties of individual enzymes. They are effective parameters that lump together the effects of enzyme kinetics, cell physiology, community composition, and pore-scale transport. They are fit to data, not derived from first principles. Calibration alone does not establish predictive performance. Predictions require tests against independent observations under stated conditions; thermodynamics and enzyme kinetics can help constrain parameter transfer.

**No pore-scale heterogeneity.** The conservation equation treats the sediment as a continuum: smooth gradients, averaged concentrations, representative elementary volumes. Real sediments have hot spots -- microzones of intense activity around organic particles, biofilms on grain surfaces, channels and burrows that short-circuit diffusion. These features matter at the pore scale, and they are invisible to the continuum equation.

**One dimension.** The equation as written is one-dimensional: depth only. Real sediments have lateral variability. Real aquifers have three-dimensional flow fields. The extension to multiple dimensions is mathematically straightforward (replace $\partial C/\partial x$ with the gradient $\nabla C$, and $\partial F/\partial x$ with the divergence $\nabla \cdot \mathbf{F}$) but computationally expensive and data-hungry.

These are real limitations, and we state them here so that the equation earns no undeserved trust. But the limitations are not fatal. They define the frontier -- the place where the current framework runs out of answers and new science is needed. The equation is the best tool we have. It is also the starting point for whatever replaces it.

## Takeaway

- The conservation equation $\partial \hat{C} / \partial t = -\partial F / \partial x + \sum R_i$ is the single equation on which all reaction-transport models rest. It says: accumulation = net inflow per unit volume + net reaction.
- Transport has two components: molecular diffusion (Fick's law, $F \propto -D \, \partial C / \partial x$) and advection ($F \propto u \cdot C$). The diffusion timescale $\tau \sim L^2/D$ must be compared with consumption and the actual boundary and flow conditions.
- Reaction terms combine Michaelis-Menten kinetics (supply limitation), dual-Monod kinetics (donor + acceptor limitation), and the thermodynamic factor $F_T$ (limitation by a specified coupled driving force).
- Coupling between species arises naturally: shared reaction terms link the equations for oxygen, sulfate, methane, iron, and all other species into a system that must be solved simultaneously.
- The conservation law carries across scales: the same accounting principle -- the amount inside changes by what enters, minus what leaves, plus what reactions make, minus what they consume -- applies whether the system is a sediment pore, an aquifer, or the global ocean. The transport operators and closure terms change, but the framework is portable.
- The model assumes steady-state biology, effective rate constants, continuum averaging, and one-dimensionality. These assumptions define the current frontier; relaxing them is the work of the next generation of models.

Continue with the oxygen exercises and worked answers in the separate [Modeling volume](https://pycckuu.github.io/the-book/modeling-en.pdf). Try each exercise before reading its solution. The volume also shows how to verify a numerical solution, why a fit to a steady profile recovers only $k/D_s$, and how to match a measured flux to the model.

[^berner1980]: Robert A. Berner, *Early Diagenesis: A Theoretical Approach* (Princeton University Press, 1980). The conservation equation framework for sediment geochemistry. [@Berner1980Early]

[^rasmussen1992_eq]: Hanne Rasmussen and Bo Barker Jørgensen, "Microelectrode Studies of Seasonal Oxygen Uptake in a Coastal Sediment: Role of Molecular Diffusion," *Marine Ecology Progress Series* 81 (1992): 289--303, [doi:10.3354/meps081289](https://doi.org/10.3354/meps081289). Oxygen in the bottom water ranged from 100 percent air saturation in winter to 23 percent in summer. [@RasmussenJorgensen1992]

[^fick1855]: Adolf Fick, "Ueber Diffusion," *Annalen der Physik* 170 (1855): 59–86. [@Fick1855]

[^ligregory1974]: Diffusion coefficients for major ions in seawater and sediment: Yuan-Hui Li and Sandra Gregory, "Diffusion of Ions in Sea Water and in Deep-Sea Sediments," *Geochimica et Cosmochimica Acta* 38 (1974): 703–714. [@LiGregory1974]

[^michaelis1913_eq]: Leonor Michaelis and Maud Menten, "Die Kinetik der Invertinwirkung," *Biochemische Zeitschrift* 49 (1913): 333–369. [@Michaelis1913]


[^knittel2009]: Katrin Knittel and Antje Boetius, "Anaerobic Oxidation of Methane: Progress with an Unknown Process," *Annual Review of Microbiology* 63 (2009): 311–334. [@Knittel2009]

[^millero2013]: Seawater concentrations from Frank J. Millero, *Chemical Oceanography*, 4th ed. (CRC Press, 2013). [@Millero2013]

[^coupled_ch8]: Sulfate limitation and the methane oxidation constant follow Yifeng Wang and Philippe Van Cappellen, "A Multicomponent Reactive Transport Model of Early Diagenesis: Application to Redox Cycling in Coastal Marine Sediments," *Geochimica et Cosmochimica Acta* 60 (1996): 2993–3014, Table 3. Diffusion coefficients at 4 °C come from Niels Iversen and Bo Barker Jørgensen, "Diffusion Coefficients of Sulfate and Methane in Marine Sediments: Influence of Porosity," *Geochimica et Cosmochimica Acta* 57 (1993): 571–578, corrected here for tortuosity. Appendix B links the model and its saved results. [@WangVanCappellen1996; @IversenJorgensen1993]

[^steefel2005]: Carl I. Steefel, Donald J. DePaolo, and Peter C. Lichtner, "Reactive Transport Modeling: An Essential Tool and a New Research Approach for the Earth Sciences," *Earth and Planetary Science Letters* 240 (2005): 539–558. [@Steefel2005]

[^boudreau1997]: Bernard P. Boudreau, *Diagenetic Models and Their Implementation* (Springer, 1997). The definitive reference on implementing reaction-transport models for sediment diagenesis, including detailed treatment of tortuosity corrections, boundary conditions, and numerical solution methods. [@Boudreau1997Diagenetic]

[^thullner2007]: Martin Thullner, Pierre Regnier, and Philippe Van Cappellen, "Modeling Microbially Induced Carbon Degradation in Redox-Stratified Subsurface Environments: Concepts and Open Questions," *Geomicrobiology Journal* 24 (2007): 139--155. Comprehensive treatment of dual-Monod kinetics and biomass dynamics in redox-stratified systems. [@Thullner2007]

[^vancappellen1996_eq]: Philippe Van Cappellen and Yifeng Wang, "Cycling of Iron and Manganese in Surface Sediments: A General Theory for the Coupled Transport and Reaction of Carbon, Oxygen, Nitrogen, Sulfur, Iron, and Manganese," *American Journal of Science* 296 (1996): 197--243. A landmark multicomponent reaction-transport model for redox-stratified sediments. [@VanCappellen1996]

[^dale2008_eq]: A. W. Dale, Philippe Van Cappellen, D. R. Aguilera, and Pierre Regnier, "Methane Efflux from Marine Sediments in Passive and Active Margins: Estimations from Bioenergetic Reaction-Transport Simulations," *Earth and Planetary Science Letters* 265 (2008): 329--344. [@Dale2008]

[^stolpovsky2011_eq]: Konstantin Stolpovsky et al., "Incorporating Dormancy in Dynamic Microbial Community Models," *Ecological Modelling* 222 (2011): 3092--3102. [@Stolpovsky2011]

[^jin2003_eq]: Qusheng Jin and Craig M. Bethke, "A New Rate Law Describing Microbial Respiration," *Applied and Environmental Microbiology* 69 (2003): 2340--2348, equations 6 and 11. [@Jin2003]

[^oxygen_sinks_eq]: Laurine D. W. Burdorf et al., "Electrogenic Sulfur Oxidation by Cable Bacteria in Two Seasonally Hypoxic Coastal Systems," *Estuarine, Coastal and Shelf Science* 297 (2024): 108615; Hannah Beck and Kanchan Maiti, "The Importance of Fauna-Mediated Sediment O2 Consumption in the NGOM Hypoxic Zone," *Frontiers in Marine Science* 12 (2025): 1532999. Attribution depends on the study design and its assumptions. [@Burdorf2024; @BeckMaiti2025]

[^auer2025_eq]: F. Auer et al., "Extensive Oxygen Consumption in the Intertidal Infiltration Zone of Beach Aquifers: The Impact of Seasonal Input, Filtration Efficiency, and Morphodynamics," *Journal of Geophysical Research: Biogeosciences* 130 (2025): e2024JG008291. [@Auer2025]
