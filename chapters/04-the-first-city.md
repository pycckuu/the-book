---
title: "The First City"
---

On the tidal sands of Great Sippewissett Salt Marsh in Massachusetts, Beverly Pierson and her colleagues took apart a living mat of microbes. On top lived diatoms and oxygen-making cyanobacteria. Under them came two layers of purple sulfur bacteria, and lowest of all green sulfur bacteria. Then the team pushed a thin glass fiber into the mat, fractions of a millimeter at a time, and measured the light. How deep does each color get?[^spectral_niche]

![Data. The mat of Great Sippewissett, seen from the side. Wavelength grows to the right, and each color fades with depth. On the solid line 1% of the light that fell on the mat is left, on the dashed line 0.1%. The boxes show at what depth sulfur bacteria were found and which light their pigments absorb. Depths are approximate, and the cells are symbols. Source: [Pierson et al. 1990](https://doi.org/10.1128/aem.56.8.2327-2340.1990), Table 1 and p. 2339.](../sources/img/ch4_light.png){#fig-mat-light}

Little more than a millimeter down, only a hundredth of the violet and blue-green light is left. Infrared light, which our eyes cannot see, gets three to four times as deep, and the sulfur bacteria live on it. Even there one place stayed empty: nobody in this mat used the light between 900 and 1,000 nm.

Did the earliest mats have their layers in that order? Stromatolites from about 3.43 billion years ago are interpreted as the work of microbial communities, but they do not tell us who lived in which layer.[^oldest_stromatolites] So we will build a mat of our own from microbes alive today: green on top, purple beneath, dark below. That turns the order of Massachusetts upside down and leaves out the oxygen makers, to picture a mat from before oxygen. We chose it for a thought experiment. What light is left for the purple bacteria under a green layer?

Chapter 3 left us with a material-balance problem: reactants must arrive and products must go somewhere. A sulfur oxidizer paired with a sulfur reducer offers one possible route for recycling. We can use the mat to follow that exchange while keeping track of supplies from outside.

## Three neighborhoods

A bacterial mat is not a uniform film. It is layered, and the layering is not accidental. Light fades with depth. In Massachusetts, though, light did not settle the order: below 3 mm there was enough infrared for the purple and green bacteria to live in any sequence. Pierson and her colleagues suspected oxygen, which seeps down from the cyanobacteria and which some of these bacteria tolerate better than others, and sulfide.[^spectral_niche] Each layer changes the conditions for the one below it, the way a city's infrastructure determines what can be built on each block.

The analogy to a city is more than decorative. A city works because different neighborhoods specialize: one district generates power, another processes waste, a third manufactures goods. A bacterial mat can contain similarly linked districts, defined by wavelength, chemistry, and metabolic strategy rather than zoning laws. How strongly they depend on one another also depends on supplies from outside the mat.

The metaphor has limits. A mat has no mayor, no planner, no hierarchy issuing instructions from the top. Gradients sort the organisms. Metabolism reshapes the gradients. Local interactions build the order.

### The green canopy

In our chosen top layer live green sulfur bacteria. They live on light but give off no oxygen; the technical name for that is anoxygenic phototrophs. Putting them on top is our choice. It does not fix the order in which photosynthetic lineages evolved or date the emergence of oxygenic photosynthesis.[^anoxygenic_evolution]

These surface-dwellers harvest sunlight, but their electron source in this example is not water. It is hydrogen sulfide, H$_2$S -- the same gas that gives rotten eggs their smell.[^h2s_phototrophs] The overall logic is straightforward: capture photons, use their energy to strip electrons from H$_2$S, and feed those electrons into carbon fixation. The displayed balance ends at elemental sulfur; some organisms can oxidize it further to sulfate, depending on their machinery and conditions:

$$
\text{CO}_2 + 2\,\text{H}_2\text{S} \xrightarrow{h\nu} \text{CH}_2\text{O} + 2\,\text{S}^0 + \text{H}_2\text{O}
$$

Here CH$_2$O stands for organic matter. Sunlight supplies the driving energy, while H$_2$S can arrive from hydrothermal sources or reactions deeper in the mat. Its availability is a local condition, not a consequence of anoxia alone. Where sulfide, light, and the other nutrients suffice, the canopy is the city's power plant: it converts the primary energy input into organic carbon that other guilds can consume.

The green or brown color we see does not tell us which light feeds these bacteria. Their main pigments absorb most strongly just beyond the red that we can see; in Massachusetts the peak was at 748 nm.[^bchl_green] So under our canopy the light is no longer the same. How much it has changed also depends on scattering, on the amount of pigment, and on the light that came in.

### The pink middle

Below our green canopy, the light is different. Some red and far-red light has been absorbed; near-infrared light can remain available. This is one possible filtered environment for a second phototrophic layer.

These are purple bacteria.[^purple_bacteria] Bacteriochlorophyll *a* or *b* lets different members of this group absorb near-infrared light, often around 800--900 nm, with some peaks beyond that range. This can create spectral niches.[^spectral_niche]

The metabolic logic is similar to the top layer: capture photons, fix carbon, grow. For the sulfide-using guild chosen here, the simplified elemental-sulfur balance is the same. Longer wavelengths mean less energy per photon, since photon energy is inversely proportional to wavelength. That fact alone does not establish a smaller metabolic yield or tighter growth margin: absorbed photon flux and the photosynthetic machinery also matter. The pink layer is the city's secondary industry, using a different part of the available light.

Spectral partitioning is an observable feature of modern microbial mats.[^niche_partitioning] It is a plausible ingredient of ancient communities, but the age of this particular arrangement is not read directly from a stromatolite. The principle resembles a forest canopy: organisms reshape the light environment for their neighbors, here across millimeters rather than meters.

### The dark basement

Below the pink layer there is too little light left to live on. Whatever survives here must do without it. This is the mat's basement -- its recycling district -- and it runs on chemistry alone.

Three groups share the basement of our mat. The first makes hydrogen. The other two compete for it. Whether their exchange can keep the community going depends on supply, losses, and reaction rates.

The first are the **fermenters**. They break down the organic matter that rains from above -- dead cells, exudates, structural polymers. Fermentation does not require an external electron acceptor; it reshuffles the carbon and hydrogen within organic molecules, producing a mix of small organic acids, alcohols, CO$_2$, and molecular hydrogen (H$_2$). The energy yield per molecule is modest, but the substrates are abundant.

The second are the **sulfate reducers**.[^sulfate_reduction] They take the hydrogen and use it to turn sulfate into hydrogen sulfide. Sulfate may enter from the surrounding water or be formed by sulfur oxidation within the mat:

$$
4\,\text{H}_2 + \text{SO}_4^{2-} + 2\,\text{H}^+ \longrightarrow \text{H}_2\text{S} + 4\,\text{H}_2\text{O}
$$

Read that equation carefully. If sulfur oxidizers produce sulfate above, sulfate reducers can return it to H$_2$S below. The elemental-sulfur reaction shown for the canopy is only part of that proposed loop: oxidation from S$^0$ to sulfate is an additional step. Internal recycling can regenerate fuel; it does not eliminate the need to balance external sulfur inputs and losses.

How much sulfate could there have been to return? The modern ocean holds about 28 millimolar. Estimates for the Archean are far lower, from less than 200 micromolar to less than 2.5, depending on the method and the place.[^archean_sulfate] In a thin mat the way from one layer to the next is short, which helps. But where sulfate is that scarce, we have to ask whether enough of it arrives.

The third are the **methanogens**. They too consume the H$_2$ from fermentation, but instead of reducing sulfate, they reduce CO$_2$ to methane:

$$
4\,\text{H}_2 + \text{CO}_2 \longrightarrow \text{CH}_4 + 2\,\text{H}_2\text{O}
$$

Methanogens and sulfate reducers can compete for the same electron donor, H$_2$.[^thermodynamic_competition] Adequate sulfate supply often favors sulfate reducers, while sulfate limitation can leave more H$_2$ available to methanogens. The outcome also depends on uptake kinetics, population sizes, other substrates, and transport. Neither the presence of sulfate nor a comparison of standard energy yields alone decides which guild persists. The redox ladder is a tendency shaped by local supply, not a rigid law.

Methanogens today inhabit many anoxic settings, including wetlands, rice paddies, landfills, and animal intestines.[^methanogens] Their persistence across such different environments shows how widespread the niche is. Organic carbon and low oxygen can support methane production, but do not guarantee it: usable substrates, suitable conditions, and methanogens must also be present.

## Recycling in the mat

Step back and follow the material through our mat. In the jars of Chapter 3 the water brought the hydrogen. Here the fermenters make it. Find H$_2$ in the dark layer and follow its two arrows. Which of them brings sulfide back to the light?

![Schematic. The imagined mat as a circuit. Both sunlit layers send organic matter down, and sulfate reducers, the curved yellow cells, can turn sulfate, SO$_4^{2-}$, into hydrogen sulfide, H$_2$S, which goes back up. The equation in the text stops at elemental sulfur, S$^0$; the dashed arrows assume that it is oxidized further, to sulfate. The order of the layers is our choice and is not read from ancient rocks. The shapes and numbers of cells are symbolic, and the width of the arrows carries no amounts.](../sources/img/ch4_mat_cross_section.png){#fig-mat-cross-section}

Only the one that leads to the sulfate reducers. The same yellow cell stands on the right, under the arrow from sulfate to H$_2$S. Now cover the dashed arrows with a finger. Can sulfide still form? Yes, as long as the water brings enough sulfate and the hydrogen lasts. Methane may escape, or other microbes may consume it if they have a suitable electron acceptor. Each arrow describes a possible process, not a recovered Archean flux.

Sunlight supplies energy, and the ocean supplies dissolved gases, nutrients, and minerals. Matter can also leave by diffusion, export, and burial. Heat carries part of the dissipated energy to the surroundings. Recycling can reduce dependence on fresh substrate supply, but neither the material budget nor the energy budget is closed.

This suggests a route to buffering fluctuations in external supply. If the ocean delivers less H$_2$S, an internal sulfur cycle might partially compensate, provided its sources and losses balance. If organic carbon accumulates, some may be consumed later, exported, or buried. Those alternatives affect both community persistence and the growing sedimentary structure.

Metabolic interdependence can help a community persist, but fossil recurrence does not establish continuous stability of one architecture.[^mat_stability] Remove fermenters and the internal H$_2$ supply may fall. Remove sulfate reducers and sulfide regeneration may decline, unless other sources compensate. Remove phototrophs and the local light-driven carbon input disappears. These are dependencies to measure, not a guarantee that every guild is indispensable. The community works within an environment.

## Stromatolites: the fossil cities

If bacterial mats were the living cities, stromatolites are their ruins.

A stromatolite is a layered sedimentary structure, often dome-shaped or columnar.[^stromatolite_formation] How does a living surface become a band inside a stone? Follow the three red grains. In the first drawing they lie at the surface of the mat.

![Schematic. Top: one way a stromatolite grows in the sea today. While no sand arrives, a film of microbes leaves a thin crust of carbonate. New sand buries the crust, and the mat goes on above it. Bottom, separately: an imagined cut through a stromatolite with features found in some rocks of Strelley Pool. The drawings have no common scale. Sources: [Reid et al. 2000](https://doi.org/10.1038/35023158), [Allwood et al. 2009](https://doi.org/10.1073/pnas.0903323106).](../sources/img/ch4_stromatolite.png){#fig-stromatolite}

In the third drawing the same grains lie under a crust, and the living surface is somewhere above them. Repeat this many times and you have a striped stone. It is not the only way. Photosynthesis takes up CO$_2$ and can help carbonate to precipitate; other metabolisms and the chemistry of the water itself also contribute. No single sequence explains every stromatolite.

Among the oldest well-preserved examples interpreted as microbial are those of the roughly 3.43-billion-year-old Strelley Pool Formation in the Pilbara.[^oldest_stromatolites] The case rests on their shapes, sedimentary setting, and traces of organic matter in the layers. A layered form alone is not proof of life. And even where a band was once the surface of a mat, it does not tell us which microbes lived there.[^stromatolite_biosignatures]

You can still visit living stromatolites today. In Shark Bay, Western Australia, hypersalinity and other environmental stresses limit many competitors and grazers.[^sharkbay_modern] Cyanobacteria are important builders in these modern communities, which differ across sites and mat types. They are working ecosystems and useful analogs, not replicas of an Archean sulfur mat. Similar layering does not establish identical metabolisms or closed material loops.

The difference is context. Stromatolites are conspicuous in the Precambrian shallow-water rock record, across more than two billion years.[^mat_dominance][^stromatolite_record] That record does not establish mat dominance in every habitat or measure their share of global biomass. Mat-forming communities persist today in varied settings, including places where grazing and competition are reduced. The living examples let us investigate processes that ancient rocks preserve only incompletely.

## Reading the isotopes: fingerprints of ancient metabolism

Chapter 2 used light carbon to look for life. Can it also tell us which microbes lived in a mat? It gives clues, but not a roster of ancient guilds.

Microbes have several ways to turn CO$_2$ into living matter.[^carbon_fixation_pathways] Cyanobacteria and some purple bacteria use the Calvin cycle, whose enzyme RuBisCO takes the light carbon, $^{12}$C, more readily than the heavy.[^rubisco][^carbon_fractionation] Green sulfur bacteria use another way, the reverse TCA cycle. In cultures, different ways can leave different shares of light carbon. But the signal of a whole cell also depends on CO$_2$ supply, uptake, and growth conditions. A numerical range is not a universal pathway label, and depleted organic carbon alone cannot identify our green canopy.

The signal can survive for billions of years, but it has to be read together with its rock. At Isua, abundant graphite lay in veins that had formed without any help from life.[^isua_carbon]

How the ratio is measured, and how far it can be trusted as a sign of life, is explained in Appendix A.

## Biomineralization: when metabolism becomes rock

Microbial mats did not merely inhabit the early Earth. The planet shaped the first communities, and those communities shaped the planet back. They changed the chemistry of the water and helped minerals to form.[^microbial_geology]

Sometimes they do it indirectly. Cyanobacterial CO$_2$ uptake can raise local pH and favor carbonate precipitation, but net mineral growth also depends on water chemistry, organic matrices, and other metabolic processes. Sulfate reducers alter alkalinity and sulfide availability in ways that favor carbonate and sulfide precipitation. Iron oxidizers and iron reducers shift iron between soluble and insoluble forms, helping to create the mineral patterns that later geologists read back as environmental history.[^konhauser2007_biomineral]

Some microbes build more directly. Magnetotactic bacteria precipitate chains of magnetite or greigite crystals inside their own cells, using the minerals as internal compass needles.[^konhauser2007_biomineral] Other microbes coat themselves in iron oxides or nucleate manganese minerals on their surfaces. In each case, the cell is manufacturing part of the mineral world around it.

Banded iron formations, stromatolitic carbonates, and other sedimentary structures can record biological contributions alongside chemical precipitation, sediment supply, and later alteration. Metabolism helped shape the rock record; that does not make every mineral or laminated structure a unique metabolic signature.

## The first metabolisms

How did the first cells make a living, before anyone made food with light? One proposal is chemoautotrophy: building the body from CO$_2$ with energy from chemical reactions alone. It is a proposed starting point, not an observed first step. Phylogenetic analyses place methanogenesis -- CO$_2$ + 4 H$_2$ $\rightarrow$ CH$_4$ + 2 H$_2$O -- deep in archaeal evolutionary history, but do not establish that it preceded all other metabolisms or assign it a direct geological age.[^methanogenesis_ancient] Geological processes can supply H$_2$ and CO$_2$ in suitable settings. This way of life needs no light or complex organic feedstock, but it still needs adequate local supply and catalysts that make the reaction accessible.

We have now surveyed the mat from the outside: its layers, its cycles, its geological legacy. But we have not yet asked *how fast* any of this runs. That question takes us from geology into chemistry -- from the architecture of the community to the machinery inside each cell. The detour is necessary, because the mat's stability depends not just on which reactions occur, but on the rates at which they occur and how those rates respond to changing substrate supply.

## The speed limit of life: why enzymes matter

We have been describing metabolisms -- reactions that microbes catalyze to earn a living. But there is a question we have deferred since Chapter 1: *why* do these reactions need catalysis at all?

The thermodynamic answer is clear enough. Many of the reactions that life depends on are spontaneous -- they have negative $\Delta G$ under environmental conditions. Hydrogen and CO$_2$ "want" to become methane in the same way that a ball at the top of a hill "wants" to roll down. The free energy is there.

But spontaneity says nothing about speed. Take one step on the way to the letters of RNA, the removal of a CO$_2$ group from a substance called orotic acid. In water at room temperature, half of the molecules would need about 78 million years for it. Nobody waited: the time was calculated from experiments in hot sealed tubes.[^enzyme_acceleration] Other reactions of life are faster, but many are still far too slow for a cell.[^catalytic_necessity]

This is why enzymes exist. The enzyme that carries out this step in cells makes it about 10$^{17}$ times faster. Tens of millions of years shrink to a few hundredths of a second.

Most enzymes are protein catalysts; catalytic RNAs are another class, as Chapter 3 described. An enzyme is not consumed by the reaction and does not change its equilibrium; how much it speeds things up differs from reaction to reaction. Catalysis happens at the **active site**, often assisted by **cofactors** such as metal ions or organic molecules. Further details on active-site mechanisms and inhibition types are in Appendix A.

How fast? That depends on substrate supply. Michaelis and Menten (1913) formalized the relationship:[^michaelis_menten] $V = V_{\max}[\text{S}]/([\text{S}] + K_m)$, where $V_{\max}$ is the maximum rate at full saturation and $K_m$ is the substrate concentration at which the rate is half-maximal.

Here $[\text{S}]$ is the concentration of substrate that is still free in the liquid, not yet bound to the enzyme. The law describes one enzyme with one substrate in a well-mixed solution. A similar curve for microbial growth or uptake does not mean that the same mechanism is at work.[^saturation_meaning]

At low substrate ($[\text{S}] \ll K_m$), the rate scales approximately linearly with concentration. At high substrate ($[\text{S}] \gg K_m$), it approaches $V_{\max}$. In a bacterial mat, substrate concentrations follow the balance between production, consumption, and diffusion.

Try the law on the same enzyme preparation, holding $V_{\max}$ and $K_m$ fixed. At $[\text{S}]=K_m$, the rate is $V_{\max}/2$. Double the substrate to $[\text{S}]=2K_m$ and the rate becomes $2V_{\max}/3$, not $V_{\max}$. Doubling the substrate concentration has not doubled the rate. The enzyme preparation has less unused capacity as substrate rises.

For the mat, that gives us a question to test. If an upstream reaction supplies more substrate, how much faster can the next step use it, and how much accumulates or diffuses away? The enzyme calculation alone cannot answer for the whole community. It gives us one relation to combine with the material balance. Appendix A covers the Lineweaver-Burk graphical method, enzyme inhibition types, and temperature/pH dependencies.

## The mat as a metabolic circuit

Now we can put the pieces together. The bacterial mat is not just a community of organisms sharing space. It is a metabolic circuit -- a system in which the waste of each guild becomes the substrate of another, and the kinetics of each enzyme determines the rate at which that handoff occurs.

The phototrophs at the top can fix carbon only as fast as light and their enzymes allow. The fermenters can work only as fast as organic matter reaches them from above. The sulfate reducers and the methanogens draw on the same hydrogen, each with enzymes of their own.

A saturation curve is a useful first approximation for selected steps. Local substrate concentrations depend on the reactions that produce and consume them, and on transport. Representing the entire mat as coupled hyperbolas is a selected simplification, rather than a mechanism established for every handoff.

These couplings suggest feedback loops that can buffer changes in supply. Their effect on mat stability depends on transport, community responses, and the reaction network; a saturation curve or a closed batch calculation alone does not establish that stability. In a simplified model, excess organic carbon can accumulate and increase fermentation rates along a saturation curve. Scarce sulfate can slow sulfate reduction and allow H$_2$ to accumulate, potentially favoring methanogens. These are possible feedbacks to test, not a guarantee of self-regulation or eventual consumption.

Later, in Chapter 9, we will ask whether persistence under these constraints is best described as satisficing: covering the costs of living without assuming a community-wide optimum. For now, the mat gives us the concrete quantities that any such explanation must account for: reaction rates, transport and maintenance costs.

In particular, sulfate in the water need not exclude methanogens. To investigate overlap, we must establish which substrates each group uses and how transport and reaction change their local supply. A saturation curve gives one part of that explanation; it does not establish the community structure.

## What we sacrificed

The three-layer model described in this chapter is a useful idealization, but real bacterial mats are messier. Gradients are not sharp boundaries; they are continuous. Species are not neatly confined to one layer; many are motile and migrate with the light cycle. The chemistry is not limited to sulfur and carbon; nitrogen, phosphorus, iron, and trace metals all play roles that we have omitted here.

We also treated enzymes as isolated catalysts following simple Michaelis-Menten kinetics. In reality, enzymes inside cells are organized into pathways and complexes, subject to allosteric regulation, product inhibition, and competition for shared cofactors. The Michaelis-Menten equation describes one enzyme acting on one substrate in a well-mixed solution. Inside a cell -- let alone inside a millimeter-thick mat with steep gradients -- the conditions for that equation are only approximately met.

These simplifications are not errors. They are deliberate trades: we sacrifice realism for a framework that can be interrogated quantitatively. The Michaelis-Menten curve, the linked sulfur reactions, the three-layered architecture -- these are models, not photographs. Their value is that they let you ask, "What would change if I doubled the sulfate supply?" or "What happens to the mat if light intensity drops?" and get a directional answer. We will build on them, adding complexity where it earns its keep.

## Takeaway

- Mat-built stromatolites are prominent in the Precambrian fossil record across more than two billion years; this does not demonstrate a universal, continuously stable community design.
- Light attenuation and chemical gradients can organize metabolic guilds into layers. The three-layer order here is an illustrative choice, not a universal architecture.
- Stromatolites include ancient structures interpreted as microbial, such as the roughly 3.43-billion-year-old Strelley Pool examples. They do not preserve a complete metabolic roster.
- Carbon isotope discrimination provides clues to carbon fixation, but its magnitude depends on physiology and conditions. Ancient light carbon needs geological context and is not a unique biosignature.
- Microbial communities do not merely leave traces in rocks; they help build the rocks themselves through biomineralization, from carbonate crusts to iron minerals to intracellular magnetite.
- Enzymes can produce enormous reaction-specific rate enhancements; Michaelis-Menten kinetics ($V = V_{\max}[\text{S}]/([\text{S}] + K_m)$) illustrates a common speed-versus-supply tradeoff; pathways and cells can require additional kinetics.
- The satisficing lens asks whether communities can persist under local constraints. Testing that interpretation requires more than a saturation curve or the observation of coexistence.

[^mat_dominance]: The abundance of preserved mat-built structures is not a census of all Precambrian life. David J. Des Marais, "Microbial Mats and the Early Evolution of Life," *Trends in Ecology and Evolution* 5 (1990): 140--144, [DOI:10.1016/0169-5347(90)90219-4](https://doi.org/10.1016/0169-5347(90)90219-4), provides historical synthesis. [@DesMarais1990]

[^stromatolite_record]: Stromatolites provide one of the longest continuous records of biological activity on Earth, with morphological and geochemical signatures spanning from the Archean to the present. See J. William Schopf, "Fossil Evidence of Archaean Life," *Philosophical Transactions of the Royal Society B* 361 (2006): 869--885. [@Schopf2006]

[^anoxygenic_evolution]: The historical order and dates of photosynthetic innovations are inferences, not identified by the layers of this schematic. Robert E. Blankenship, "Early Evolution of Photosynthesis," *Plant Physiology* 154 (2010): 434--438, [DOI:10.1104/pp.110.161687](https://doi.org/10.1104/pp.110.161687), reviews the evolutionary questions. [@Blankenship2010]

[^h2s_phototrophs]: In tested *Chlorobaculum tepidum*, complete sulfide oxidation requires machinery beyond elemental-sulfur formation. Carina Holkenbrink et al., "Sulfur globule oxidation in green sulfur bacteria is dependent on the dissimilatory sulfite reductase system," *Microbiology* 157 (2011): 1229--1239, [DOI:10.1099/mic.0.044669-0](https://doi.org/10.1099/mic.0.044669-0). This organism-specific result does not prove an Archean sulfate flux. [@Holkenbrink2011]

[^purple_bacteria]: "Purple bacteria" is an ecological label encompassing different lineages and pigment systems; absorption peaks are not confined to one universal 800--900 nm band. Pierson, Sands, and Frederick, "Spectral Irradiance and Distribution of Pigments in a Highly Layered Marine Microbial Mat" (1990), cited above. [@Pierson1990]

[^spectral_niche]: Beverly K. Pierson, Vicki M. Sands, and Judith L. Frederick, "Spectral Irradiance and Distribution of Pigments in a Highly Layered Marine Microbial Mat," *Applied and Environmental Microbiology* 56 (1990): 2327--2340, [DOI:10.1128/aem.56.8.2327-2340.1990](https://doi.org/10.1128/aem.56.8.2327-2340.1990). The depths of light in the figure are from Table 1, the places and absorption ranges of the bacteria from p. 2339, where the authors also discuss oxygen and sulfide as reasons for the order. The deeper purple bacteria and the green ones were found over the same range, 4 to 6 mm. It is a counterexample to a compulsory green-over-purple ordering, not evidence of the same ordering in the Archean. [@Pierson1990]

[^niche_partitioning]: Modern spectral measurements support wavelength-dependent niche partitioning; its presence in an ancient mat is an inference. Pierson, Sands, and Frederick (1990), full publication identity given above. [@Pierson1990]

[^bchl_green]: Pigment color and absorption bands must be distinguished. Niels-Ulrik Frigaard and Donald A. Bryant, "Seeing green bacteria in a new light: genomics-enabled studies of the photosynthetic apparatus in green sulfur bacteria and filamentous anoxygenic phototrophic bacteria," *Archives of Microbiology* 182 (2004): 265--276, [DOI:10.1007/s00203-004-0718-9](https://doi.org/10.1007/s00203-004-0718-9), provides an apparatus overview; Pierson et al. (1990), cited above, supplies primary mat spectra; the peak at 748 nm, of bacteriochlorophyll *c*, is in its Figure 9. In green sulfur bacteria bacteriochlorophyll *c*, *d*, or *e* sits in antennae called chlorosomes and passes the energy to a reaction center with bacteriochlorophyll *a* (P840). [@Frigaard2004; @Pierson1990]

[^sulfate_reduction]: Bo Barker Jørgensen, "Mineralization of Organic Matter in the Sea Bed: The Role of Sulphate Reduction," *Nature* 296 (1982): 643--645, concerns modern marine mineralization. The displayed hydrogen-driven balance is illustrative, not an inventory of all sulfate-reducer substrates. [@Jorgensen1982]

[^archean_sulfate]: Kirsten S. Habicht et al., "Calibration of Sulfate Levels in the Archean Ocean," *Science* 298 (2002): 2372--2374, [DOI:10.1126/science.1078265](https://doi.org/10.1126/science.1078265), inferred <200 micromolar from culture fractionation and geological records. J. W. Jamieson et al., "Neoarchaean seawater sulphate concentrations from sulphur isotopes in massive sulphide ore," *Nature Geoscience* 6 (2013): 61--64, [DOI:10.1038/ngeo1647](https://doi.org/10.1038/ngeo1647), estimated roughly 80 micromolar for the 2.7 Ga Kidd Creek setting. Sean A. Crowe et al., "Sulfate was a trace constituent of Archean seawater," *Science* 346 (2014): 735--739, [DOI:10.1126/science.1258966](https://doi.org/10.1126/science.1258966), inferred <2.5 micromolar with a Lake Matano-informed model. These reconstructions differ in method and scope. [@Habicht2002; @Jamieson2013; @Crowe2014Sulfate]

[^thermodynamic_competition]: Derek R. Lovley, Daryl F. Dwyer, and Michael J. Klug, "Kinetic Analysis of Competition Between Sulfate Reducers and Methanogens for Hydrogen in Sediments," *Applied and Environmental Microbiology* 43 (1982): 1373--1379, [DOI:10.1128/aem.43.6.1373-1379.1982](https://doi.org/10.1128/aem.43.6.1373-1379.1982), used sulfate additions and inhibition in lake sediments. Hydrogen supply, population sizes, and sulfate availability affected competition; coexistence was observed. This is modern experimental evidence, not a recovered ancient community. [@Lovley1982Hydrogen]

[^methanogens]: Rudolf K. Thauer, Kurt Jungermann, and Karl Decker, "Energy Conservation in Chemotrophic Anaerobic Bacteria," *Bacteriological Reviews* 41 (1977): 100--180, [DOI:10.1128/br.41.1.100-180.1977](https://doi.org/10.1128/br.41.1.100-180.1977), provides biochemical context. Its erratum at page 809 is a separate record. Environmental suitability does not guarantee methane production. [@Thauer1977]

[^mat_stability]: Metabolic coupling is a possible mechanism of persistence, not a stability result established by fossil longevity. Allwood et al. (2006), identified below, supports a geological microbial interpretation; a saturation law for a selected reaction does not by itself establish stability of the whole mat. [@Allwood2006]

[^stromatolite_formation]: R. Pamela Reid et al., "The Role of Microbes in Accretion, Lamination and Early Lithification of Modern Marine Stromatolites," *Nature* 406 (2000): 989--992, [DOI:10.1038/35023158](https://doi.org/10.1038/35023158), describe the alternation of sediment and crust drawn in the figure. Erica P. Suosaari et al., "New multi-scale perspectives on the stromatolites of Shark Bay, Western Australia," *Scientific Reports* 6 (2016): 20557, [DOI:10.1038/srep20557](https://doi.org/10.1038/srep20557), find pervasive fine-grained carbonate at another site but do not uniquely resolve how it precipitated. [@Reid2000; @Suosaari2016]

[^oldest_stromatolites]: Among the oldest well-preserved Archean stromatolites are those from the ~3.43 Ga Strelley Pool Formation (Pilbara, Western Australia). Abigail C. Allwood et al., "Stromatolite Reef from the Early Archaean Era of Australia," *Nature* 441 (2006): 714--718. [@Allwood2006]

[^stromatolite_biosignatures]: Allwood et al., "Stromatolite Reef from the Early Archaean Era of Australia" (2006), identified above, argues for microbial formation from an assemblage and its facies context. Abigail C. Allwood et al., "Controls on Development and Diversity of Early Archean Stromatolites," *PNAS* 106 (2009): 9548--9555, [DOI:10.1073/pnas.0903323106](https://doi.org/10.1073/pnas.0903323106), describe the preserved textures and organic layers. No individual shape or lamination alone identifies a metabolic guild. [@Allwood2006; @Allwood2009]

[^sharkbay_modern]: Suosaari et al. (2016), identified above, examines modern Hamelin Pool structures, community variation, and environmental controls. Analogy does not establish that oxygenic photosynthesis was absent at the age of every ancient stromatolite. [@Suosaari2016]

[^carbon_fixation_pathways]: Georg Fuchs, "Alternative Pathways of Carbon Dioxide Fixation: Insights into the Early Evolution of Life?" *Annual Review of Microbiology* 65 (2011): 631--658, gives pathway context. Pathway inventories and typical isotope ranges should not be treated as a fixed code for identifying ancient organisms. [@Fuchs2011]

[^rubisco]: RuBisCO (ribulose-1,5-bisphosphate carboxylase/oxygenase) catalyzes CO$_2$ fixation in the Calvin cycle. Gerald Karp, *Cell and Molecular Biology: Concepts and Experiments*, 7th ed. (Wiley, 2013), provides cell-biological context. The modern pathways chosen here do not identify those of a particular ancient mat. [@Karp2008]

[^carbon_fractionation]: R. Sirevåg, B. B. Buchanan, J. A. Berry, and J. H. Troughton, "Mechanisms of CO2 fixation in bacterial photosynthesis studied by the carbon isotope fractionation technique," *Archives of Microbiology* 112 (1977): 35--38, [DOI:10.1007/BF00446651](https://doi.org/10.1007/BF00446651), compared isotope incorporation in cultured phototrophs. Renée Z. Wang et al., "Carbon Isotope Fractionation by an Ancestral Rubisco Suggests That Biological Proxies for CO2 through Geologic Time Should Be Reevaluated," *PNAS* 120 (2023): e2300466120, [DOI:10.1073/pnas.2300466120](https://doi.org/10.1073/pnas.2300466120), also distinguishes enzyme and whole-cell effects. Enzyme measurements must be distinguished from whole-cell signatures. [@Sirevag1977; @Wang2023Rubisco]

[^isua_carbon]: Isua and Akilia are distinct occurrences, and light carbon is not a unique biological signature. Manfred Schidlowski, "A 3,800-Million-Year Isotopic Record of Life from Carbon in Sedimentary Rocks" (1988), is historical synthesis. Aivo Lepland et al., "Questioning the Evidence for Earth's Earliest Life: Akilia Revisited," *Geology* 33 (2005): 77--79, DOI:10.1130/G20890.1; Mark A. van Zuilen et al., "Reassessing the Evidence for the Earliest Traces of Life," *Nature* 418 (2002): 627--630, DOI:10.1038/nature00934, address site-specific interpretation limits. They do not disprove every proposed Greenland biosignature. [@Schidlowski:1988de; @Lepland2005; @vanZuilen2002]

[^microbial_geology]: Microbial metabolism drives mineral precipitation, dissolution, and transformation. Photosynthesis can alter pH and carbonate saturation; sulfate reduction supplies sulfide that can precipitate with available metals; iron oxidation can promote iron-oxide formation. Kurt Konhauser, *Introduction to Geomicrobiology* (Blackwell, 2007), provides a comprehensive treatment of microbe--mineral interactions across geological time. [@Konhauser2007]

[^konhauser2007_biomineral]: Kurt Konhauser, *Introduction to Geomicrobiology* (Blackwell, 2007). Konhauser's treatment of carbonate precipitation, iron mineral formation, magnetotactic bacteria, and other microbe-mineral systems remains one of the clearest geomicrobiological overviews of how microbes literally build minerals. [@Konhauser2007]

[^methanogenesis_ancient]: Éric Bapteste, Céline Brochier, and Yan Boucher, "Higher-level classification of the Archaea: evolution of methanogenesis and methanogens," *Archaea* 1 (2005): 353--363, [DOI:10.1155/2005/859728](https://doi.org/10.1155/2005/859728), analyzes histories of methanogenic genes. The inference of an early common history is conditional on phylogenetic reconstruction, not an observation or a clock date for the first metabolism. [@Bapteste2005]

[^catalytic_necessity]: Richard Wolfenden and Mark J. Snider, "The Depth of Chemical Time and the Power of Enzymes as Catalysts," *Accounts of Chemical Research* 34 (2001): 938--945, reviews uncatalyzed biochemical reaction times. Those reaction-specific comparisons do not set a universal time to detectable methane formation. [@Wolfenden2001]

[^enzyme_acceleration]: Anna Radzicka and Richard Wolfenden, "A Proficient Enzyme," *Science* 267 (1995): 90--93, [DOI:10.1126/science.7809611](https://doi.org/10.1126/science.7809611), reports the half-time of 78 million years for orotic acid in neutral water and an approximately 10$^{17}$-fold rate enhancement for orotidine 5'-phosphate decarboxylase. The estimated transition-state dissociation constant is a different quantity from a rate enhancement. No universal enhancement range is inferred. [@Radzicka1995]

[^michaelis_menten]: Leonor Michaelis and Maud L. Menten, "Die Kinetik der Invertinwirkung," *Biochemische Zeitschrift* 49 (1913): 333--369. The historical rapid-equilibrium interpretation differs from the later quasi-steady-state reduction. Kenneth A. Johnson and Roger S. Goody, “The Original Michaelis Constant: Translation of the 1913 Michaelis-Menten Paper,” *Biochemistry* 50 (2011): 8264--8269, [doi:10.1021/bi201284u](https://doi.org/10.1021/bi201284u). [@Michaelis1913; @JohnsonGoody2011]

[^saturation_meaning]: Approximation conditions and errors must be assessed for the enzyme system. A growth half-saturation concentration is not automatically an uptake Michaelis constant. Kashvi Srivastava et al., “Accuracy Versus Predominance: Reassessing the Validity of the Quasi-Steady-State Approximation,” *Bulletin of Mathematical Biology* 87 (2025): 73, [doi:10.1007/s11538-025-01451-z](https://doi.org/10.1007/s11538-025-01451-z); Justus Wilhelm Fink et al., “Microbial population dynamics decouple growth response from environmental nutrient concentration,” *PNAS* 120 (2023): e2207295120, [doi:10.1073/pnas.2207295120](https://doi.org/10.1073/pnas.2207295120). [@Srivastava2025QSSA; @Fink2023Growth]
