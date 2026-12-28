# Book Bible (v0.1)

## One‑sentence promise
A physics‑minded, story‑driven guide to how microbes survive on tight energy budgets, why that creates predictable reaction patterns in sediments and groundwater, and how reaction–transport models turn those patterns into forecasts for methane, CO\(_2\), and water quality.

## Central thesis (three claims, nested)

1. **Local viability and satisficing.** Ask how microbial strategies cover maintenance and replacement under local thermodynamic, kinetic and ecological constraints. Satisficing is a proposed interpretive lens. Coexistence and slow field rates motivate it but do not by themselves distinguish it from optimization. Its predictive value requires explicit competing models and independently constrained costs and resources.

2. **One conservation framework, all scales.** The conservation law — accumulation equals net flux plus net reaction — applies from a sediment pore to the global ocean. The transport operators, boundary conditions, and closure terms change with each setting, but the underlying accounting does not. The book demonstrates this portability explicitly, from millimeters to the planet.

3. **Biology in water-quality prediction.** The metabolic processes that shape natural waters also matter for contaminant fate and treatment. Models need to represent the controlling biological responses at the relevant timescale. Effective rate constants remain useful within tested conditions; changing redox conditions, substrates or community adaptation can require a richer model. Comparative predictive success must be demonstrated rather than assumed from mechanistic detail.

## Target reader
- Graduate students and working scientists in environmental science, geochemistry, and microbial ecology who want the conceptual bridge between microbiology and reactive transport modeling
- Environmental scientists/engineers who want intuition for RTMs without a "pure math" text
- Accessible to advanced undergraduates willing to engage with equations
- Anyone who's looked at a porewater profile and wanted to understand the processes behind its shape.

## Voice and style rules
- **Story‑first**: chapters open with a scene/paradox (field, lab, or “thought experiment”), then earn the abstractions.
- **Physics‑native metaphors**: use metaphors that genuinely map to the science (circuits, resistance, boundary layers), not cute mascots.
- **Rigor without heaviness**: keep the main narrative light; move derivations out of the flow.
- **No black boxes**: when we simplify, we say what we sacrificed (and what we kept).
- **Microbes are characters**: not cartoons—real organisms with constraints, strategies, and tradeoffs.
- **Concrete observables**: regularly return to what you would actually measure (profiles, fluxes, rates, proxies).
- **Earn every term**: show what a term or a fact is for before naming it, or as it is named. If nothing later depends on it, cut it or move it to a note. A definition that could stand in any textbook, with no question before it and no use after it, is a fragment.
- **Join the sentences**: each sentence follows from the one before, and the link (because, so, but, then) is on the page. A short sentence is for emphasis, not the default rhythm. Read every chapter aloud in both languages before it is done; when an edit makes the text "livelier", check that it did not cut the links.
- **Announce every list that runs over several paragraphs**: before three places, causes or steps, say that there are three, what they have in common and what will be compared. Then number them.
- **Say a caveat once**: put it where it changes the conclusion, in plain words. Do not answer objections nobody has raised.

## Three‑layer reading (so nobody gets lost)
- **Main text**: story + intuition; minimal equations; emphasize constraints and "what would happen if…"
- **Sidebar callouts**: 1–3 key equations, with units and meaning; one small back‑of‑the‑envelope estimate when helpful. Cap at 2 callouts per chapter.
- **Appendices**: clean derivations, extra math, and "if you want the full machinery" details
  - **Appendix A** (Energy Toolkit): Lineweaver-Burk, inhibition types, pH/temperature optima, NOSC, carbon isotopes
  - **Appendix B** (Model Toolkit): diagenetic equation, transport terms, rate expressions, partial equilibrium, growth/yield/decay, software tools
  - **Appendix C** (Reaction Gallery): balanced equations, ΔG° values, and brief context for each major metabolism (aerobic respiration through radiolysis)
  - **Appendix D** (Math Without Pain): units, slopes and curvature, fluxes and cell balances, logarithms, decay, cosh at a sealed floor, separation of variables and comparison with samples. Chapter 1 links to the web note [Molecular Energy Levels](notes/molecular-energy-levels.md).
  - **Appendix E** (Dramatis Personae): One-page cards for key organisms (*Ferroplasma acidiphilum*, *D. audaxviator*, *Synechococcus*, *B. subtilis*, *M. xanthus*, *Candidatus* Ruthia magnifica, *Candidatus* Carsonella ruddii, *Lokiarchaeota*, *Pseudomonas putida* F1, *Riftia pachyptila*, *Elysia chlorotica*)

## Physics‑forward mental models (recurring)
### Microbe as a battery + circuit
- **Electron donor** = anode (high chemical potential electrons)
- **Electron acceptor** = cathode (low chemical potential electrons)
- **Enzymes/kinetics** = internal resistance (how hard it is to move charge through the microbe’s machinery)
- **Transport limits** = external resistance (how hard it is to deliver reactants/remove products)
- **Power** \(\approx\) (energy per electron) \(\times\) (electron flux)

### Sediment as a reaction–diffusion medium
Redox “zones” are emergent structure, like boundary layers: they arise because transport is limited and reactions are selective.

### Thermodynamics vs kinetics (always together)
- **Thermodynamics**: available work (what is thermodynamically possible)
- **Kinetics + biology**: how fast the reaction proceeds; whether it covers maintenance; what is accessible under constraints

## A small toolkit of “back‑of‑the‑envelope” physics
Use short, satisfying estimates to anchor intuition:
- Diffusion timescale: \(\tau \sim L^2/D\)
- Energy–voltage bridge: \(\Delta G = -nF\Delta E\)
- Nernst intuition: \(E\) shifts with concentration via \(\ln Q\)
- Flux estimate: \(J \sim -D\,\partial C/\partial x\)

## Notation: keep a small alphabet
Prefer consistency over completeness.

- **Thermo**: \(\Delta G\), \(\Delta G^\circ\), \(Q\), \(K\), \(R\), \(T\), \(F\), \(n\)
- **Transport**: \(J\) (flux), \(D\) (diffusion), \(u\) or \(w\) (advection/burial velocity)
- **Concentrations vs activities**: pick one convention per chapter and state it once; park nuance in the Energy Toolkit appendix

## Chapter structure
1. Budget of the Universe -- energy, entropy, free energy
2. The Stage -- three planets, why Earth won
3. Spark -- first metabolisms, origin of life
4. The First City -- bacterial mats, Michaelis-Menten, biogeochemical cycles
5. The Poisoning -- oxygen, GOE, redox consequences
6. Cannibals and Voters -- microbial social behavior, quorum sensing, bistability
7. The Merger -- endosymbiosis, eukaryotic cell
8. Modeling the Invisible -- conservation law, transport, rate expressions, conservation framework across scales (Claim 2)
9. Cities Without Sunlight -- deep biosphere, satisficing, maintenance energy (Claim 1)
10. The Water Planet -- water quality, RTM applications, geomicrobiology vs engineering (Claim 3)
- Epilogue: What Is Life? -- three definitions, three claims, open questions

## What the book is (and is not)
- **Is**: a coherent bridge between geomicrobiology and modeling; a “why the model works” book
- **Is not**: a full RTM textbook, a code manual, or a comprehensive review of all metabolisms

## Chapter development (adapt to the question)
- Hook scene (1–2 pages)
- Concept: the biological/chemical rule
- Model, when useful: the minimal relation that clarifies the question; place derivations in sidebars or appendices
- Evidence: what was observed, what is inferred, and what would distinguish competing explanations
- Take‑home summary (5–8 bullets)

Check before a chapter is done: read the last sentence of each paragraph and the first of the next, and name the question that joins them. Where there is none, the reader will ask "why am I being told this?"

## Visual program (simple but frequent)
- Give each step of an argument that is hard to hold in the head its own picture, placed where the question comes up. The text around it says what to look at.
- Plot published numbers anew, or calculate. Do not paste or trace journal figures.
- Every figure that shows published numbers ends its caption with the source: author and year linked to the original paper, and a separate link to the data set, code or database entry when one exists. For a compilation, the note also names the original measurements.
- Line‑drawn figures (zones, ladders, profiles, flux cartoons)
- Organism reference: Appendix E gathers the recurring organisms and their metabolic roles; extend it when a new organism carries a substantial argument
- Profile interpretation: use the worked examples in Chapter 8 and the separate Modeling volume; add a callout only when it answers a specific reader question

## References (practical)
- Keep citations light in the main text; put density in notes/appendices
- Use source notes for primary evidence and locators. Add a short selected-reading route only when it offers a distinct next step for the reader.
- Keep source-access logs, superseded wording and failed verification attempts in private editorial or model evidence records. In the book, state the evidence type and the limitations needed to interpret the claim.
- Introduce reconstructions as reconstructions. Keep a local qualification when it changes the conclusion; remove repeated rebuttals of claims no longer made in the text.

