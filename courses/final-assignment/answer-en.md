# The first bottle. Worked answer

## 1. My prediction {.unnumbered}

I picked C for both. After such rapid loss, who would be left to feed? I drew A returning to its old level once the water arrived, B a little higher and D delayed until the cells woke. I expected little change in total numbers in A and D, some loss in B and most in C. You could put D first for the peak if you thought it had the fewest cells ready to feed.

## 2. A limit set by the feed {.unnumbered}

The cross section is $\pi(1.34/2)^2=1.41$ cm². The pores hold $1.41\times1.6\times0.30=0.677$ mL. Water crosses in $1.6/180$ days, or 12.8 min. Flow is $\pi(1.34/2)^2\times0.30\times180$ mL/d, or 0.0762 L/d. During the pause 14,625 pore volumes pass. Cells on grains can stay while the water changes.[^setup]

Let $M$ be the mass of toluene inside, $Q$ the flow and $R$ the mass consumed per day. Then
$$
dM/dt=QT_{\mathrm{in}}-QT_{\mathrm{out}}-R.
$$
Daily loads are 0.491 mg of toluene and 0.609 mg of oxygen. Consuming all the toluene would take 0.688 mg of oxygen. Even using all the oxygen allows only $0.609/1.4=0.435$ mg/d of removal. At steady state at least 0.0560 mg/d must leave. The concentration floor is $6.45-8/1.4=0.736$ mg/L, or 11.4% of feed.

The feed gives $(6.45/6.55)(8/8.3)\simeq0.949$ of maximum uptake per active cell. After washout the first factor is zero. At finite energy per mg, zero uptake gives zero power from toluene. The model leaves out maintenance costs. A cell count cannot tell us what reserves the cells spend.

## 3. Two ways to sample {.unnumbered}

Just before the pause all four calculations give 11.4% of feed at the outlet. Peak and 6 h use that same scale. Time runs from restart to recovery. Mass covers the first six hours. Both cell columns compare the inlet region on day 133 with its day 3 total.

| Case | Peak % | 6 h % | Time h | µg | Total % | Active % |
|:-----|-------:|------:|-------:|---:|--------:|---------:|
| A | 11.41 | 11.4 | 0 | 13.3 | 100 | 100 |
| B | 11.42 | 11.4 | 0 | 13.3 | 33.1 | 33.1 |
| C | 86.38 | 67.2 | 13.88 | 92.6 | 4.27 | 4.27 |
| D | 91.95 | 11.4 | 3.08 | 37.9 | 104.8 | 0.0044 |

For earlier outlet fraction $f$, the cutoff is $1-0.95(1-f)\simeq0.1584$. Interpolate down through it between minutes 780 and 840 in C and 180 and 185 in D. Looking for the first low reading would award every case an instant recovery. The water already in the pores comes out first.

Six hours bring in 122.8 µg. In D the 72 five-minute intervals give a mean outlet fraction of 0.3084, hence 37.9 µg in the bottle. Some of the difference from input can still be in the pores. I missed the peak. D rises highest because so few cells are active at restart. In C the cells need time to grow back. The concentration stays high longer and more toluene gets through.

![Calculated. Toluene at the outlet after the pause and attached cells during it, cases A to D. Curves from [saved histories](../modeling-guide/feed-pause/outlet-and-cells.csv). Above, the first day after restart. The gray band marks the six hours within which the original rate returned in the experiment. Below, total attached cells near the inlet on a logarithmic scale. The time bound comes from [Eckert 2015, p. 119](https://publikationen.uni-tuebingen.de/xmlui/handle/10900/59851) and [Mellage et al. 2015, supplement p. 6](https://pstorage-acs-6854636.s3.amazonaws.com/3792025/es5058538_si_001.pdf).](../modeling-guide/figures/en/feed-pause.png)

The gray line and dashes for A and B differ by at most 0.056 percentage points at the outlet. In B, $100(0.307300/0.929276)=33.1$% of the earlier count remains. That still suffices to use nearly all the oxygen. The first totals below half occur on day 5 in C and day 27 in B (49.9988%, before rounding to 50%). A and D stay above half. In D incoming cells can attach even during the pause. The total rises while very few cells are active.

**Common errors.** Forgetting porosity inflates flow. Taking 95% of outlet concentration reverses the test. Dividing by capacity hides the gain in D.

**The model.** Let $X$ be the active and $Z$ the resting attached cells per volume of sediment. The sediment holds at most $X_{\max}$.

$$
\begin{gathered}
g=\mu\,\frac{T}{K_T+T}\,\frac{O}{K_O+O},\qquad \frac{dZ}{dt}=sX-wZ,\\
\frac{dX}{dt}=gX\left(1-\frac{X+Z}{X_{\max}}\right)+a-bX-sX+wZ.
\end{gathered}
$$

Arrivals attach at rate $a$, more slowly as space runs out. Loss $b$ is 0.04 or 0.5 per day in B and C and zero in D. Only D switches cells: $s$ takes over below about 0.001 mg/L of toluene, $w$ above it. In A we fix $X=X_{\max}$. Active cells consume $gX/(\phi Y)$ of toluene per volume of porewater, where $Y$ is the yield in cells per milligram and $\phi$ the porosity. Advection and dispersion act as in the pulse module.

To reproduce the [saved results](../modeling-guide/feed-pause/summary.csv), run `python3 feed_pause_model.py run` with PorousMediaLab 4.34.0 in a copy of the [model folder](../modeling-guide/feed-pause). For variants run `python3 feed_pause_model.py check`.

## 4. What the outlet excludes {.unnumbered}

All four give 11.4% to one decimal place both before the pause and at 24 h. In the experiment the column regained its earlier capacity within a quarter of a day.[^water] The authors give no 95% cutoff. Using ours for comparison, A, B and D pass the timing test. In C, 67% still gets through at six hours.

The visible rise above the old level and the rapid fall favor D. A returns to the old level and B barely exceeds it. I would set both aside. A cautious reader could keep them pending early samples with uncertainties. The published plot supports a qualitative comparison.

## 5. The grains {.unnumbered}

The bottom count held steady. A and D come closer than B or C. The water points to D, but its switching rates were fitted to this same experiment. In the middle and top layers counts fell by roughly 30 to 70% while the published fit predicted a small gain. Our inlet average cannot test those layers.[^water]

Were they the same cells? Our model lets arrivals join the degraders. In the control column without F1, the researchers saw no significant toluene loss with the same inflow.[^water] Take the arrivals away and B keeps just 0.55% of its earlier count. Its recovery time goes from 0 to 26.8 h, and it fails the six-hour test it had passed. In D the time goes from 3.08 to 5.1 h, and it still passes. So B depended on help that the control does not show.

I would try a new column and a one-day pause. Near the inlet, what fraction of attached cells can take up toluene immediately? Keep the parameters fixed. Dividing active by total on day 4 gives 100% in A and $100(0.12918/0.950515)=13.6$% in D. A result close to 100% before appreciable reactivation would change my choice. Another test would track the original cells separately from arrivals.

## 6. Note to the site manager {.unnumbered}

Keep the six-hour sample. Start frequent sampling before the earliest likely arrival and collect a separate bottle over the passage, recording flow. In model D the outlet was down to 0.736 mg/L by six hours, yet 37.9 µg had already passed. The researchers observed a brief rise. Those masses and times belong to the column. Establish which water reaches the well, the spread of travel times and the oxygen supply along the way. If a tracer arrives earlier than expected, start sampling earlier.

[^setup]: Dominik Eckert, [dissertation](https://publikationen.uni-tuebingen.de/xmlui/handle/10900/59851) (2015), pp. 105-106, 110, 112, 115, 117 and 119-120. The oxygen ratio is a fitted parameter in Table 7.3. [@Eckert2015]

[^water]: Adrian Mellage et al., [study](https://doi.org/10.1021/es5058538) (2015), [Supporting Information](https://pstorage-acs-6854636.s3.amazonaws.com/3792025/es5058538_si_001.pdf), PDF pp. 4-7, Fig. SI 1, and Eckert (2015), pp. 106 and 119-120. [@Mellage2015; @Mellage2015SI; @Eckert2015]
