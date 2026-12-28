# Station comparison. Worked answers

Beck and Maiti's article links v1. The files differ. The MD5 values for the same table in the two records are given below.[^stations]

1. [v1](https://doi.org/10.5281/zenodo.12536642) `3aa0ff04a92467b2ebcbeba730d47d09`
2. [v2](https://doi.org/10.5281/zenodo.15367775) `80aeb327b8ebecd9d359c1c1b5ba0e00`

At C6 in July 2019, DOU changes from 10.281 to 7.26378779 and TOU from 22.69 to 25.12771396 mmol/(m² d). Penetration changes from 3.75 to 3.0 mm. Dividing the second pair gives 0.289074756. DOU comes from a gradient, TOU from chamber uptake. The difference can include other transport and sinks. It cannot be assigned wholly to animals.

Multiplying our surface flux by 1000 and by 86400 gives 1.37556369 mmol/(m² d). We did not measure the model inputs at C6. The difference alone gives neither $k$ nor evidence of a faulty solver.

Exclude B5 in 2019 only from paired ratios. The unweighted mean is 0.292795523. The ratio of sums, 0.283052007, weights each visit to a station by its TOU. The article gives $0.33\pm0.07$. Section 4.1 describes subtracting 2.3 mmol/(m² d) for respiration in chamber water after a control failed. The exact reconciliation remains open. Do not subtract it again. Disturbance affects interpretation of D5 in 2019.

A station summary cannot supply a profile. Obtain calibrated depths, concentrations and errors, interface position and concentration, detection limit, porosity, diffusivity, temperature, salinity and evidence on flow and the lower boundary. Fit the ratio first. Reserve other cores or a change in supply to test flux and profiles through time without refitting.

[^stations]: H. Beck, K. Maiti, [*Frontiers in Marine Science* (2025), § 4.1](https://doi.org/10.3389/fmars.2025.1532999) [@BeckMaiti2025]. *Sediment oxygen flux in the NGOM hypoxic zone*, Zenodo, [v1](https://doi.org/10.5281/zenodo.12536642) [@BeckDataset2024v1], [v2](https://doi.org/10.5281/zenodo.15367775) [@BeckDataset2025v2].
