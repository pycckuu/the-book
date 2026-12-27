# Final assignment. The first bottle

Water flows up through sediment colonized by *Pseudomonas putida* F1. On day 3 the researchers stop adding toluene. Oxygenated water keeps flowing for 130 days. On day 133 they put the toluene back.[^column]

At the outlet you can watch for the highest toluene concentration or collect every drop for the first six hours and find the mass in the bottle. Which model would you pick as the worst case by each measure?

Work alone or in pairs. Allow about five hours. Submit two files, a spreadsheet or Python notebook for steps 1 to 5 and a one-page note for step 6. Open each table when asked. Leave Chapter 10, the sources and the worked answer until you finish.

## 1. Before you look (20 min) {.unnumbered}

Use only the setup here. In the model, active cells on the grains consume toluene and oxygen. Water carries the dissolved substances along and dispersion spreads the front. Consider four cases.[^cases]

- **A.** Active cells occupy all available space throughout.
- **B.** Cells can grow and die. The loss rate is 0.04 per day.
- **C.** As in B, with loss at 0.5 per day.
- **D.** Cells can grow and switch between active and resting states. Scarce toluene favors rest. The maximum rate in each direction is 2 per day. No cells die.

In B, C and D the water also brings cells. Some of them settle where there is room, and then consume toluene like the rest.

Sketch four outlet curves for the first day after the pause. Mark the earlier level. Predict the number of attached cells near the inlet at the end of the pause relative to day 3 in each case. Pick a case for the peak and one for the bottle. Keep your sketches and reasons unchanged. Note anything you remember from the book.

## 2. How much can the water supply? (55 min) {.unnumbered}

Open a blank sheet or notebook cell. The column is 1.6 cm long with an inside diameter of 1.34 cm. Water fills 30% of the sediment volume. Use the settings of experiment 2, on which the pause experiment was based. Pore water travels at 1.8 m/d. The nominal toluene feed is 70 µmol/L.[^column]

For the calculation use 6.45 mg/L toluene and a constant 8 mg/L oxygen at the inlet. These are model inputs. The fitted oxygen cost is 1.4 mg per mg of toluene consumed. Assume no other oxygen source or sink.[^rates]

Show the pore volume, flow in L/d, travel time and both daily loads with the feed on. How many pore volumes pass during the pause? Write a toluene balance relating input, export and consumption to the change in storage. At steady state what lower bound does the oxygen supply set on outlet toluene? Give mg/L and percent of feed.

For local concentrations $T$ and $O$ in mg/L the fraction of maximum uptake per active cell is
$$
(T/(0.1+T))\,(O/(0.3+O)).
$$
Calculate it in the feed and after all toluene has washed out. Include both values in your balance sheet. What power can this reaction then supply for maintenance?

## 3. Fill the bottle (100 min) {.unnumbered}

Both tables contain calculated values. Keep full precision.

Open [first-bottle.xlsx](https://pycckuu.github.io/the-book/courses/tables/first-bottle.xlsx), sheet **Water** (or [water.csv](https://pycckuu.github.io/the-book/courses/final-assignment/water.csv), with commas between fields). The headings `A`, `B`, `C` and `D` denote cases. The table gives the outlet concentration as a fraction of the inlet concentration during feeding. The only negative time is day 3, just before the pause. Minute zero is day 133, just before restart.

Submit a four-row table and a plot of all four curves from minute 0 to 1440. Use a numerical time axis. Mark the earlier level. Give the earlier outlet fraction, highest saved fraction after restart and value at six hours. For the two closest curves find the largest absolute difference after restart in percentage points.

While the feed is on, estimate the fraction removed by subtracting the outlet fraction from one. When does this estimate reach 95% of its earlier value and stay at or above that threshold through the last row? Bracket the last crossing or interpolate. Record zero if removal never falls short.

Add the mass exported from minute 0 to 360 in µg. For each adjacent pair average the outlet fractions and multiply by the toluene fed during those minutes. Sum the intervals. Where might some of the difference between input and export still be?

Open the sheet **Cells** (or [cells.csv](https://pycckuu.github.io/the-book/courses/final-assignment/cells.csv)). For each day shown, `_total` and `_active` give the total and active attached counts as fractions of capacity, averaged over roughly the first third of the column. Divide both day 133 values by that case’s day 3 **total** and report percentages. When, if ever, does each total first fall below half its day 3 value? Give the first such row. Compare with your sketch and explain one result using the balance.

## 4. What can the water tell us? (35 min) {.unnumbered}

Set the counts aside. Round the outlet percentages to tenths. Which cases could you distinguish before the pause? What about a single sample 24 hours after restart?

Open the sheet **Record** (or [record.csv](https://pycckuu.github.io/the-book/courses/final-assignment/record.csv) in UTF-8). Use only the two `water` observations in column EN.[^record] First use the time limit, then add the curve shape. For each test list the cases you would keep or set aside and why. Does the record specify a 95% rule?

## 5. Where would you look next? (45 min) {.unnumbered}

Read the remaining rows. Researchers dismantled parallel columns and counted attached cells in three layers. The inlet is at the bottom.

The model lets arriving cells consume toluene. What does the `control` row say about that? To see how much rests on them, we ran the model again with the same water but no arriving cells. Now B takes 26.8 h to recover and D takes 5.1 h. Set these beside your times from step 3. Which of the two still meets the time limit? Does that change your choice?

Use the layer counts to check your choice. From `fit`, identify the fitted rates and a discrepancy. Propose an independent measurement. Specify where, when, two competing predictions and a result that would change your mind.

## 6. A decision at a well (45 min) {.unnumbered}

A manager proposes one sample six hours after toluene returns upstream. Use your table and the record to recommend a sampling plan on one page. Give a mass and a concentration. Separate calculations from observations. What must you know about travel to the well? What finding would change your advice?

[^column]: Dominik Eckert, [dissertation](https://publikationen.uni-tuebingen.de/xmlui/handle/10900/59851) (2015), pp. 105-106 (column), 110, 112 (Table 7.2, experiment 2), 119-120 (pause). [@Eckert2015]

[^cases]: Eckert (2015), pp. 86-87, 91-92 (B and C, another experiment), 119 (D). [@Eckert2015]

[^rates]: Eckert (2015), pp. 110, 115, 117, Table 7.3. [@Eckert2015]

[^record]: Adrian Mellage et al., [study](https://doi.org/10.1021/es5058538) (2015), [Supporting Information](https://pstorage-acs-6854636.s3.amazonaws.com/3792025/es5058538_si_001.pdf), PDF pp. 4-7, Fig. SI 1, and Eckert (2015), pp. 106, 119-120. [@Mellage2015; @Mellage2015SI; @Eckert2015]
