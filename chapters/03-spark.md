---
title: "Spark"
---

Imagine you find a book.

Not an ordinary book: this one is written in a language you have never seen, on pages that crumble in your hands, and only a special machine can copy it. The instructions for building the machine are in the book.

With one working machine you could save the instructions. With the instructions you could build another machine. But how would you start if you had neither?

In a living cell the book is DNA and the machines are proteins. Proteins copy the DNA, and how to make them is written in the DNA itself. A dividing cell passes on both, so for the cell the question never comes up. At the very beginning it must have. Could anything have been copied before there were proteins to copy it?

A way out came from a molecule known mainly as a go-between.

## The middleman steps forward

RNA stands between DNA and proteins. A stretch of DNA is copied into RNA, and a ribosome, the cell's assembly bench for proteins, reads the copy and builds the protein. For two decades the roles seemed clear: RNA passes the text along, proteins do the chemistry.

In the early 1980s, Thomas Cech's laboratory in Boulder was studying a single-celled pond creature called *Tetrahymena*. One of its RNA molecules is made too long. A stretch in the middle has to come out and the two ends have to be joined. Cech's group was looking for the protein that does the cutting. They could not find it. They boiled the RNA with detergent and treated it with enzymes that destroy proteins, and the stretch still came out. Was some protein clinging to the RNA through all of that?[^ch03-cech-lecture]

In 1982 Kelly Kruger and her colleagues in Cech's laboratory reported a way to find out. They made the RNA from scratch in a test tube, so that it had never been inside *Tetrahymena*. The enzyme they used to make it, taken from a bacterium, was itself a protein, so they removed it before the test. Otherwise it could have been suspected of doing the cutting. They added salts and a small molecule that attaches to the stretch as it leaves. Out came exactly the piece they expected, 413 letters long, and the ends joined. There was no protein left to blame. The RNA had cut itself.[^ch03-ribozyme-discovery]

The next year the groups of Sidney Altman and Norman Pace took apart an enzyme made of RNA and protein, one that trims other RNA molecules to size. With enough magnesium in the water, the RNA part did the trimming alone, on one molecule after another.[^ch03-ribonuclease-p] RNA was not just carrying information; it was *doing chemistry*. An RNA that speeds up a reaction is called a **ribozyme**. Cech and Altman shared the 1989 Nobel Prize for the discovery.[^nobel1989]

Now go back to the book and the machine. If one kind of molecule can hold a text *and* do work, perhaps in the beginning they were the same thing: an RNA that carried the instructions and also did the copying. DNA and proteins could have taken over later, each better at one of the two jobs. This idea is called the **RNA world**.[^markov2010a][^orgel2004]

![Schematic. Solid arrows show what happens in cells today: DNA holds the instructions for proteins, and proteins help copy DNA. Below, one folded RNA carries letters and splits another molecule. The dashed loop is the hypothesis: could RNA once have copied itself?](../sources/img/ch3_rna_world.png){#fig-rna-world}

What would such a molecule have to do? To see that, we need to look at how RNA is put together.

![Schematic. Left, one unit of RNA. Right, two strands. Follow the gold circles along a strand: each phosphate ties one sugar to the next. Then look across: the letters show which bases pair. The order of the letters is only an example.](../sources/img/ch3_rna_links.png){#fig-rna-links}

One unit has three parts. A **base** is the letter; RNA has four of them, A, C, G and U. The base sits on a sugar, ribose. A phosphate ties that sugar to the next one, and so the chain grows. The whole unit is a **nucleotide**. The letters carry the text. The sugar and phosphate are the spine that keeps the letters in order.[^rna_bases]

Letters also stick to one another, A to U and C to G, and both of RNA's talents come from that. If two stretches of one strand match, they pair up, and the strand folds. A fold can have a pocket where a reaction runs, which is how a string of letters becomes a tool. And if loose nucleotides line up along a strand, each opposite its partner, they can be joined into a second strand. This one is not a copy yet. It is more like a photographic negative: U where there was A, G where there was C. Copy the negative the same way, and the original text comes back.

So a self-copying RNA has to do two things: make its own negative, and then make itself from the negative. For decades no ribozyme managed it. The copiers built in laboratories were long, from 150 to 300 letters, and that is a lot of text to copy. In 2001 the best of them added up to 14 letters. In 2013 a descendant copied up to 206, a little more than its own length, but only from a strand chosen to be easy.[^ch03-copiers]

![Data. RNA copiers made in laboratories (green) and what they copied (gold), drawn to one scale. The long copiers never made a whole strand of themselves. The short one made both strands it would need, in two separate experiments. Sources: [Johnston et al. 2001](https://doi.org/10.1126/science.1060786), [Attwater et al. 2013](https://doi.org/10.1038/nchem.1781), [Gianni et al. 2026](https://doi.org/10.1126/science.adt2760).](../sources/img/ch3_copiers.png){#fig-copiers}

In 2026 Edoardo Gianni, Philipp Holliger and their colleagues reported the opposite approach. They searched random RNA for a small copier, found one, and trimmed it to just 45 letters. They called it QT45. In one experiment it made its own negative. In another, given the negative, it made itself.[^ch03-qt45] It was no sprinter. The work took 72 days in ice, the RNA was supplied in ready-made pieces, mostly three letters long, and about two strands in a thousand were finished. Nobody has yet made the two steps run on, round after round, without help. One obstacle is visible in the drawing of paired strands: two strands that fit each other so well do not like to come apart.

Still, a molecule that can do both halves of the job exists. Where on the early Earth could something like it have formed?

## Where it happened

A test tube is a comfortable place. The right ingredients are there, close together, and nobody pours in a lake of water. In nature that is the first difficulty. In open water the parts of RNA would drift apart long before they met, and warm water slowly takes finished RNA apart again. So whatever the place was, it had to crowd the ingredients together.

Three kinds of places are discussed most, and each does its crowding in a different way: ice, springs on the seafloor, and pools that dry out. For each one let us ask the same two questions. What does the place do by itself? And what did the experimenters have to bring?

**First, ice.** QT45 worked in ice, which sounds like the worst place for chemistry. But when salty water freezes, the crystals are made of water alone. Everything dissolved is pushed into thin channels of brine between them, and there the molecules are packed together. The cold also helps RNA last longer. In such channels a different ribozyme, in an earlier experiment, extended RNA strands even at −19 °C.[^markov2010c] The experimenters brought the ribozyme, the strand to copy and the building blocks. Ice can help a copier work. It does not explain where the first copier came from.

**Second, alkaline springs on the seafloor.** Here the place supplies energy. Water that has reacted with the rock comes out alkaline and rich in hydrogen, and meets seawater that is more acidic and carries carbon dioxide. Where they mix, minerals settle out and build thin walls, with one kind of water on each side. Tiny pores in such walls could also trap molecules and gather them.[^mineral_catalyst] In 2020 Reuben Hudson and his colleagues built such a wall of iron and nickel sulfides in a tiny channel. With hydrogen on one side and carbon dioxide on the other, they obtained formate, one of the simplest organic compounds. When they greatly reduced or removed the difference in acidity, they could no longer detect any formate.[^ch03-ph-gradient] So a natural spring of this kind might make small organic molecules from gas and rock. From formate to a nucleotide is still a long way.

**Third, pools on land.** Near a volcano or on a tidal flat, a pool can dry out and fill again, many times. As the last film of water disappears, the molecules in it are pressed together, and losing water is just what nucleotides need in order to join. Sudha Rajamani and her colleagues dried and wetted a mixture of nucleotides and lipids, the fatty molecules that membranes are made of. They found chains resembling RNA. When the water came back, some of the chains were inside tiny lipid bubbles, a little like cells.[^ch03-wet-dry-experiment][^damer2020] But the heat and acid that help to join the chains can also strip off their letters: in 2015 Rajamani's own laboratory found chains that had lost most of them. And the nucleotides came out of a bottle.

![Schematic. Three experiments explore what might happen in ice, at an alkaline vent or in a drying pool. Read each column from top to bottom: the place, what an experiment showed, and the question it leaves open. The three experiments started from different ingredients. Experiments: [Attwater et al. 2013](https://doi.org/10.1038/nchem.1781), [Hudson et al. 2020](https://doi.org/10.1073/pnas.2002659117), [Rajamani et al. 2008](https://doi.org/10.1007/s11084-007-9113-2).](../sources/img/ch3_three_settings.png){#fig-three-settings}

Put side by side, the three do not look like rivals. One might make simple organic molecules, one joins units into chains, one helps a copier work. Different steps may have happened in different places, if the products could survive the journey.

But notice what none of the three explains. In the pool the nucleotides already had their phosphate. In the ice it came with the building blocks. In the vent the researchers put it into the water themselves. Where would nature get the phosphate?

## The phosphorus problem

Look once more at the gold circles in the drawing of RNA. Every link between two sugars is a phosphate. The 413 letters that *Tetrahymena* cuts out are held together by 412 of these links. Without phosphate there are letters, but no text.

Phosphorus is not rare in rocks. The trouble is water. Calcium can remove phosphate from water by forming apatite, the mineral in our teeth. Most natural water holds only about a millionth of a mole of phosphate per liter. Experiments that attach phosphate to the parts of RNA commonly use a hundred thousand to a million times more.[^tonercatling2020]

So what if something else took the calcium first?

That is what happens in Last Chance Lake, a shallow lake in the interior of British Columbia. Springs feed it with water rich in carbonate. Carbonate binds calcium and takes it to the bottom. With little calcium left to bind it, most of the phosphate stays behind. Then the sun does the rest: water leaves, phosphate does not. Sebastian Haas and his colleagues followed the lake through three seasons. In water from a spring that feeds it they measured 0.0057 millimoles of phosphate per liter. In the September brine they measured 37, more than six thousand times as much.[^haas2024]

![Data. Each dot is one water sample from Last Chance Lake or a spring that feeds it, 2021 and 2022. Saltier samples generally hold more phosphate. Five samples from June almost coincide, near 3 mM. Each step on either scale is a factor of ten. The unit mM is a thousandth of a mole per liter. The lake above is a schematic. Source: [Haas et al. 2024](https://doi.org/10.1038/s43247-023-01192-8) ([data](https://doi.org/10.6084/m9.figshare.23907951)).](../sources/img/ch3_phosphate.png){#fig-phosphate}

Would RNA put up with such water? In 2024 Zachary Cohen and his colleagues tried it. They collected water from the lake, and in it strands of RNA began to grow along a ready strand about as fast as in the usual laboratory solution, though after three days fewer of them had got far. A ribozyme hardly worked there until the water was made less alkaline.[^ch03-soda-lakes] Whether there were such lakes when life began is so far a matter of models, not of finds.

Phosphorus could also have come from the sky. Iron meteorites carry it in a different mineral, schreibersite, where it is bound to iron and nickel instead of oxygen. Matthew Pasek and Dante Lauretta showed that when a mineral of this kind corrodes in water, it releases several phosphorus compounds, some of them more reactive than ordinary phosphate.[^pasek2005] Lightning can make the same mineral: it has been found in a lump of glass that a strike had melted out of clay soil.[^hess2021]

So there are ways to get phosphorus into water and ways to concentrate it. Which of them fed the first RNA, if any, we do not know.

Meteorites and vents have something in common. In both, iron and nickel take part in the chemistry. Cells have not given that up.

## Metals at the active site

How does a cell take electrons from hydrogen? A bacterium called *Desulfovibrio gigas* has an enzyme for it, a hydrogenase. The place in an enzyme where the reaction happens is called the **active site**. In this enzyme its heart is not protein but metal: one atom of nickel and one of iron, buried deep inside.[^ch03-hydrogenase]

That leaves a puzzle. If hydrogen is split deep inside the protein, how do its electrons get out?

![Data. One hydrogenase at two scales. Above, the whole protein, its chains drawn as pale ribbons. Below, only the metal atoms and their sulfur, enlarged. The arrows show the inferred path of electrons when the enzyme splits hydrogen. Source: [Volbeda et al. 1995](https://doi.org/10.1038/373580a0) ([coordinates](https://doi.org/10.2210/pdb1frv/pdb)).](../sources/img/ch3_hydrogenase.png){#fig-hydrogenase}

They cross on stepping stones. Three small groups of iron and sulfur atoms stand in a row between the active site and the surface, close enough for an electron to pass from one to the next. The protein holds them in place, like the plastic around a wire.

Such iron-sulfur groups are found throughout life. And one of their shapes is known to people who do not study life at all.

![Data. The same cube, four iron and four sulfur atoms, at the same scale. Left, in ferredoxin, a small bacterial protein that carries electrons. Right, in greigite, an iron sulfide mineral, where the pattern goes on in every direction. In the mineral the cube is slightly larger. One nanometer (nm) is a billionth of a meter. Sources: protein, [Dauter et al. 1997](https://doi.org/10.1021/bi972155y) ([coordinates](https://doi.org/10.2210/pdb2fdn/pdb)); mineral, [Skinner et al. 1964](https://www.crystallography.net/cod/9000123.html).](../sources/img/ch3_iron_sulfur.png){#fig-iron-sulfur}

A crystal and a protein, and in both the same little cube.[^ch03-cube] It may be a coincidence: iron and sulfur have only so many ways to fit together. But it may be a family likeness. Günter Wächtershäuser proposed that the first metabolism ran on the surface of iron sulfide minerals, and William Martin and Michael Russell placed it in the mineral walls of alkaline springs.[^ironsulfur_world][^mineral_catalyst] In this view proteins did not invent the chemistry. They inherited it. A short chain of amino acids wrapped around a scrap of mineral, held it, and made it work a little better, and longer chains took over from there.

How short could the first chain have been? In 2018 a group at Rutgers University designed one of only twelve amino acids. It holds one iron-sulfur cube, and it can take up and give back electrons hundreds of times.[^ch03-ambidoxin] A designed molecule cannot tell us what happened four billion years ago. It does show that the first step could have been small.

## How far back can we see?

So far we have worked forward, from water and rock toward life. We can also work backward, from life. Proteins are built from inherited instructions, and instructions change a little with every generation, so living cells carry their family history with them.

Take any two living things and follow their ancestors back. Sooner or later the two lines meet. Do it for all cells alive today, bacteria, archaea and ourselves, and all the lines meet in one ancestral population. It is called **LUCA**, the last universal common ancestor. It was not the first life. It is only as far back as this method can see.

In 2024 Edmund Moody and his colleagues estimated its age. They used genes that had already been copied inside the genome before LUCA, so that each pair of copies records the same later history twice. Dated fossils and chemical traces in rocks told them roughly how fast the letters change. Their answer is about 4.2 billion years, only some 350 million years after the Earth formed.[^moody2024]

![Data. The estimate puts LUCA after the oldest zircon and before the rocks of Isua. Above the line, minerals and rocks from Chapter 2 with their measured ages. At Isua it is the rocks that are dated; whether their graphite comes from life is still argued. Below the line, the age of LUCA, which is calculated, not measured. Sources: [Moody et al. 2024](https://doi.org/10.1038/s41559-024-02461-1); rocks and minerals, [Wilde et al. 2001](https://doi.org/10.1038/35051550), [Cameron et al. 2024](https://doi.org/10.2138/am-2023-9180), [Rosing 1999](https://doi.org/10.1126/science.283.5402.674), [Schidlowski 1988](https://doi.org/10.1038/333313a0), [Allwood et al. 2006](https://doi.org/10.1038/nature04764).](../sources/img/ch3_luca.png){#fig-luca}

If that is right, life was already far along when the oldest known rocks that might hold its traces were laid down. LUCA was no half-built cell. In the reconstruction it has about 2,600 proteins, about as many as bacteria have today. It probably lived without oxygen, on hydrogen and carbon dioxide, and gave off acetate, a close relative of the acid in vinegar.

It also seems to have carried parts of a defense system of the kind that bacteria use against viruses. You do not need a lock if there are no thieves. Tracing today's viruses back, Mart Krupovic, Valerian Dolja and Eugene Koonin also conclude that LUCA already had many kinds of them.[^krupovic2020] Patrick Forterre goes further: he suggests that DNA itself was a viral invention.[^forterre2006] If he is right, the book at the start of this chapter is printed on paper that the thieves invented. Most of this is still debated, but one conclusion is hard to avoid. By the time of LUCA, life was already a crowd.

What did all those cells live on, and where did their waste go?

## The recycling problem

The story of life's beginning is usually told as the story of one hero. First RNA, then proteins, then DNA, then a cell: a lonely molecule in a puddle, growing slowly more complicated. That version misses something. Living things use things up.

Let us follow a single atom of sulfur through three jars. In Chapter 1 we met a bacterium deep below South Africa that lives on hydrogen and turns sulfate into sulfide. The first jar is sealed. Put such a microbe in it, with plenty of hydrogen. It takes in a sulfate, uses it, and throws out sulfide. Our sulfur atom is still in the jar, but this microbe can do nothing more with it. When the last sulfate is gone, the meal is over.

Through the second jar water flows. It brings fresh sulfate and hydrogen and carries the sulfide away. As long as the flow keeps up, our microbe needs no one. A spring on the seafloor works like this, and life could have begun as a guest at such a table.[^braakman2013]

![Schematic. Follow the sulfur through three jars; only in the third does it go round. Diamonds are sulfate, rings are sulfide. In the third jar a second cell uses light to turn sulfide back into sulfate. Only some of the substances are drawn, and the number of symbols is arbitrary.](../sources/img/ch3_recycling.png){#fig-recycling}

Water runs through the third jar as well, but here our microbe gets a neighbor. Some bacteria use light to pull electrons from sulfide and build their bodies from carbon dioxide, and some of them take the sulfur all the way back to sulfate.[^ch03-sulfur-oxidation] One cell's waste is the other's food. Our atom goes round again, perhaps many times before the water carries it off. So the microbes can use more sulfate in a day than the water brings in.

It looks like something for nothing. It is not. The matter goes round, but the energy does not. Every turn needs fresh hydrogen and fresh light. Part of their energy goes into building new cells, and the rest leaves as heat. Sulfur here is a bucket on a rope. The first cell fills it with electrons from hydrogen, the second empties it into carbon dioxide and sends it back. The bucket can be used again and again. What it carries has to be supplied every time.

A lone cell can live only where the Earth lays the table. Cells that feed each other can stretch what they are given, and move to places where the Earth gives less.

## From spark to city

We began with a book and a machine that needed each other. RNA may have been both. We do not know where it first appeared, or how it got its phosphorus, or how life learned to use metals. But the parts of the answer are no longer only words. Given its negative, a strand of 45 letters makes itself in ice. A lake in Canada collects phosphate. Twelve amino acids hold a cube of iron and sulfur.

And at the end we have two cells that feed each other. How close do they have to live, so that the sulfide reaches the neighbor before the current takes it away?

In Western Australia, at Strelley Pool, there is a reef 3.43 billion years old, built in thin layers. Its shape and setting suggest that microbes built it, living together.[^stromatolites] We can count the layers in the stone. We cannot tell who lived in the top one, or whom they fed.[^microbial_mats]

To watch neighbors feed each other, we have to visit a community that is still alive. There are such places: a sheet of microbes on wet sand, layered like the reef, a city thinner than a finger. In the next chapter we will take it apart, one layer at a time.

## Takeaway

- RNA can carry a text and also do chemistry. It may have been the first molecule to copy itself.
- To copy itself, an RNA has to make its negative and then itself from the negative. One ribozyme, 45 letters long, has done both, in separate experiments and with help.
- Ice, seafloor springs and drying pools each solve a part of the problem. No experiment has gone all the way from rock and water to RNA.
- Many enzymes hold metals where the chemistry happens. The same iron-sulfur cube is found in proteins and in minerals, perhaps a trace of where the chemistry began.
- LUCA is the last ancestor shared by all living cells, not the first life. Its estimated age is about 4.2 billion years, and it was probably not alone.
- Matter can go round many times between cells that feed each other. Energy cannot.

## Check the numbers {#book-problem-03 .unnumbered}

Here are four of the bottles that came back from different parts of Last Chance Lake on 13 September 2022. Could all four samples have started with the same composition and lost different amounts of water to the sun?

Suppose only water escapes and everything dissolved stays in solution. The table gives grams (g) of dissolved solids and millimoles (mmol) of phosphate per liter (L). Compare the amount of phosphate per gram of solids. By what factor do the two most extreme values differ?

| Sample | Dissolved solids (g/L) | Phosphate (mmol/L) |
|:---|---:|---:|
| C030 | 364 | 19.82 |
| C032 | 371.3 | 28.52 |
| C034 | 358 | 37.19 |
| C035 | 462.3 | 35.95 |

Measurements by [Haas et al. 2024](https://doi.org/10.1038/s43247-023-01192-8) ([data](https://doi.org/10.6084/m9.figshare.23907951)).[^haas2024]

[Table (XLSX)](https://pycckuu.github.io/the-book/courses/tables/problems.xlsx) · [CSV](https://pycckuu.github.io/the-book/sources/figures/data/ch3_lake_phosphate.csv) · [Answer to Chapter 3](https://pycckuu.github.io/the-book/workbook.html#answer-03), also in [*Modeling* (PDF)](https://pycckuu.github.io/the-book/modeling-en.pdf#nameddest=book-answer-03)

[^ch03-cech-lecture]: Thomas R. Cech, "Self-Splicing and Enzymatic Activity of an Intervening Sequence RNA from Tetrahymena," [Nobel Lecture](https://www.nobelprize.org/uploads/2018/06/cech-lecture.pdf), December 8, 1989. He tells how the search for the protein went. [@CechLecture1989]

[^ch03-ribozyme-discovery]: Kelly Kruger et al., "Self-splicing RNA: autoexcision and autocyclization of the ribosomal RNA intervening sequence of Tetrahymena," *Cell* 31 (1982): 147--157, [DOI:10.1016/0092-8674(82)90414-7](https://doi.org/10.1016/0092-8674(82)90414-7). The test-tube RNA was a shortened version of the natural one. The small molecule is guanosine or one of its compounds; G is one of RNA's own letters. [@Kruger1982]

[^ch03-ribonuclease-p]: Cecilia Guerrier-Takada et al., "The RNA Moiety of Ribonuclease P Is the Catalytic Subunit of the Enzyme," *Cell* 35 (1983): 849--857, [DOI:10.1016/0092-8674(83)90117-4](https://doi.org/10.1016/0092-8674(83)90117-4). The trimmed molecules are precursors of transfer RNA. [@GuerrierTakada1983]

[^nobel1989]: [The Nobel Prize in Chemistry 1989](https://www.nobelprize.org/prizes/chemistry/1989/summary/), Nobel Foundation.

[^markov2010a]: Walter Gilbert, "Origin of life: The RNA world," *Nature* 319 (1986): 618, [DOI:10.1038/319618a0](https://doi.org/10.1038/319618a0). The mechanism by which such an RNA might copy itself: Thomas R. Cech, "A Model for the RNA-Catalyzed Replication of RNA," *Proceedings of the National Academy of Sciences* 83 (1986): 4360--4363, [DOI:10.1073/pnas.83.12.4360](https://doi.org/10.1073/pnas.83.12.4360). [@Gilbert1986; @Cech1986]

[^orgel2004]: Leslie E. Orgel, "Prebiotic Chemistry and the Origin of the RNA World," *Critical Reviews in Biochemistry and Molecular Biology* 39 (2004): 99--123, [DOI:10.1080/10409230490460765](https://doi.org/10.1080/10409230490460765). A review of the steps toward an RNA world that chemists have not yet been able to reproduce. [@LeslieE:2004jz]

[^rna_bases]: Bruce Alberts et al., *Molecular Biology of the Cell*, 6th ed. (Garland Science, 2015). A, C, G and U are adenine, cytosine, guanine and uracil. DNA has thymine in place of uracil and a slightly different sugar. [@Alberts2015]

[^ch03-copiers]: Wendy K. Johnston et al., "RNA-Catalyzed RNA Polymerization: Accurate and General RNA-Templated Primer Extension," *Science* 292 (2001): 1319--1325, [DOI:10.1126/science.1060786](https://doi.org/10.1126/science.1060786); James Attwater, Aniela Wochner, and Philipp Holliger, "In-ice evolution of RNA polymerase ribozyme activity," *Nature Chemistry* 5 (2013): 1011--1018, [DOI:10.1038/nchem.1781](https://doi.org/10.1038/nchem.1781). The copier of 2001 is about 200 letters long, that of 2013 has 202. Other ribozymes have reproduced each other by joining ready-made halves: Tracey A. Lincoln and Gerald F. Joyce, "Self-Sustained Replication of an RNA Enzyme," *Science* 323 (2009): 1229--1232, [DOI:10.1126/science.1167856](https://doi.org/10.1126/science.1167856). [@Johnston2001; @Attwater2013; @Lincoln2009]

[^ch03-qt45]: Edoardo Gianni et al., "A small polymerase ribozyme that can synthesize itself and its complementary strand," *Science* 391 (2026): 1022--1028, [DOI:10.1126/science.adt2760](https://doi.org/10.1126/science.adt2760). After 72 days at −7 °C the yield of whole strands was 0.24% for the negative and 0.17% for QT45 itself. The second reaction was given only the pieces it needed, one of them six letters long. Of the whole copies of QT45 that were read, 43% had no error. [@Gianni2026]

[^markov2010c]: James Attwater, Aniela Wochner, and Philipp Holliger, "In-ice evolution of RNA polymerase ribozyme activity," *Nature Chemistry* 5 (2013): 1011--1018, [DOI:10.1038/nchem.1781](https://doi.org/10.1038/nchem.1781). The ribozyme, the template, a short starting strand and the nucleotides were all supplied. [@Attwater2013]

[^mineral_catalyst]: William Martin and Michael J. Russell, "On the Origins of Cells: A Hypothesis for the Evolutionary Transitions from Abiotic Geochemistry to Chemoautotrophic Prokaryotes, and from Prokaryotes to Nucleated Cells," *Philosophical Transactions of the Royal Society B* 358 (2003): 59--85, [DOI:10.1098/rstb.2002.1183](https://doi.org/10.1098/rstb.2002.1183). A hypothesis about how life could have begun in the mineral walls of alkaline vents. [@MartinRussell2003]

[^ch03-ph-gradient]: Reuben Hudson et al., "CO$_2$ reduction driven by a pH gradient," *Proceedings of the National Academy of Sciences* 117 (2020): 22873--22879, [DOI:10.1073/pnas.2002659117](https://doi.org/10.1073/pnas.2002659117). Without hydrogen, or without the mineral wall, formate did not form either. [@Hudson2020]

[^ch03-wet-dry-experiment]: Sudha Rajamani et al., "Lipid-assisted synthesis of RNA-like polymers from mononucleotides," *Origins of Life and Evolution of Biospheres* 38 (2008): 57--74, [DOI:10.1007/s11084-007-9113-2](https://doi.org/10.1007/s11084-007-9113-2). The mixture was heated while it dried. On the lost letters: Chaitanya V. Mungi and Sudha Rajamani, "Characterization of RNA-Like Oligomers from Lipid-Assisted Nonenzymatic Synthesis," *Life* 5 (2015): 65--84, [DOI:10.3390/life5010065](https://doi.org/10.3390/life5010065). Later work without added strong acid reports long chains with their letters, up to 53 units, though some letters were lost there too; David Deamer is an author of both this and the 2008 paper: Xiaowei Song et al., "Wet-dry cycles cause nucleic acid monomers to polymerize into long chains," *PNAS* 121 (2024): e2412784121, [DOI:10.1073/pnas.2412784121](https://doi.org/10.1073/pnas.2412784121). [@Rajamani2008; @MungiRajamani2015; @Song2024]

[^damer2020]: Bruce Damer and David Deamer, "The Hot Spring Hypothesis for an Origin of Life," *Astrobiology* 20 (2020): 429--452, [DOI:10.1089/ast.2019.2045](https://doi.org/10.1089/ast.2019.2045). A broader hypothesis about life beginning in hot springs on land. [@Damer2020]

[^tonercatling2020]: Jonathan D. Toner and David C. Catling, "A carbonate-rich lake solution to the phosphate problem of the origin of life," *Proceedings of the National Academy of Sciences* 117 (2020): 883--888, [DOI:10.1073/pnas.1916109117](https://doi.org/10.1073/pnas.1916109117). Phosphate in most natural waters is at or below a millionth of a mole per liter; the experiments commonly use about one mole per kilogram of water; Haas et al. (2024), cited below, give 0.1 to 1 mole per liter. Toner and Catling used brines and models to test how carbonate lets phosphate accumulate. [@TonerCatling2020]

[^haas2024]: Sebastian Haas, Kimberly Poppy Sinclair, and David C. Catling, "Biogeochemical explanations for the world's most phosphate-rich lake, an origin-of-life analog," *Communications Earth & Environment* 5 (2024): 28, [DOI:10.1038/s43247-023-01192-8](https://doi.org/10.1038/s43247-023-01192-8). The samples were taken in November 2021 and in June and September 2022; the figure shows all 22 samples in which phosphate was measured ([data](https://doi.org/10.6084/m9.figshare.23907951)). They come from different points of the lake and from a spring that feeds it, not from one drying puddle. [@Haas2024; @Haas2024Data]

[^ch03-soda-lakes]: Zachary R. Cohen et al., "Natural soda lakes provide compatible conditions for RNA and membrane function that could have enabled the origin of life," *PNAS Nexus* 3 (2024): pgae084, [DOI:10.1093/pnasnexus/pgae084](https://doi.org/10.1093/pnasnexus/pgae084). The building blocks had been chemically activated beforehand. The ribozyme became active when the pH was lowered from about 10 to 9. "Far" here means at least three letters added. [@Cohen2024]

[^pasek2005]: Matthew A. Pasek and Dante S. Lauretta, "Aqueous Corrosion of Phosphide Minerals from Iron Meteorites: A Highly Reactive Source of Prebiotic Phosphorus on the Surface of the Early Earth," *Astrobiology* 5 (2005): 515--535, [DOI:10.1089/ast.2005.5.515](https://doi.org/10.1089/ast.2005.5.515). In the experiments the phosphide was iron phosphide, a stand-in for schreibersite, $(\mathrm{Fe},\mathrm{Ni})_{3}\mathrm{P}$. [@Pasek2005]

[^hess2021]: Benjamin L. Hess, Sandra Piazolo, and Jason Harvey, "Lightning strikes as a major facilitator of prebiotic phosphorus reduction on early Earth," *Nature Communications* 12 (2021): 1535, [DOI:10.1038/s41467-021-21849-2](https://doi.org/10.1038/s41467-021-21849-2). Such glass is called fulgurite. [@Hess2021]

[^ch03-hydrogenase]: Anne Volbeda et al., "Crystal structure of the nickel--iron hydrogenase from Desulfovibrio gigas," *Nature* 373 (1995): 580--587, [DOI:10.1038/373580a0](https://doi.org/10.1038/373580a0); Hideaki Ogata, Wolfgang Lubitz, and Yoshiki Higuchi, "Structure and function of [NiFe] hydrogenases," *Journal of Biochemistry* 160 (2016): 251--258, [DOI:10.1093/jb/mvw048](https://doi.org/10.1093/jb/mvw048). The figure is drawn from the coordinates in the Protein Data Bank, [entry 1FRV](https://doi.org/10.2210/pdb1frv/pdb). The small groups bound to the iron and the sulfur atoms that hold the metals are left out. The enzyme can also run the reaction backward and make hydrogen. [@Volbeda1995; @PDB1FRV; @Ogata2016]

[^ch03-cube]: Zbigniew Dauter et al., "Atomic Resolution (0.94 Å) Structure of Clostridium acidurici Ferredoxin. Detailed Geometry of [4Fe-4S] Clusters in a Protein," *Biochemistry* 36 (1997): 16065--16073, [DOI:10.1021/bi972155y](https://doi.org/10.1021/bi972155y), [entry 2FDN](https://doi.org/10.2210/pdb2fdn/pdb); Brian J. Skinner, Richard C. Erd, and Frank S. Grimaldi, "Greigite, the thio-spinel of iron; a new mineral," *American Mineralogist* 49 (1964): 543--555, [entry 9000123](https://www.crystallography.net/cod/9000123.html) of the Crystallography Open Database. Neighboring iron and sulfur atoms are 0.23 nanometers apart in the protein and 0.25 in the mineral. [@Dauter1997; @PDB2FDN; @Skinner1964]

[^ironsulfur_world]: Günter Wächtershäuser, "Before Enzymes and Templates: Theory of Surface Metabolism," *Microbiological Reviews* 52 (1988): 452--484, [DOI:10.1128/mr.52.4.452-484.1988](https://doi.org/10.1128/mr.52.4.452-484.1988). [@Wachtershauser1988]

[^ch03-ambidoxin]: J. Dongun Kim et al., "Minimal Heterochiral de Novo Designed 4Fe--4S Binding Peptide Capable of Robust Electron Transfer," *Journal of the American Chemical Society* 140 (2018): 11210--11213, [DOI:10.1021/jacs.8b07553](https://doi.org/10.1021/jacs.8b07553). The chain alternates left- and right-handed amino acids, which proteins of living cells do not do. [@Kim2018]

[^moody2024]: Edmund R. R. Moody et al., "The nature of the last universal common ancestor and its impact on the early Earth system," *Nature Ecology & Evolution* 8 (2024): 1654--1666, [DOI:10.1038/s41559-024-02461-1](https://doi.org/10.1038/s41559-024-02461-1). The authors give a range of 4.09 to 4.33 billion years and a genome of at least 2.5 million letters. Both depend on the chosen model of evolution. The figure repeats ages from Chapter 2: the oldest zircon, the first clear trace of water, the rocks of Isua and the Strelley Pool reef. [@Moody2024]

[^krupovic2020]: Mart Krupovic, Valerian V. Dolja, and Eugene V. Koonin, "The LUCA and its complex virome," *Nature Reviews Microbiology* 18 (2020): 661--670, [DOI:10.1038/s41579-020-0408-x](https://doi.org/10.1038/s41579-020-0408-x). [@Krupovic2020]

[^forterre2006]: Patrick Forterre, "The origin of viruses and their possible roles in major evolutionary transitions," *Virus Research* 117 (2006): 5--16, [DOI:10.1016/j.virusres.2006.01.010](https://doi.org/10.1016/j.virusres.2006.01.010). DNA could have helped a virus hide its text from the defenses of the cell. [@Forterre2006]

[^braakman2013]: Rogier Braakman and Eric Smith, "The compositional and evolutionary logic of metabolism," *Physical Biology* 10 (2013): [011001](https://doi.org/10.1088/1478-3975/10/1/011001). A synthesis of how metabolism depends on supply from the environment and from other organisms. [@Braakman2013]

[^ch03-sulfur-oxidation]: Carina Holkenbrink et al., "Sulfur globule oxidation in green sulfur bacteria is dependent on the dissimilatory sulfite reductase system," *Microbiology* 157 (2011): 1229--1239, [DOI:10.1099/mic.0.044669-0](https://doi.org/10.1099/mic.0.044669-0). The sulfur passes through an intermediate stage, elemental sulfur, which we meet in Chapter 4. [@Holkenbrink2011]

[^stromatolites]: Abigail C. Allwood et al., "Stromatolite reef from the Early Archaean era of Australia," *Nature* 441 (2006): 714--718, [DOI:10.1038/nature04764](https://doi.org/10.1038/nature04764). [@Allwood2006]

[^microbial_mats]: J. William Schopf, "Fossil Evidence of Archaean Life," *Philosophical Transactions of the Royal Society B* 361 (2006): 869--885, [DOI:10.1098/rstb.2006.1834](https://doi.org/10.1098/rstb.2006.1834). [@Schopf2006]
