# Five comparisons after your predictions

Keep your sketches beside these calculations. If the curves disagree with yours, find the first point where they part company. Did you plot the same quantity over the same interval?

## Oxygen at depth

In O2-E03 the water at the top changes first. Deeper layers are still filling while oxygen is already being consumed above. That is why the early inflow cannot all be counted as respiration.

![Calculated concentrations in porewater at three times, at cell centres. The dashed curve gives the steady solution for the finite layer at the same depths. The first point lies below the surface.](figures/en/oxygen-depth-profiles.png)

## Collecting the pulse

In AD-E04 the same pump can give two different median times. When solute disappears along the way, the early arrivals count for more of what is left. Compare the areas, then check what is still in the column.

![Four calculations. On the left each outlet flux is divided by its own dose and expressed per day. Equal areas mean equal fractions. The graph shows the first four days. The balance on the right runs to 600000 s.](figures/en/transport-breakthrough-and-budget.png)

## The last drop on the graph

In SK-E03 the reference concentration in the second bottle is still $K$ at the right edge. To see the nearly exponential tail in that bottle you would have to wait longer.

![Calculated rates and approximations above, with the 5% ranges shaded. Zero has no position on the logarithmic axis. Below, the heavy lines are numerical and the dashes independent solutions. Each curve spans its own time to 1% remaining.](figures/en/saturation-rate-and-depletion.png)

## Two counters

Look back at ENERGY-E02. Each counter can keep rising while the gap barely changes. The power depends on the difference of the rates and the remaining drive. Both tend to zero.

![Calculated forward run with steps of 100 s. Dashed references use 401 common times. Percentages show the fraction of initial availability dissipated.](figures/en/energy-state-and-availability.png)

![Same calculation. The shaded gap between gross counts is net extent in mmol. The lower graph starts at the end of the first step.](figures/en/energy-gross-net-and-power.png)

## When the food returns

In the slow-decay run, half the day 3 count is 0.464638 in units of the maximum. Day 26 is still above it at 0.473869. Day 27 is just below it at 0.464627. With no toluene entering, the outlet gives no sign of that loss.

Now compare the restart. The first two rows look almost identical at the outlet even though the counts differ threefold. These are rounded calculations. Outlet percentages refer to the concentration in the feed, cell percentages to the number near the inlet just before the pause.

| Case | Outlet before | Peak after | Hours to recover | Cells left |
|---|---:|---:|---:|---:|
| Fixed | 11% | 11% | 0 | 100% |
| Decay 0.04/day | 11% | 11% | 0 | 33% |
| Decay 0.5/day | 11% | 86% | 14 | 4% |
| Dormancy | 11% | 92% | 3 | 105% |

![Calculated outlet concentration and attached cells in the first third of the column. Shading marks the six hours within which the experiment recovered its earlier removal capacity. Source [Eckert (2015), chapter 7](https://publikationen.uni-tuebingen.de/xmlui/handle/10900/59851).](figures/en/feed-pause.png)

The calculation times recovery to 95% of the earlier removal. The experiment reported full recovery within six hours. Those endpoints differ. Cells arriving with the water can raise the count above its earlier level. Counting cells gives a second test of explanations that the outlet alone cannot separate.

The switching rates were fitted to this same experiment. Timing alone gives no independent test of dormancy. This was one species in a small column with oxygen supplied throughout. The calculation also accumulates cells farther downstream where the experiment did not.[^pause]

[^pause]: D. Eckert, [dissertation, University of Tübingen (2015), chapter 7](https://publikationen.uni-tuebingen.de/xmlui/handle/10900/59851). [@Eckert2015]
