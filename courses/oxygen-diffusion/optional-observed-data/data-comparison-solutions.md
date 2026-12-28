# Station comparison. Worked answers

Beck and Maiti's article links v1. The files differ. The MD5 values for the same table in the two records are given below.[^stations]

1. [v1](https://doi.org/10.5281/zenodo.12536642) `3aa0ff04a92467b2ebcbeba730d47d09`
2. [v2](https://doi.org/10.5281/zenodo.15367775) `80aeb327b8ebecd9d359c1c1b5ba0e00`

At C6 in July 2019, DOU changes from 10.281 to 7.26378779 and TOU from 22.69 to 25.12771396 mmol/(m² d). Penetration changes from 3.75 to 3.0 mm. Dividing the second pair gives 0.289074756. DOU comes from a gradient, TOU from chamber uptake. The difference can include other transport and sinks. It cannot be assigned wholly to animals.

Multiplying our surface flux by 1000 and by 86400 gives 1.37556369 mmol/(m² d). We did not measure the model inputs at C6. The difference alone gives neither $k$ nor evidence of a faulty solver.

Leave out B5 in 2019. The table lists a TOU for it, but the article says the lander and the profiler sank too far into the sediment and no data could be collected. The unweighted mean is 0.292795523. The ratio of sums, 0.283052007, weights each visit to a station by its TOU. The article gives $0.33\pm0.07$. Section 4.1 describes subtracting 2.3 mmol/(m² d) for respiration in chamber water after a control failed. Subtract it from each TOU before dividing and the mean of the seven ratios becomes 0.33302, which rounds to the published 0.33. Yet the authors write that all their TOU values are already corrected, and the ranges they print, 13.8 to 21.9 and 16.4 to 35.1 mmol/(m² d), are those of the table. We cannot tell whether the table was corrected. Keep its values as they are for your comparison. For D5 in 2019 the authors measured the profile in a recovered core, which may have been slightly disturbed, and found DOU from the penetration depth.

A station summary cannot supply a profile. Obtain calibrated depths, concentrations and errors, interface position and concentration, detection limit, porosity, diffusivity, temperature, salinity and evidence on flow and the lower boundary. Fit the ratio first. Reserve other cores or a change in supply to test flux and profiles through time without refitting.

[^stations]: H. Beck, K. Maiti, [*Frontiers in Marine Science* (2025), § 4.1](https://doi.org/10.3389/fmars.2025.1532999) [@BeckMaiti2025]. *Sediment oxygen flux in the NGOM hypoxic zone*, Zenodo, [v1](https://doi.org/10.5281/zenodo.12536642) [@BeckDataset2024v1], [v2](https://doi.org/10.5281/zenodo.15367775) [@BeckDataset2025v2].
