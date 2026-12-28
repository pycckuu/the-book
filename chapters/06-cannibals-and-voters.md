---
title: "Cannibals and Voters"
---

A colony of *Bacillus subtilis* is starving. All its cells are sisters, descendants of a single bacterium. They will not simply die together. Some of them will release a poison, kill some of their neighbors, and perhaps eat what spills out.

These cells have no eyes and no nerves. Yet bacteria hunt in packs, count votes, cheat, and now and then pay for a neighbor's dinner with their lives. The last chapter ended with a question: when conditions change, do neighboring cells all do the same thing? Let us stay with this colony through its hungry hours, from the first shortage to the last spore, look in on a few other bacteria along the way, and see who does what, and why.

## Out of the flask

*Bacillus subtilis* lives in soil, and people have studied it for more than a century. In the laboratory it was usually well fed, in flasks on a shaker, and there it behaved like the creature in the textbook picture: it grew, it divided, it minded its own business.

Now put it on the root of a plant. There is plenty of food around, but not all of it comes in the right size. Starch and proteins are chains far too long to pass into a cell, so the bacterium has to send enzymes outside to cut them up. An enzyme costs material and energy to make, and once it is out in the open, any neighbor can pick up the pieces.

Something that one pays for and everyone can use, like this enzyme, is called a public good. If the cell that pays ends up with fewer descendants, and its neighbor with more, biologists speak of altruism.[^social_evolution] Nobody has to feel generous for that. The behavior is written in the genes, and natural selection decides whether it stays there.

Will the cell that paid get anything back? Water can carry it away from its enzyme, or sweep the pieces past it. *B. subtilis* has an answer to that: together the cells build a biofilm, a slimy layer of sugars and proteins that they make themselves and that holds both the neighbors and their enzymes close by.[^flemming_biofilm] That is where we find our colony. And the food is running out.

## Can you tell a cell is hungry by its ATP?

How does a cell notice? The obvious guess is that its ATP, the small change of the living cell, begins to run low. If we could look inside a hungry *B. subtilis*, would we see the supply dwindling?

Not necessarily. In one experiment it went up a little.

In that experiment Libor Krásný and Richard Gourse imitated a shortage of amino acids, the parts from which proteins are built.[^krasny_hunger] Proteins are assembled by tiny machines, the ribosomes, and a growing cell spends a great deal on making more of them. With parts in short supply, why build more machines? Sure enough, the cells now set to work less often on one of the RNA strands that every new ribosome needs.

What slowed them down, if the ATP was not running out? The clue was in the first letter of the strand. To put it in place, the cell needs a molecule called GTP, and GTP was what had run low. When the researchers changed that one letter, so that the strand could begin with ATP, the cells went on starting new strands as often as before the shortage, if anything a little more often.

So the alarm is not an empty purse: a cell can cut back on building while it still has energy to spend. But in this way each cell in the colony learns only about its own hunger. Can it also learn how many neighbors it has?

## Voters

To find out, let us leave our colony for a while and look in on bacteria that can glow.[^squid_light] In 1970 Kenneth Nealson, Terry Platt and Woody Hastings watched them grow in flasks. The cells multiplied, but where was the light? In fresh medium they made almost none of the enzyme that produces it. Then, in a short burst, they made a great deal.[^nealson_light] Something in the broth had changed.

Soon Anatol Eberhard found out what. The bacteria themselves release a substance that triggers cells to make the enzyme.[^eberhard_activator] While there are few cells, it is too thin to notice. Once enough has gathered, many cells respond at the same moment. Each cell that releases the substance adds its "vote," and the light comes on when the votes are in. Biologists call this way of acting together **quorum sensing**.[^quorum_sensing_review]

But do the bacteria really count each other? Picture a patch of voters clinging to a stone. Keep every cell in its place. What happens to the vote when water starts to flow past?

![Calculated. The cells release their signal at the same rate on both sides. Shading shows how much has gathered after 1 s; the curves give the mean through the layer. With water flowing overhead, loss almost catches up with production. The response of the cells is left out. Sources: [Dalwadi and Pearce 2021](https://doi.org/10.1073/pnas.2022312118) ([Table S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC7958174.1/pnas.2022312118.sapp.pdf), [parameters](https://github.com/philip-pearce/quorum-flow/tree/75b34cd38e8909a52f6bc30a72cf6659de913030)).](../sources/img/ch6_signal.png){#fig-signal-flow}

Follow the dashed line. It flattens out, although the cells have not stopped sending, because the water takes the signal away almost as fast. On the other side, where the water is still, as if under a lid, about seven and a half times as much has gathered in the same second.[^signal_calculation] Same voters, different result.

A poor way to count, then, if the answer depends on the water as well as on the neighbors. Rosemary Redfield asked whether it might be a good way to find out something else.[^redfield_qs] If water carries the signal off this fast, it will carry off an enzyme too, and the cell would be paying for a meal eaten downstream. Perhaps the signal is a cheap scout sent out before the expensive tools. The two readings do not exclude each other, and which one fits has to be found out species by species.

Back to our colony. *B. subtilis* also talks to its neighbors. Its signals are short pieces of protein, and some of them have a say in the hardest choice a starving cell can make.[^miller_quorum]

## A road with no way back

If the hunger does not end, a *B. subtilis* cell has one last resort. It can turn into a spore, which sits out heat, drought, ultraviolet light and chemical attack and wakes when life is good again.[^setlow_spore] The price is high: more than a hundred genes working in sequence for hours,[^stragier_sporulation] and one of two lives.

It begins with a wall that goes up close to one end of the rod and leaves two unequal cells. The larger one, the mother, wraps its membrane around the smaller. A dividing bacterium usually leaves two cells that can divide again, but here only the smaller one will carry on the line. And if food comes back while all this is going on?

![Schematic. Top: how the small compartment becomes a spore. The hours are times at which samples of a starving culture of *B. subtilis* were taken. Bottom: a separate test, in which cells were given food again at different stages. Sources: [Hosoya et al. 2007](https://doi.org/10.1128/JB.01738-06), [Dworkin and Losick 2005](https://doi.org/10.1016/j.cell.2005.02.032), [Parker et al. 1996](https://doi.org/10.1099/13500872-142-12-3445).](../sources/img/ch6_spore.png){#fig-spore}

Before the wall forms, a meal can bring growth back. Soon after it, different genes come on in the two compartments and close the way back for both.[^sporulation_commitment] The mother goes on dressing the spore in its protective layers. In the end it breaks open, and the spore goes free.

A cell that starts down this road too early misses the next meal. A cell that starts too late may not finish. What would you give for a few more hours to wait?

## Cannibals

Some cells pay with their sisters.

![Schematic. The story as it was first told: unprotected cells burst, and what spills out feeds the sisters that make the toxin. The same patch of *Bacillus subtilis* is shown at three moments. Color shows how strongly each cell responds to hunger through the protein Spo0A. Cells that make the toxin survive, and so do those protected from it. The number of cells and the distances are symbols.](../sources/img/ch6_cannibalism.png){#fig-cannibalism}

In a starving cell a protein called Spo0A becomes active. It switches on the genes that lead to a spore, but not all at once. Some genes need a lot of active Spo0A, while others make do with little, and among those are the genes of a poison.[^spo0a_thresholds] So a cell can arm itself before it has set out on the road to a spore.

It releases the poison, a small protein known as SDP. Sisters without enough protection burst, and what was inside them spills out.[^ellermeier_cannibalism] In the story as it was first told, the rest is simple.

The killers eat the dead.

The poison does buy them time before they have to make spores, and the meal seemed to explain it: a cell that has eaten can afford to wait. But a recent study found few dead cells, and its authors offer another explanation. Perhaps the toxins help the colony grow outward, to fresh food.[^friebel2026]

However the poison helps, it spreads in all directions. Why does it not kill the cell that made it? A protein in the cell's own membrane protects it, and when the poison comes, the cell can make more of that protein. But two brakes have to be released first. One is a second protein, a watchman that normally sits on the DNA and keeps production down. Experiments suggest that when the poison arrives, the protective protein catches this watchman and holds it at the membrane, away from the DNA. So the poison itself releases the first brake. The other is released by Spo0A, the protein that hunger awakens.[^sdp_immunity] In the poisoner Spo0A is already active, and its defense goes up. A sister next door, where Spo0A has barely stirred, meets the same poison with the second brake still on.

## What survives a wash?

The colony has split into killers and victims. It is tempting to think that inside each cell a switch has flipped, one way or the other. How would you find out whether a cell contains a real switch, one that stays where it was put?

Give it a signal, wash the signal away, and come back tomorrow.

Timothy Gardner, Charles Cantor and James Collins built such a switch in *E. coli* out of two genes, each of which made a protein that silenced the other. A fluorescent marker showed which of the two had the upper hand. They split a dim culture in two and added a chemical to one half. It lit up. Six hours later both halves were washed and given the same fresh medium. Another 22 hours went by. One culture was still bright, the other still dim.[^gardner_toggle]

The cells lived in the same broth, but they remembered different pasts. A system that can rest in either of two stable states under the same conditions is called **bistable**.[^ferrell_bistable] The memory does not come free with the wiring: another circuit, built to the same plan, lost its glow after the wash.

And our cannibals? Arnaud Chastanet and his colleagues made cells light up in response to Spo0A. They saw every shade from dim to bright, and no clear line between two groups.[^spo0a_heterogeneity] How could such a range of shades give two different fates? Perhaps slightly different cells meet the same hunger, and one crosses a threshold that its neighbor just misses. That would take no two-way switch. But nobody washed the signal away here, so whether these cells remember it is still open. Tomorrow you can count the spores and learn how many cells went to the end of the road, but not how many stable states Spo0A has.

Perhaps the mixture is even an advantage. When nobody can tell whether food will return, a colony that does several things at once may have someone who guessed right. Biologists call this bet-hedging; in these experiments nobody measured whether it pays.

For anyone who wants to describe such a colony with a model, though, the experiments carry a warning. Behind a single number for "biomass" there may be growing cells, poisoners and future spores, and the same hunger will push each of them a different way.

## Hunters

*Bacillus subtilis* poisons its own. *Myxococcus xanthus*, another inhabitant of the soil, goes after other bacteria.

Watch a single hunter. It glides up to a cell of *E. coli*, touches it, and the prey is dead. No pack is needed for that. But then something odd happens. In one study about 72 percent of lone hunters moved on before the dead cell had been properly broken down.[^zhang_solitary] They killed and left the table.

But *Myxococcus* also hunts as a swarm: cells glide side by side and release enzymes that digest the prey and antibiotics that may help to kill it.[^berleman_predation] What one hunter leaves behind, a neighbor can pick up. A single cell can kill. A swarm can clear the plate.

And when there is no one left to hunt? Watch which way they go. Streams of cells turn toward one another, and where they meet, the rods climb over each other into a mound.[^kaiser_fruiting] It is the beginning of a fruiting body. Now cut through it, down to the ground.

![Schematic. Left: a swarm of *Myxococcus xanthus* reaches its prey. Right: later, with the food gone, the cells gather into a mound. Hatching marks cells that have broken open. Only the section below is to scale. Rods remain under the future spores and around the edge. The number and position of the cells are illustrative. Sources: [Zhang et al. 2020](https://doi.org/10.1128/AEM.02286-19), [Lee et al. 2012](https://doi.org/10.1128/JB.06756-11), [Hoiczyk et al. 2009](https://doi.org/10.1111/j.1365-2958.2009.06879.x), [Bhat et al. 2014](https://doi.org/10.1128/mBio.00939-13).](../sources/img/ch6_myxococcus.png){#fig-myxococcus}

About 100,000 cells gather in one mound. Inside, whole rods shorten, round up and become spores. There is no mother cell here that has to break open, and yet cells do break open: in one laboratory culture most of them had burst after two days of hunger.[^ch06_lee_cell_fates] Whether the survivors fed on them is still an open question. And some cells neither burst nor became spores. They stayed long and thin, and you can see them at the foot of the mound.

So a place among the spores is worth a great deal, and not everyone gets one.

## Who gets to be a spore?

Grow two strains of *Myxococcus* separately and let them starve. One makes plenty of spores. The other hardly manages any. Now mix them before the hunger begins. The poor builder may end up with a larger share of the spores than its share of the starting crowd. That is how you catch a cheat: it does badly alone and well at others' expense.

What happens if the game is repeated? Francesca Fiegna and Gregory Velicer let the spores germinate, let the cells multiply, starved them again, and so on, round after round. In some mixtures the cheats held on. In others they vanished. And in some they did so much harm that the whole population died out, cheats included.[^fiegna_mixtures]

Then came a stranger result. The descendant of a cheat, which could not make spores without help, learned to do so again. A single mutation was enough. It beat both the honest strain and its own cheating ancestor, which could no longer exploit it.[^fiegna_myxo]

So why have cheats not taken over the world? Kinship is one answer. If your neighbors are your close relatives, helping them helps copies of your own genes.[^hamilton_kin][^west_kin] But it has a reverse side. The same relatives crowd at the same table, and the more they have to compete with one another, the less the help is worth.[^griffin_cooperation] Nor is kinship a guarantee: even genetically similar strains of *Myxococcus* from one patch of soil, 16 by 16 centimeters, can be bitter enemies.[^velicer_myxo]

## The social contract

Who owns the meal? The hunter that killed the prey may already be far away when its neighbors arrive. Next time an enzyme from one of those neighbors will help to break down the catch, and our hunter will eat too. Nobody signed this contract, and it has a loophole: you can come to the table with empty hands. It holds as long as those who pay leave, on the whole, no fewer descendants than those who do not.

Signals, poisons with their antidotes, death that feeds the neighbors, all this is found in bacteria whose lines parted very long ago.[^nadell_biofilm] Either it is ancient, or it was invented many times over. Living side by side, at any rate, is old: if the rocks of Chapter 4 are read rightly, mats were growing billions of years before there was anyone to look at them.

One bacterium kills another, and the contents of the dead cell feed the survivor. What happens when one cell ends up inside another and both stay alive?

## Takeaway

What the hungry colony has shown us:

- A cell can sense a shortage before its energy runs out. When amino acids seemed to run short, *B. subtilis* cut back the building of ribosomes as its GTP fell, though its ATP had not.
- Quorum sensing lets many cells act at once. A weak signal could mean few neighbors or fast washout. The signal alone cannot tell us which.
- Turning into a spore is a one-way road soon after the uneven division. *B. subtilis* can put it off with a poison that kills its unprotected sisters.
- Different fates do not prove that there is a switch with two stable states. For that, cells with different pasts must stay different under the same conditions.
- Whoever feeds others can be exploited. Kinship helps cooperation to last, and competition among relatives works against it.

## Check the numbers {#book-problem-06 .unnumbered}

About 100,000 *Myxococcus* cells gather to make a mound. Could that many rods fit inside the mound in the table? What if every rod became a round spore?

Give the cells as much room as possible. Enclose the mound in a cylinder 100 µm across and ignore the gaps between cells. Treat rods as cylinders and spores as spheres. For radius $r$ and height $h$, a cylinder occupies $\pi r^2h$ and a sphere $4\pi r^3/3$. Take $\pi\approx3.1416$. The sizes in micrometers (µm) are approximate measurements from separate studies.

| Object | Dimension | Size (µm) |
|:---|:---|---:|
| Mound at 48 hours | Height | 35 |
| Mound at 48 hours | Diameter | just under 100 |
| Rod | Length | 7 |
| Rod | Diameter | 1 |
| Spore | Diameter | 1.8 |

[Mound section](https://doi.org/10.1111/j.1365-2958.2009.06879.x), [cell sizes](https://doi.org/10.1128/mBio.00939-13) and [cell count estimate](https://doi.org/10.1128/JB.06756-11).[^kaiser_fruiting]

[Table (XLSX)](https://pycckuu.github.io/the-book/courses/tables/problems.xlsx) · [CSV](https://pycckuu.github.io/the-book/sources/figures/data/ch6_myxococcus.csv) · [Answer to Chapter 6](https://pycckuu.github.io/the-book/workbook.html#answer-06), also in [*Modeling* (PDF)](https://pycckuu.github.io/the-book/modeling-en.pdf#nameddest=book-answer-06)

[^social_evolution]: For a review of social evolution theory applied to microorganisms -- including cooperation, altruism, and public goods -- see West et al. (2006). [@West2006]

[^flemming_biofilm]: The biofilm matrix is composed of extracellular polysaccharides, proteins, and DNA that encases cells in a self-produced structure; see Flemming and Wingender (2010) for a comprehensive review. [@Flemming2010]

[^krasny_hunger]: Krásný and Gourse, "An alternative strategy for bacterial ribosome synthesis: *Bacillus subtilis* rRNA transcription regulation," *The EMBO Journal* 23 (2004), 4473-4483, [doi:10.1038/sj.emboj.7600423](https://doi.org/10.1038/sj.emboj.7600423), Figures 4 and 6. The activity followed was that of ribosomal RNA promoters. The fall in GTP and in promoter activity depended on ppGpp, the alarm molecule of bacterial starvation. When carbon was limited instead, ATP did fall. [@KrasnyGourse2004]

[^nealson_light]: Nealson, Platt, and Hastings, "Cellular Control of the Synthesis and Activity of the Bacterial Luminescent System," *Journal of Bacteriology* 104 (1970), 313-322, [doi:10.1128/jb.104.1.313-322.1970](https://doi.org/10.1128/jb.104.1.313-322.1970). [@Nealson1970]

[^eberhard_activator]: Eberhard, "Inhibition and Activation of Bacterial Luciferase Synthesis," *Journal of Bacteriology* 109 (1972), 1101-1105, [doi:10.1128/jb.109.3.1101-1105.1972](https://doi.org/10.1128/jb.109.3.1101-1105.1972). The activator was seen in a minimal medium. A rich broth also contained an inhibitor, which the bacteria removed as they grew. [@Eberhard1972]

[^quorum_sensing_review]: For a comprehensive review of quorum-sensing architectures and their role in coordinating population-level behavior, see Waters and Bassler (2005). [@WatersBassler2005]

[^squid_light]: In the sea, glowing bacteria can crowd together inside a small squid. Researchers have watched one species, *Vibrio fischeri*, settle in the light organ of newly hatched squid: McFall-Ngai and Ruby, "Symbiont Recognition and Subsequent Morphogenesis as Early Events in an Animal-Bacterial Mutualism," *Science* 254 (1991), 1491-1494, [doi:10.1126/science.1962208](https://doi.org/10.1126/science.1962208). [@McFallNgaiRuby1991]

[^signal_calculation]: The figure solves $\partial C/\partial t = D\,\partial^2 C/\partial z^2 + \rho q - kC$ in a layer 10 µm thick, starting from zero, with $D=500$ µm$^2$/s, a cell fraction $\rho=0.1$, production $q=1$ nM/s and decay $k=10^{-4}$ s$^{-1}$. The floor is sealed. The surface is either sealed too or loses signal to flowing water by the steady mass-transfer law of Dalwadi and Pearce (their equations 5 and 6) halfway along a patch 20 µm long at a Péclet number of 100. The parameters are the authors' model estimates. The start of the flow, diffusion along the layer, and the binding of the signal are left out. [@DalwadiPearce2021; @QuorumFlowParameters]

[^redfield_qs]: Redfield (2002) argued that quorum sensing may often function as "diffusion sensing" -- measuring how well secreted molecules accumulate locally -- rather than as a true census of cell number. [@Redfield2002]

[^miller_quorum]: Quorum sensing is used by both Gram-negative and Gram-positive bacteria to regulate diverse activities, from virulence and competence to sporulation and biofilm formation; see Miller and Bassler (2001). [@MillerBassler2001]

[^setlow_spore]: *Bacillus subtilis* endospores exhibit extreme resistance to wet heat (surviving temperatures that rapidly kill growing cells), radiation (withstanding UV and gamma rays at doses lethal to vegetative cells), and chemical assault (including oxidizers, aldehydes, and detergents); see Setlow (2006). [@Setlow2006]

[^stragier_sporulation]: Sporulation in *B. subtilis* is controlled by a cascade of sigma factors controlling more than 125 genes in a temporal and spatial sequence; see Stragier and Losick (1996). [@Stragier1996]

[^sporulation_commitment]: Parker et al. (1996) place the point of no return soon after the uneven division. Dworkin and Losick, "Developmental Commitment in a Bacterium," *Cell* 121 (2005), 401-409, [doi:10.1016/j.cell.2005.02.032](https://doi.org/10.1016/j.cell.2005.02.032), found that neither compartment could return to growth after division, and that cells lacking two proteins, SpoIIQ and SpoIIP, could. The hours in the figure are the sampling times of Hosoya et al. (2007). The coat begins to form while the small cell is still being engulfed; see McKenney and Eichenberger (2012). Commitment does not guarantee a finished spore; see Narula et al. (2012). [@Parker1996; @DworkinLosick2005; @Hosoya2007; @McKenneyEichenberger2012; @Narula2012]

[^spo0a_thresholds]: Fujita, González-Pastor, and Losick, "High- and Low-Threshold Genes in the Spo0A Regulon of *Bacillus subtilis*," *Journal of Bacteriology* 187 (2005), 1357-1368, [doi:10.1128/JB.187.4.1357-1368.2005](https://doi.org/10.1128/JB.187.4.1357-1368.2005). Table 3 and Figure 5 distinguish low-threshold Sdp regulation from high-threshold sporulation genes in PY79-derived strains. Spo0A abundance, inducible expression, reporters, and binding assays constrain the interpretation; they do not directly measure every cell's Spo0A~P or prove two attractors. [@Fujita2005]

[^friebel2026]: González-Pastor et al. (2003) proposed that the food delays the spores. Friebel et al. (2026) counted about 62 percent spores in colonies without the three known toxins and 29 percent with them, but found few dead cells. They suggest that the toxins help the colony spread toward fresh food. [@GonzalezPastor2003; @Friebel2026]

[^ellermeier_cannibalism]: González-Pastor et al. (2003) gave cannibalism its name; Ellermeier et al., "A Three-Protein Signaling Pathway Governing Immunity to a Bacterial Cannibalism Toxin," *Cell* 124 (2006), 549-559, [doi:10.1016/j.cell.2005.11.041](https://doi.org/10.1016/j.cell.2005.11.041), worked out the defense. The toxin SDP is cut out of a longer protein, SdpC; see Pérez Morales et al. (2013). These experiments set no general limit of cell density below which cannibalism does not work, and no energy balance for it. [@GonzalezPastor2003; @Ellermeier2006; @PerezMorales2013]

[^sdp_immunity]: In this model from the same work the protective protein is SdpI, the watchman is the repressor SdpR, and the second brake is the repressor AbrB, whose hold is loosened by active Spo0A. Whether SdpI and SdpR touch directly was not established. [@Ellermeier2006]

[^gardner_toggle]: Gardner, Cantor, and Collins, "Construction of a genetic toggle switch in *Escherichia coli*," *Nature* 403 (2000), 339-342, [doi:10.1038/35002131](https://doi.org/10.1038/35002131). Box 1 and Figure 2 set out parameter conditions; Figure 4 and pp. 340-342 report pulse/withdrawal experiments in strain JM2.300. The synthetic pTAK117 states persisted for 22 hours after inducer removal, whereas the same mutual-inhibition architecture in pIKE105 was monostable. Neither result establishes native Spo0A hysteresis or permanent memory. [@Gardner2000]

[^ferrell_bistable]: James Ferrell, "Self-perpetuating states in signal transduction: positive feedback, double-negative feedback and bistability," *Current Opinion in Cell Biology* 14 (2002), 140-148, [doi:10.1016/S0955-0674(02)00314-9](https://doi.org/10.1016/S0955-0674(02)00314-9). Figure 2 (p. 141) distinguishes hysteresis from persistence after withdrawal; pp. 142-144 discuss the kinetic conditions needed for bistability. This is an explanatory review, not a native Spo0A experiment. [@Ferrell2002]

[^spo0a_heterogeneity]: Chastanet et al., "Broadly heterogeneous activation of the master regulator for sporulation in *Bacillus subtilis*," *PNAS* 107 (2010), 8486-8491, [doi:10.1073/pnas.1002499107](https://doi.org/10.1073/pnas.1002499107), Figure 4, report broad, non-bimodal Spo0A-target reporter distributions after nutrient downshift. Russell et al., "Noise in a phosphorelay drives stochastic entry into sporulation in *Bacillus subtilis*," *The EMBO Journal* 36 (2017), 2856-2869, [doi:10.15252/embj.201796988](https://doi.org/10.15252/embj.201796988), Figures 2-4 and 7, follow NCIB3610-derived cells under continuously supplied microfluidic starvation conditions. Their trajectories differ from previously reported multi-cycle pulses on agarose pads. Strain, medium, history, and observation method matter; reporters are activity proxies, and these studies do not test native Spo0A hysteresis. [@Chastanet2010; @Russell2017]

[^zhang_solitary]: Wenchao Zhang et al., "Dynamics of Solitary Predation by *Myxococcus xanthus* on *Escherichia coli* Observed at the Single-Cell Level," *Applied and Environmental Microbiology* 86 (2020): e02286-19, [doi:10.1128/AEM.02286-19](https://doi.org/10.1128/AEM.02286-19). The authors tracked single cells under the microscope; the percentage belongs to that experiment. [@Zhang2020Solitary]

[^berleman_predation]: Berleman and Kirby (2009) describe how antibiotics and enzymes may help *M. xanthus* kill and digest prey. [@BerlemanKirby2009]

[^kaiser_fruiting]: Kaiser (2004) reviews the signals that guide the cells; Lee et al. (2012), Introduction, give the figure of about 100,000 cells in a mound. The section in the figure follows the size reported by Hoiczyk et al. (2009), Figure 3, about 35 by 100 µm; cell sizes are from Bhat et al. (2014). [@Kaiser2004; @Lee2012CellFates; @Hoiczyk2009; @Bhat2014]

[^ch06_lee_cell_fates]: Lee, Holkenbrink, Treuner-Lange, and Higgs, "Myxococcus xanthus Developmental Cell Fate Production," *Journal of Bacteriology* 194 (2012), 3058-3068, [doi:10.1128/JB.06756-11](https://doi.org/10.1128/JB.06756-11). In submerged cultures of strain DZ2 about 64 percent of the cells lysed between 24 and 48 hours, after an initial rise in cell number (Figure 1B). The share differs between strains and conditions. [@Lee2012CellFates]

[^fiegna_mixtures]: Fiegna and Velicer, "Competitive fates of bacterial social parasites: persistence and self-induced extinction of *Myxococcus xanthus* cheaters," *Proceedings of the Royal Society B* 270 (2003), 1527-1534, [doi:10.1098/rspb.2003.2387](https://doi.org/10.1098/rspb.2003.2387). [@FiegnaVelicer2003]

[^fiegna_myxo]: Fiegna, Yu, Kadam, and Velicer, "Evolution of an obligate social cheater to a superior cooperator," *Nature* 441 (2006), 310-314, [doi:10.1038/nature04677](https://doi.org/10.1038/nature04677). [@Fiegna2006]

[^hamilton_kin]: Hamilton's rule (rB > C) formalizes kin selection: altruistic behavior is favored when the benefit to relatives (B), weighted by relatedness (r), exceeds the cost to the actor (C); see Hamilton (1964). [@Hamilton1964a; @Hamilton1964b]

[^west_kin]: West et al. (2007) review the application of kin selection theory to microbial systems, showing that relatedness structure in biofilms and colonies can maintain cooperation. [@West2007]

[^griffin_cooperation]: Griffin et al. (2004) showed experimentally in *Pseudomonas aeruginosa* that higher relatedness favors cooperative siderophore production, while more local competition among relatives selects against it. [@Griffin2004]

[^velicer_myxo]: Vos and Velicer (2009) found strong developmental antagonisms even among genetically similar *M. xanthus* isolates from a single population. It came from a patch of soil 16 by 16 cm ([Vos and Velicer 2006](https://doi.org/10.1128/AEM.72.5.3615-3625.2006)). [@VelicerVos2009]

[^nadell_biofilm]: Miller and Bassler (2001) review quorum sensing across bacteria; Nadell et al. (2016) review life in biofilms. [@MillerBassler2001; @Nadell2016]
