---
title: "The Poisoning"
---

For hundreds of millions of years, the mat communities thrived.

Picture Earth around 2.8 billion years ago.[^archean_atmosphere] The sky is a haze of nitrogen, carbon dioxide, methane, and water vapor. With almost no free oxygen there is almost no ozone, and ultraviolet light hammers the surface. The sea is faintly green with iron. In the shallows lies a mat like the one we built in Chapter 4: sulfide rises from the dark layer, the bacteria above take it in the light, and nobody gives off oxygen.

Now let one neighbor change its habits. It begins to take electrons from water, and a new gas seeps from its cells. The neighbor is an ancestor of the cyanobacteria. When it first appeared, before our scene or after it, is still disputed.[^cyano_evolution] What its waste did to everyone else is the subject of this chapter.

## The world before the catastrophe

To understand why this was catastrophic, you have to understand what oxygen meant to early life. Not what it means to us, the gas our tissues need, but what it meant to *them*.

It was a poison.[^oxygen_toxicity] Inside a cell, an oxygen molecule picks up stray electrons one at a time and turns into something far more aggressive: superoxide, hydrogen peroxide, the hydroxyl radical. Together they are called reactive oxygen species, and they damage proteins, DNA, and membranes.[^ros_damage] A cell that meets oxygen needs ways to prevent that damage or repair it.

Even the producers had to manage their own waste. Cyanobacteria today carry enzymes that clear away hydrogen peroxide.[^cyano_defense]

So what was worth such a risk?

## Where do the electrons come from?

Suppose the supply of hydrogen sulfide to the green layer of our mat slows to a trickle. The sun is still shining. What does the bacterium run short of?

Light gives it energy. But to build organic matter from carbon dioxide a cell also needs electrons, and light does not bring any. Light only lifts an electron to a higher energy, and a chain of proteins then passes it along and does useful work with it. The electron itself has to be taken from some substance, the electron donor. Here are some of the donors that living phototrophs use:

| Donor | Product | Electrons |
|:---------------|:---------------|:---------:|
| H$_2$ | 2 H$^+$ | 2 |
| H$_2$S | S (elemental) | 2 |
| H$_2$S | SO$_4^{2-}$ | 8 |
| CH$_2$O (organic carbon) | CO$_2$ | 4 |
| Fe(II) | Fe(III) | 1 |
| NO$_2^-$ | NO$_3^-$ | 2 |
| 2 H$_2$O | O$_2$ | 4 |

: Electron donors of living phototrophs, and how many electrons each gives up. {#tbl-electron-donors}

Hydrogen sulfide is there twice. In Chapter 4 we stopped at elemental sulfur, when each molecule had given up two electrons. Some bacteria go on to sulfate and get six more from the same molecule.[^donor_count] Keep an eye on the last row, too: from water the electrons come in fours. That will matter soon.

The table counts electrons. It does not say how hard it is to take them. For that we need another number, the redox potential. It is measured in volts (the figure uses thousandths of a volt, mV), and the higher it is, the tighter a donor holds its electrons. On the other side stands the pull of the cell. When light knocks an electron out of a chlorophyll, the chlorophyll wants one back, and how strongly it pulls depends on the protein built around it. Which donors can each kind of bacterium reach?

![Data. How tightly donors hold their electrons (left) and how high three kinds of light-driven pigment can reach for one (right), at pH 7. A donor is within reach when its line lies below the arrowhead. The iron bar is for freshly formed rust, the mineral ferrihydrite. The value for Photosystem II is calculated. The numbers are examples, and other strains differ a little. Sources: donors, [Thauer et al. 1977](https://doi.org/10.1128/br.41.1.100-180.1977), [Straub et al. 2001](https://doi.org/10.1111/j.1574-6941.2001.tb00768.x); pigments, [Kjær and Scheller 1996](https://doi.org/10.1007/BF00017751), [Cusanovich et al. 1968](https://doi.org/10.1016/0005-2728%2868%2990083-2) as cited by [Griffin et al. 2007](https://doi.org/10.1126/science.1139478), [Ishikita et al. 2006](https://doi.org/10.1073/pnas.0601446103).](../sources/img/ch5_volts.png){#fig-electron-reach}

Hydrogen, sulfide, and in most waters dissolved iron lie low, within everyone's reach.[^donor_potentials] They share a weakness, though: a cell has to *find* them, where volcanoes, rocks, or neighbors supply them. A phototroph living on sulfide is a tenant, and a tenant is always vulnerable to eviction.

Water is everywhere. But it sits at the top, a third of a volt above the tip of the purple arrow. How could evolution have crossed such a gap? Look at the donor between the old fuels and water. Nitrite lies just below that tip. Does any living cell really reach that high?

### The highest rung: nitrite

In 1970, the biochemist John Olson proposed that the gap had been crossed in steps, through a series of nitrogen compounds, each holding its electrons a little tighter than the last.[^olson1970] It was an elegant hypothesis with a hole in it: nobody knew a phototroph that lived on any of them.

In 2007, a team of microbiologists at the University of Konstanz in Germany reported a patient experiment. They put sewage sludge and mud from fresh waters into bottles without oxygen, kept the bottles in the light, and fed them a little nitrite again and again, because too much at once would have been toxic.[^griffin2007]

After several weeks, the samples from ten of the fourteen places had turned pink, the color of purple bacteria. Nitrite disappeared, nitrate appeared in almost the same amount, and the cells multiplied. In the dark, nothing happened.

$$\text{NO}_2^- + \text{H}_2\text{O} \longrightarrow \text{NO}_3^- + 2\,\text{H}^+ + 2e^-$$

So one rung of Olson's ladder does bear weight today. Whether evolution ever stepped on it on the way to water, the bottles cannot tell.

## How light splits water

For water, the old machinery was not enough. Two things had to be new: a stronger pull, and a way to count to four.

The pull first. Chlorophyll sits in a cluster of pigments and proteins called a photosystem. In the one that works on water, Photosystem II or PSII,[^slesak2022] a chlorophyll that has just lost an electron pulls hard on the next one: its redox potential is above one volt. That is enough to take an electron, through a helper, even from water:[^water_splitting]

$$2\text{H}_2\text{O} \longrightarrow 4\text{H}^+ + \text{O}_2 + 4e^-$$

Now the counting. Here is the last row of the table again. To make one molecule of oxygen, four electrons have to leave, but light moves them one at a time. Something has to remember how far the work has got. In PSII this is done by a tiny cluster of manganese and calcium. With each electron it gives up, its chemical state changes, and it waits like that for the next flash of light. After the fourth, two water molecules have become four protons and one molecule of oxygen, and the count starts again.[^water_clock]

Where do the electrons go from there? Follow the middle row first.

![Schematic. Three routes for electrons in the inner membranes of today's cyanobacteria. Each starts from a different donor, and they share the middle: the carrier plastoquinone (PQ) and a protein complex called cytochrome *b*$_6$*f*. The first two end at NADPH; in the third, oxygen takes the electrons. The first route is found only in some cyanobacteria. Several steps and the movement of protons are left out. Sources: [Klatt et al. 2016](https://doi.org/10.3389/fmicb.2016.01973), [Cooley and Vermaas 2001](https://doi.org/10.1128/JB.183.14.4251-4258.2001), [Ermakova et al. 2016](https://doi.org/10.1104/pp.16.00479).](../sources/img/ch5_routes.png){#fig-electron-routes}

PSII hands the electrons to small carriers, and they travel along the membrane to a second photosystem, Photosystem I or PSI. (The numbers run backwards: PSII comes first.) There light gives them another push, and at the end of the chain NADP$^+$ takes two of them and a proton. That makes NADPH, which delivers electrons to the workshop where carbon dioxide becomes organic matter.

Electrons alone build nothing, though; the work also takes energy, and that comes from a current the drawing leaves out. Protons pile up on one side of the membrane and flow back through an enzyme that uses the current to make adenosine triphosphate, ATP, which carries energy wherever the cell needs it. If the cell needs only ATP, it can send electrons from PSI around the middle of the chain again.

Now the top row. Some cyanobacteria still have an enzyme that takes electrons from sulfide and feeds them into the same chain. On this route no water is split and no oxygen is made. It does not close the other one, though: in mats from cold sulfur springs, researchers measured one population of cyanobacteria using both at once.[^sulfide_route] Two entrances, one corridor.

We will come back to the bottom row. In the middle one, a molecule of oxygen has just left the cell. How far will it get?

## The Great Oxidation Event

At first, not far. A neighboring cell could use it up. So could dissolved iron, volcanic gases, and dead organic matter.[^oxygen_sinks]

Think of it as a bathtub with the drain open. The faucet is running, but the drain can keep the level low. That is why the first oxygen makers may be much older than oxygen in the air; how much older is still unresolved.[^cyano_timing] And the drain changed as the planet changed: fresh rock came to the surface, volcanoes supplied more or less gas, and some organic matter was buried before it could rot.

And then, around 2.4 billion years ago, the faucet won.[^goe_timing] Oxygen began to persist in the atmosphere. This is the Great Oxidation Event. But how can we know what the air was like, when all we have is rock?

Rust seems the obvious thing to ask. Rust-striped rocks, the banded iron formations, do preserve part of that history, but they are no oxygen gauge, because iron can be oxidized without free oxygen.[^bif]

We need a witness that felt the air itself, and that witness is sulfur. Its atoms come in several weights, and chemistry and microbes usually sort them by weight: if a sample has gained or lost sulfur-34, we can predict how much sulfur-33 it has gained or lost. In air without oxygen something else happens. Ultraviolet light reaches the sulfur dioxide from volcanoes, breaks it up, and the prediction fails. The mismatch, written Δ$^{33}$S, falls out of the air with the sulfur and is locked into the sediment. A little oxygen in the air is enough to silence the signal, far less than a thousandth of today's amount.[^sulfur_signal]

![Data. Above: without ozone, ultraviolet light (UV) reaches volcanic sulfur dioxide, and the altered sulfur settles into the mud. An ozone layer stops the light. Below: 11,271 analyses of sulfur from old sediments. Many come from the same few rocks; darker spots are overlapping points. The blue band is what sorting by weight can explain, the yellow one the time in which the signal fades out. Ga: billions of years ago. Sources: compilation, [Claire 2024](https://doi.org/10.5281/zenodo.10632970); bands, [Uveges et al. 2023](https://doi.org/10.1038/s41467-023-35820-w), [Poulton et al. 2021](https://doi.org/10.1038/s41586-021-03393-7).](../sources/img/ch5_sulfur.png){#fig-sulfur-record}

For more than a billion years the points fly far from zero. To the right of the yellow band, almost all of them have come home. The end was not a clean cut: in cores from South Africa the signal flickers for another 200 million years or so before the large swings are gone.[^sulfur_flicker]

So the rock tells us *that* the air changed. It is much less certain how much oxygen there was, and how smoothly it rose.[^goe_oxygen_levels] Older rocks may preserve brief whiffs of oxygen, though the best-known one is contested.[^goe_whiffs] And the air, the sunlit sea, and the deep sea did not change together. The poisoning was staggered, uneven, and regionally messy.

For cells that oxygen poisons, the change could be lethal. How many kinds of them were lost, nobody can say. But they never ran out of refuges. Wherever oxygen is used up faster than it arrives, in mud, in waterlogged soil, and much later in the guts of animals, their way of life goes on.

The cells that stayed in the light had to deal with the new gas every day. Was there anything to be done with a poison except keep it out?

## The invention of respiration

What makes oxygen dangerous also makes it useful: it takes electrons eagerly. A cell that controls how they are handed over can be paid for each one.

Go back to the three routes and follow the bottom row. No light this time. The electrons come from food, here from an organic molecule called succinate. Then comes the stretch we already know, the same carrier and the same complex in the middle. The exit is a different one: an enzyme called an oxidase hands the electrons to oxygen, and with protons it becomes water. The cell makes ATP on the way.[^respiration_origin]

In today's cyanobacteria the route from light and the route from food run through one membrane, and the shared stretch is more than a curiosity. Researchers removed both oxidases of this membrane from the cyanobacterium *Synechocystis*. In steady light the mutants grew about as well as their relatives. But when strong light was switched on and off abruptly every twelve hours, they bleached within about two days.[^shared_complexes] Perhaps the oxidases give the light-driven chain somewhere to put its electrons when conditions suddenly change.

Which came first, the bottom row or the ones above it? Shared parts cannot tell us. A chain can be inherited, borrowed from another lineage, or put to a new use.[^respiration_ancestry]

## The day shift and the night shift

Breathing oxygen solved one problem. There was another, and it sat inside the cells that made the oxygen.

What good is a sunny morning to a cell that has run out of nitrogen? It can go on making sugars. To make a new protein or copy its DNA it needs nitrogen too. There is plenty dissolved in the water as nitrogen gas, N$_2$, and some microbes can turn it into ammonia. This is nitrogen fixation, and the enzyme that does it, nitrogenase, is quickly disabled by oxygen.[^nitrogenase_sensitivity]

Now put nitrogenase into a cell that gives off oxygen as soon as the sun comes up. Where could it work in safety? Cyanobacteria have found two ways to keep the jobs apart.

**1. A separate cell.** Some cyanobacteria live as long threads, and in a thread the work can be divided. Every so often one cell turns into a heterocyst. It grows a thick envelope that slows oxygen down, shuts off PSII, and burns what oxygen still leaks in by respiration. Its neighbors keep splitting water and feed it sugars; it pays them back in fixed nitrogen.[^heterocysts] We will see one in a moment, next to a very different solution.

**2. A different hour.** A single cell has nobody to share the work with. In the hot springs of Yellowstone, researchers studied a mat rich in one-celled cyanobacteria called *Synechococcus*, at a spot too hot for the threads with heterocysts. Could the single cells be fixing nitrogen?

By day the upper mat was full of oxygen, and no nitrogenase activity could be found. As the light faded, the mat used up its oxygen, *Synechococcus* switched on the genes for the enzyme, and in samples of the mat the enzyme was at work.[^steunou2006]

If darkness keeps it safe, you would expect the busiest time to be the middle of the night. At the neighboring Mushroom Spring, the researchers stayed until morning. Look where the taller bar falls.

![Data. Work done by nitrogenase in the mat of Mushroom Spring, September 2005, measured by the ethylene it makes in a test. Only the two peaks reported in the paper are shown, so the gap between them is not a zero. Times are approximate. The landscape is imagined. Source: [Steunou et al. 2008](https://doi.org/10.1038/ismej.2007.117), Results and Fig. 1.](../sources/img/ch5_spring.png){#fig-mushroom-spring}

The sun was up, but the wooded hills still shaded the spring. Did so little light matter? In samples left in it the enzyme was busy, while in samples kept dark it did almost nothing.[^steunou2006] Fixing nitrogen costs a great deal of ATP, and the researchers think that even the dim light helped the cells to make it. Meanwhile the mat was still using up oxygen faster than it made it. For a short while the enzyme had both, energy and safety. Then the oxygen built up, and activity dropped.

Time is a compartment too.

## The nitrogen bargain

The same quarrel between oxygen and nitrogenase is being settled right now under every field of clover.

Plants need nitrogen for proteins, DNA, and chlorophyll, and no plant can fix it on its own: some bacteria and archaea have nitrogenase, plants do not.[^n2_bond] Lack of nitrogen often limits plant growth.[^nitrogen_limitation] Some plants have help from lodgers. Soybeans, clover, peas, and many acacias grow small nodules on their roots and house bacteria in them, the rhizobia. The plant pays in sugar, the bacteria pay in nitrogen.

But the lodgers have a problem. To fix nitrogen they need a lot of ATP, and to make it they breathe oxygen. The enzyme they do it for cannot stand oxygen. How can a room be full of oxygen and free of it at once?

![Schematic. The same enzyme in two hiding places. Left: a heterocyst in a thread of cyanobacteria. Right: soybean nodules, one cut open, and below it one plant cell with its bacteria, much enlarged. The heterocyst takes in sugar, the plant cell malate, which the nodule makes from sugar. Fixed nitrogen comes out of both. The scale bars hold for the width of the heterocyst and of the cut nodule. Sources: [Adams 2000](https://doi.org/10.1016/S1369-5274%2800%2900150-8), [Nürnberg et al. 2015](https://doi.org/10.1128/mBio.02109-14), [Wittenberg et al. 1974](https://doi.org/10.1016/S0021-9258%2819%2942483-6); sizes, [Sarma et al. 2022](https://www.opensciencepublications.com/wp-content/uploads/JPSR-2349-2805-9-224.pdf), [Lu et al. 2024](https://doi.org/10.3390/s24175726).](../sources/img/ch5_shelters.png){#fig-nitrogenase-shelters}

Cut a working nodule open and it is pink inside. The color comes from leghemoglobin, a relative of the hemoglobin in our blood. It holds on to oxygen and passes it along to the bacteria, so that plenty of oxygen moves through the nodule while hardly any is ever free. When researchers silenced the genes for it in the legume *Lotus japonicus*, free oxygen rose, the nitrogenase disappeared, and nitrogen fixation stopped. Given nitrogen fertilizer, the same plants grew normally.[^legume_symbiosis]

A thick wall, a certain hour, a pink buffer: three answers to one question that a waste gas asked more than two billion years ago.

## The energetics of a new world

Enough of hiding from oxygen. How much more energy can a cell get from the same food by breathing it?

Take one molecule of glucose. A cell that ferments it to lactate gains two ATP. Most of the energy stays in the lactate and is thrown out with it. If the cell can burn the same glucose completely with oxygen, the ceiling is about 33 ATP. That figure was worked out for mammalian cells; real cells get less, and other organisms have other ceilings.[^atp_yield]

That difference helps to pay for expensive ways of life: muscles, brains, hunting. It does not buy them by itself. Food has to arrive, oxygen has to be delivered, and a body has to be built. Whether complex cells could have arisen without this income is a question for Chapter 7.

And yet the molecule that threatened to end the old life became the one that we cannot do without for more than a few minutes.

## The long aftermath

After the faucet won, you might expect the tub to fill. It did not. For a billion years, roughly from 1.8 to 0.8 billion years ago, oxygen seems to have stayed low, though how low is still argued over. The interval has earned the name "Boring Billion."[^boring_billion] The surface of the sea held oxygen. Much of the deep sea did not: in some places it was rich in dissolved iron, in others in sulfide.

What held oxygen back, before the event and after it? Researchers no longer look for a single missing switch. One suspect is phosphorus, which every cell needs: in one model of the whole Earth, scarce phosphorus limited how much the oxygen makers could produce, and the earlier they had appeared, the longer it took oxygen to build up in the air.[^horne2025] Another is something that poisoned the oxygen makers themselves: experiments with living cyanobacteria suggest that the nickel and urea of early waters may have slowed them.[^ratnayake2025] Cyanobacteria did not invent oxygen one day and transform the planet the next. Geology, ocean chemistry, and nutrient supply kept pushing back.

You can still visit the border between the two worlds. In the mud at the edge of a pond, oxygen may fall below detection just a few millimeters down. In Chapter 8 we will calculate how fast the concentration falls with depth and how far down a probe can still find oxygen.

And in the mat where we began, everyone now has a neighbor who changes the rules every day: oxygen at noon, none at night. When conditions swing like that, do neighboring cells all do the same thing?

## Takeaway

Four things followed from taking electrons from water:

- Cyanobacteria gained a donor that is found almost everywhere. The price was a waste gas that poisons cells without defenses.
- Oxygen makers may be much older than oxygen in the air. Iron, volcanic gases, and organic matter used it up until, about 2.4 billion years ago, the balance shifted.
- Sulfur in old rocks shows that the air changed. How much oxygen there was, and how often it fell back, is far less certain.
- The gas that poisons also pays. Cells that hand electrons to oxygen can make many times more ATP from the same sugar than by fermenting it.

## Check the numbers {#book-problem-05 .unnumbered}

Could nitrogenase do a whole night’s work before the sun reached Mushroom Spring? In September 2005 researchers tested pieces of mat in vials. They measured ethylene production in nanomoles per square centimeter of mat per hour.

Give the night a head start. Let the evening peak last until 06:30. In the morning let the enzyme work at its peak rate or rest. What fraction of the shaded interval would it have to work to match the night’s total?

| Event | Approximate time | Peak rate |
|:---|:---|---:|
| Evening peak | 18:30 | 40 |
| Morning shade | 06:30 to 09:30 | |
| Morning peak | 08:00 | 187 |

Measurements by [Steunou et al. 2008, Fig. 1](https://doi.org/10.1038/ismej.2007.117).[^steunou2006]

[Table (XLSX)](https://pycckuu.github.io/the-book/courses/tables/problems.xlsx) · [CSV](https://pycckuu.github.io/the-book/sources/figures/data/ch5_spring.csv) · [Answer to Chapter 5](https://pycckuu.github.io/the-book/workbook.html#answer-05), also in [*Modeling* (PDF)](https://pycckuu.github.io/the-book/modeling-en.pdf#nameddest=book-answer-05)

[^archean_atmosphere]: The opening is a reconstructed scene, not a measured gas mixture. Kasting, "Earth's Early Atmosphere," *Science* 259 (1993): 920-926, discusses atmospheric models and geological constraints; Archean gas abundances remain uncertain. Low oxygen implies weak ozone screening, but the scene should not be read as one composition shared by all Archean times. [doi:10.1126/science.11536547](https://doi.org/10.1126/science.11536547). The green follows a model in which rust particles let mostly green light through the water. There the rust is made by cyanobacteria and by bacteria that take electrons from iron; in our scene only the second are at work: Taro Matsuo et al., "Archaean green-light environments drove the evolution of cyanobacteria's light-harvesting system," *Nature Ecology & Evolution* 9 (2025): 599-612, [doi:10.1038/s41559-025-02637-3](https://doi.org/10.1038/s41559-025-02637-3). [@Kasting1993; @Matsuo2025]

[^cyano_evolution]: The origin date of oxygenic photosynthesis is unresolved. Roger Buick, "When did oxygenic photosynthesis evolve?" *Philosophical Transactions of the Royal Society B* 363 (2008): 2731-2743, reviews early interpretations. Timothy W. Lyons, Christopher T. Reinhard, and Noah J. Planavsky, "The rise of oxygen in Earth's early ocean and atmosphere," *Nature* 506 (2014): 307-315, especially pp. 307-309 and Fig. 1, discuss conflicting signals and biomarker contamination concerns. [doi:10.1098/rstb.2008.0041](https://doi.org/10.1098/rstb.2008.0041); [doi:10.1038/nature13068](https://doi.org/10.1038/nature13068). [@Buick2008; @Lyons2014]

[^oxygen_toxicity]: Oxygen-sensitive enzymes and reactive oxygen species give oxygen toxicity its biochemical basis. James A. Imlay, "Pathways of Oxidative Damage," *Annual Review of Microbiology* 57 (2003): 395-418, distinguishes the reactivity of molecular oxygen from that of its partially reduced products. [doi:10.1146/annurev.micro.57.030502.090938](https://doi.org/10.1146/annurev.micro.57.030502.090938). This modern mechanism does not identify the defense repertoire of all ancient cells. [@Imlay2003]

[^ros_damage]: Reactive oxygen species include superoxide ($\mathrm{O}_{2}^{\bullet-}$), hydrogen peroxide ($\mathrm{H}_{2}\mathrm{O}_{2}$), and the hydroxyl radical ($\mathrm{HO}^{\bullet}$). Their reactions can damage cellular targets. Imlay (2003), *Annual Review of Microbiology* 57: 395-418, reviews the mechanisms; these species should not be confused with molecular oxygen itself. [@Imlay2003]

[^cyano_defense]: Martin Tichy and Wim Vermaas, "In Vivo Role of Catalase-Peroxidase in *Synechocystis* sp. Strain PCC 6803," *Journal of Bacteriology* 181 (1999): 1875-1882, Results (katG mutants and peroxide decomposition), Figs. 1-4, and Discussion. Catalase-peroxidase-deficient mutants retain a light-dependent peroxide-removing activity and grow under the laboratory conditions tested. These experiments demonstrate defenses in this modern strain, not their time of origin. [doi:10.1128/JB.181.6.1875-1882.1999](https://doi.org/10.1128/JB.181.6.1875-1882.1999). [@TichyVermaas1999]

[^donor_count]: Each row counts the electrons for the amounts shown: one H$_2$S to sulfate gives 8, two H$_2$O give 4. The water and protons that balance each half-reaction are left out. CH$_2$O stands for organic carbon with an average oxidation state of zero, not for a particular food. Fe(II) and Fe(III) name oxidation states, not minerals. Not every phototroph uses every donor. [@Holkenbrink2011; @Griffin2007; @Blankenship2010]

[^donor_potentials]: Heights are redox potentials against the standard hydrogen electrode. Hydrogen, sulfur, nitrite, and water: Rudolf K. Thauer, Kurt Jungermann, and Karl Decker, "Energy Conservation in Chemotrophic Anaerobic Bacteria," *Bacteriological Reviews* 41 (1977): 100-180, Table 5 (p. 109); sulfate follows from Table 14. Iron: Kristina L. Straub, Marcus Benz, and Bernhard Schink, "Iron metabolism in anoxic environments at near neutral pH," *FEMS Microbiology Ecology* 34 (2001): 181-186, Table 1; older, denser iron minerals lie lower, and in strong acid dissolved iron lies near +770 mV. Green sulfur bacteria: Bodil Kjær and Henrik Vibe Scheller, *Photosynthesis Research* 47 (1996): 33-39. Purple bacteria: the highest value named by Griffin et al. (2007), after Cusanovich, Bartsch, and Kamen (1968). PSII: Hiroshi Ishikita et al., *PNAS* 103 (2006): 9855-9860, p. 9856. To lie within reach is a condition, not a promise: a cell also needs the right enzyme. [@Thauer1977; @Straub2001; @KjaerScheller1996; @Ishikita2006; @Griffin2007; @Cusanovich1968]

[^olson1970]: J. M. Olson, "The Evolution of Photosynthesis," *Science* 168 (1970): 438-446. [doi:10.1126/science.168.3930.438](https://doi.org/10.1126/science.168.3930.438). The nitrogen-donor intermediate is a historical hypothesis, described explicitly by Griffin et al. (2007), p. 1870, final discussion column; it is not an observed ancestral stage. [@Olson1970; @Griffin2007]

[^griffin2007]: Benjamin M. Griffin, Joachim Schott, and Bernhard Schink, "Nitrite, an Electron Donor for Anoxygenic Photosynthesis," *Science* 316 (2007): 1870. The published body and Fig. 1 describe anoxic bicarbonate-buffered enrichments, repeated nitrite feeds, light-dark and uninoculated controls, and triplicate growth/chemical time courses. The study supplies a modern metabolic example, not an ancestral sequence. [doi:10.1126/science.1139478](https://doi.org/10.1126/science.1139478). [@Griffin2007]

[^slesak2022]: Viruses use this machinery too. Some viruses of cyanobacteria carry `psbA`, the gene for a core protein of PSII called D1. Debbie Lindell et al., "Photosynthesis genes in marine viruses yield proteins during host infection," *Nature* 438 (2005): 86-89, Figs. 1-3, found the viral protein in infected *Prochlorococcus*; the virus needs the light reactions of its host to multiply. Ireneusz Ślesak and Halina Ślesak, "Cyanophages as an important factor in the early evolution of oxygenic photosynthesis," *Scientific Reports* 12 (2022): 20581, propose that such gene traffic helped to shape early oxygenic photosynthesis, which remains a hypothesis. [doi:10.1038/nature04111](https://doi.org/10.1038/nature04111); [doi:10.1038/s41598-022-24795-1](https://doi.org/10.1038/s41598-022-24795-1). [@Lindell2005; @Slesak2022]

[^water_splitting]: Modern oxygenic photosynthesis uses two photosystems in series. Robert E. Blankenship, "Early Evolution of Photosynthesis," *Plant Physiology* 154 (2010): 434-438, Fig. 1 and the discussion of photosynthetic subsystems, distinguishes cyanobacteria from purple phototrophic proteobacteria and discusses horizontal gene transfer and uncertain evolutionary paths. The donor ladder is a comparison, not a dated phylogeny. [doi:10.1104/pp.110.161687](https://doi.org/10.1104/pp.110.161687). [@Blankenship2010]

[^water_clock]: André Klauss, Michael Haumann, and Holger Dau, "Alternating electron and proton transfer steps in photosynthetic water oxidation," *PNAS* 109 (2012): 16035-16040: each full cycle removes four electrons and four protons from the manganese-calcium complex and its protein surroundings. The oxygen is released at the last step, not one atom at a time. [doi:10.1073/pnas.1206266109](https://doi.org/10.1073/pnas.1206266109). [@Klauss2012]

[^sulfide_route]: Judith M. Klatt et al., "Cyanobacteria in Sulfidic Spring Microbial Mats Can Perform Oxygenic and Anoxygenic Photosynthesis Simultaneously during an Entire Diurnal Period," *Frontiers in Microbiology* 7 (2016): 1973, measured both kinds of photosynthesis with microsensors; in their model the two entrances compete for the same plastoquinone. For the respiratory entrance and exit in *Synechocystis* see Jason W. Cooley and Wim F. J. Vermaas, *Journal of Bacteriology* 183 (2001): 4251-4258, and Maria Ermakova et al., *Plant Physiology* 171 (2016): 1307-1319. The three rows are examples from different strains, not three separate chains in one cell. [doi:10.3389/fmicb.2016.01973](https://doi.org/10.3389/fmicb.2016.01973); [doi:10.1128/JB.183.14.4251-4258.2001](https://doi.org/10.1128/JB.183.14.4251-4258.2001); [doi:10.1104/pp.16.00479](https://doi.org/10.1104/pp.16.00479). [@Klatt2016; @CooleyVermaas2001; @Ermakova2016]

[^oxygen_sinks]: Before atmospheric oxygen accumulation, O$_2$ produced by cyanobacteria was consumed by reduced minerals (particularly dissolved Fe$^{2+}$), volcanic gases (H$_2$, H$_2$S), and organic matter. Holland (2006) quantifies these oxygen sinks. [@Holland2006]

[^cyano_timing]: Buick (2008), especially the evidence assessment and conclusions, and Lyons et al. (2014), pp. 307-310, support separating the origin of oxygen production from its sustained atmospheric accumulation. Neither provides an uncontested origin window of 2.7-3.0 Ga. Some signals can have alternative biological or abiotic explanations. [@Buick2008; @Lyons2014]

[^bif]: Banded iron formations record iron cycling rather than a unique oxygen-producing metabolism. Cornelis Klein, "Some Precambrian banded iron-formations (BIFs) from around the world: Their age, geologic setting, mineralogy, metamorphism, geochemistry, and origin," *American Mineralogist* 90 (2005): 1473-1499, reviews their distribution. Lyons et al. (2014), p. 308, discuss iron oxidation without free oxygen. [@Klein2005; @Lyons2014]

[^goe_timing]: Holland (2006) and Lyons et al. (2014) review the evidence, which also includes red beds, continental sediments colored by oxidized iron. [@Holland2006; @Lyons2014]

[^sulfur_signal]: The laboratory origin of the signal: James Farquhar et al., "Observation of wavelength-sensitive mass-independent sulfur isotope effects during SO$_2$ photolysis," *Journal of Geophysical Research* 106 (2001): 32829-32839. The amount of oxygen that silences it is estimated with models, at about a hundred-thousandth of today's level or less. The points come from the database of Mark Claire (2024), which gathers measurements from many papers and names the original study for each. We plot every sediment that the database marks as suitable and that has an age and a value. The ages are those of the database; the oldest, about 4.06 billion years, is disputed. Some younger points lie outside the band, but the old air did not come back. Most, at 2.2 billion years, do not differ significantly from ordinary sorting (Bühn et al. 2012). Five, including the two highest, are readings of test samples used to calibrate the instrument (Bontognali et al. 2012, Table S3). Four are put down to microbes, and two keep sulfur that passed through the air after the asteroid impact at Chicxulub (Junium et al. 2022). [doi:10.1029/2000JE001437](https://doi.org/10.1029/2000JE001437); [doi:10.5281/zenodo.10632970](https://doi.org/10.5281/zenodo.10632970). [@Farquhar2001; @Claire2024Data; @Poulton2021; @Buhn2012; @Bontognali2012; @Junium2022]

[^sulfur_flicker]: Simon W. Poulton et al., "A 200-million-year delay in permanent atmospheric oxygenation," *Nature* 592 (2021): 232-236, read the returns of the signal between about 2.43 and 2.22 billion years ago as real drops in oxygen. Benjamin T. Uveges et al., "Reconciling discrepant minor sulfur isotope records of the Great Oxidation Event," *Nature Communications* 14 (2023): 279, find that the returns after 2.3 billion years ago are confined to thin layers; if they do record the air, each lasted less than a hundred thousand years. [doi:10.1038/s41586-021-03393-7](https://doi.org/10.1038/s41586-021-03393-7); [doi:10.1038/s41467-023-35820-w](https://doi.org/10.1038/s41467-023-35820-w). [@Poulton2021; @Uveges2023]

[^goe_oxygen_levels]: Lyons et al. (2014), Fig. 1 (p. 308) and pp. 310-311, distinguish the GOE transition, its possible overshoot and aftermath, and the much later mid-Proterozoic. David C. Catling and Mark W. Claire, "How Earth's atmosphere evolved to an oxic state: A status report," *Earth and Planetary Science Letters* 237 (2005): 1-20, Fig. 7 (p. 9) and section 5.1 (pp. 10-11), combine bounds from different proxies and times with model-dependent interpretations; Fig. 7 uses oxygen partial pressure in bar. These are not a single measured percentage at the start of the GOE. [doi:10.1016/j.epsl.2005.06.013](https://doi.org/10.1016/j.epsl.2005.06.013). [@Lyons2014; @Catling2005]

[^goe_whiffs]: Ariel D. Anbar et al., "A whiff of oxygen before the Great Oxidation Event?" *Science* 317 (2007): 1903-1906, found metals in the Mount McRae Shale, Australia, that suggest a short-lived rise of oxygen about 2.5 billion years ago. Slotznick et al. (2023) place the same metals in minerals that formed after the mud was laid down; Anbar et al. (2023) reject that reading. [doi:10.1126/science.1140325](https://doi.org/10.1126/science.1140325); [doi:10.1126/sciadv.adg1530](https://doi.org/10.1126/sciadv.adg1530); [doi:10.1126/sciadv.abq3736](https://doi.org/10.1126/sciadv.abq3736). [@Anbar2007; @Slotznick2023; @Anbar2023]

[^respiration_origin]: The comparison in the text concerns electron flow and energy conservation, not a demonstrated historical reversal of photosynthesis. Modern cyanobacterial overlap is described and experimentally investigated by Lea-Smith et al. (2013), Fig. 1 and the terminal-oxidase mutant results. [@LeaSmith2013]

[^shared_complexes]: David J. Lea-Smith et al., "Thylakoid Terminal Oxidases Are Essential for the Cyanobacterium *Synechocystis* sp. PCC 6803 to Survive Rapidly Changing Light Intensities," *Plant Physiology* 162 (2013): 484-495, Figs. 1 and 2, Results, and Materials and Methods. The strain that bleached lacked both oxidases of the thylakoid membrane, COX and Cyd. It also respired less well in the dark, so electrons from the light are not the only possible explanation. The study compares terminal-oxidase mutants under different illumination regimes and measures respiratory oxygen uptake. This is present-day physiology, not a test of evolutionary direction. [doi:10.1104/pp.112.210260](https://doi.org/10.1104/pp.112.210260). [@LeaSmith2013]

[^respiration_ancestry]: Jose Castresana and David Moreira, "Respiratory chains in the last common ancestor of living organisms," *Journal of Molecular Evolution* 49 (1999): 453-460. [doi:10.1007/PL00006568](https://doi.org/10.1007/PL00006568). Their published abstract infers ancient respiratory chains from homologous components, conditional on the assumed deepest split and absence of lateral transfer. It does not establish photosynthesis-to-aerobic-respiration directionality; that stronger claim is not used here. [@Castresana1999]

[^nitrogenase_sensitivity]: Nitrogenase requires protection from oxygen. Fixation can occur in oxygenated environments where organisms control enzyme exposure. The hot-spring mat measurements and the nodule experiment below provide examples; they do not establish one universal concentration threshold or irreversible response for every nitrogenase. [@Steunou2006; @Ott2005; @HowardRees1996]

[^heterocysts]: David G. Adams, "Heterocyst formation in cyanobacteria," *Current Opinion in Microbiology* 3 (2000): 618-624, reviews how the cells form. The envelope slows oxygen down; it is not an airtight wall. Dennis J. Nürnberg et al., *mBio* 6 (2015): e02109-14, watched a sugar-like dye pass between the cells of a thread. [doi:10.1016/S1369-5274(00)00150-8](https://doi.org/10.1016/S1369-5274%2800%2900150-8); [doi:10.1128/mBio.02109-14](https://doi.org/10.1128/mBio.02109-14). [@Adams2000; @Nurnberg2015; @Sarma2022]

[^steunou2006]: Anne-Soisig Steunou et al., *PNAS* 103 (2006): 2398-2403, Figs. 2-4, studied Octopus Spring by day and in the evening. Their follow-up, "Regulation of nif gene expression and the energetics of N2 fixation over the diel cycle in a hot spring microbial mat," *ISME Journal* 2 (2008): 364-378, Fig. 1 and Results, covers whole nights at Mushroom Spring; Fig. 4 compares samples in light and in darkness. Both measured samples of the mat with the acetylene test, in which nitrogenase makes ethylene, a gas that is easy to detect. The numbers describe a layer of the mat, not each cell, and they change with the season: in June, activity in the evening and at night was higher than in September. [doi:10.1073/pnas.0507513103](https://doi.org/10.1073/pnas.0507513103); [doi:10.1038/ismej.2007.117](https://doi.org/10.1038/ismej.2007.117). [@Steunou2006; @Steunou2008]

[^n2_bond]: James B. Howard and Douglas C. Rees, "Structural basis of biological nitrogen fixation," *Chemical Reviews* 96 (1996): 2965-2982, review nitrogenase. Reducing N$_2$ enzymatically should not be equated with the energy required to dissociate gaseous N$_2$ into separate atoms. Patti A. Murray and Stephen H. Zinder, "Nitrogen fixation by a methanogenic archaebacterium," *Nature* 312 (1984): 284-286, report fixation in *Methanosarcina barkeri* strain 227: the capability is not restricted to bacteria. [doi:10.1021/cr9500545](https://doi.org/10.1021/cr9500545); [doi:10.1038/312284a0](https://doi.org/10.1038/312284a0). [@HowardRees1996; @MurrayZinder1984]

[^nitrogen_limitation]: David S. LeBauer and Kathleen K. Treseder, "Nitrogen limitation of net primary productivity in terrestrial ecosystems is globally distributed," *Ecology* 89 (2008): 371-379, report a meta-analysis of nitrogen-addition experiments with heterogeneous productivity responses. Nitrogen can be limiting without being the only resource constraint or producing the same response everywhere. Vitousek and Howarth (1991) provide broader review context. [doi:10.1890/06-2057.1](https://doi.org/10.1890/06-2057.1). [@LeBauerTreseder2008; @VitousekHowarth1991]

[^legume_symbiosis]: Thomas Ott et al., "Symbiotic leghemoglobins are crucial for nitrogen fixation in legume root nodules but not for general plant growth and development," *Current Biology* 15 (2005): 531-535, silenced the genes by RNA interference. Jonathan B. Wittenberg et al., *Journal of Biological Chemistry* 249 (1974): 4057-4066, took the bacteria out of soybean nodules: with leghemoglobin carrying oxygen they consumed it faster. Other plants with nitrogen-fixing partners manage oxygen in other ways. [doi:10.1016/j.cub.2005.01.042](https://doi.org/10.1016/j.cub.2005.01.042); [doi:10.1016/S0021-9258(19)42483-6](https://doi.org/10.1016/S0021-9258%2819%2942483-6). [@Ott2005; @Wittenberg1974; @Lu2024]

[^atp_yield]: Shona A. Mookerjee, Akos A. Gerencser, David G. Nicholls, and Martin D. Brand, "Quantifying intracellular rates of glycolytic and oxidative ATP production and consumption using extracellular flux measurements," *Journal of Biological Chemistry* 292 (2017): 7189-7207, Fig. 1A, calculate a maximum of 33.45 ATP per glucose for complete oxidation in mammalian cells. Leaks and transport costs lower it. Other fermentations and other anaerobic ways of life have other yields, so there is no single factor by which oxygen is better. [doi:10.1074/jbc.M116.774471](https://doi.org/10.1074/jbc.M116.774471). [@Mookerjee2017]

[^boring_billion]: The interval roughly 1.8-0.8 Ga is distinct from the initial GOE. Lyons et al. (2014), p. 311 and Box 2, discuss low-oxygen reconstructions, proxy uncertainty, and spatially varied marine redox conditions. The name should not imply a directly measured constant atmospheric oxygen level or a biologically inactive planet. [@Lyons2014]

[^horne2025]: Julia Elizabeth Horne, Colin Goldblatt, and Lee Kump, "An early origin of oxygenic photosynthesis delays the Great Oxidation," *Philosophical Transactions of the Royal Society B* 380 (2025): 20240094, section 3, Fig. 2, and section 4. EONS explores prescribed origins and feedbacks, rather than independently dating the origin. The authors identify limitations, including omission of seafloor-weathering and hydrothermal phosphorus inputs. The result is conditional on that model. [doi:10.1098/rstb.2024.0094](https://doi.org/10.1098/rstb.2024.0094). [@Horne2025]

[^ratnayake2025]: Dilan M. Ratnayake et al., "Biogeochemical impact of nickel and urea in the Great Oxidation Event," *Communications Earth & Environment* 6 (2025): 654, grew the living strain *Synechococcus* sp. PCC 7002 with different amounts of nickel and urea. They propose that high levels of both held cyanobacteria back early in the Archean. The cultures do not measure what the ancient water contained. [doi:10.1038/s43247-025-02576-8](https://doi.org/10.1038/s43247-025-02576-8). [@Ratnayake2025]
