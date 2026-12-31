# How to use the rankings

A low rank number means a good fit for the priorities you selected. A high score means several useful properties coincide. Neither measures electrical efficiency, power output or the probability of a discovery. These are reasoned engineering judgments, with a source and a short explanation for every row. No new laboratory data were collected for these ratings.

## Choose the service first

- **Generation** turns a resource such as existing light, waste heat or motion into electrical output. Compare useful joules over the full duty cycle with the same site, area, electronics and storage constraints.
- **Transfer** moves energy or a signal across a boundary. Compare input and delivered power at a fixed distance, load and isolation requirement. Include the transmitter.
- **Storage** returns energy supplied earlier. Compare usable watt-hours, leakage, cycle life and round-trip efficiency at equal duration and discharge rate.
- **Sensing** includes detection and measurement standards. Compare uncertainty, bandwidth and power per reading.
- **Transport** asks what moves or how a state conducts. Measure the specific signature and all support power, including refrigeration.

One primary role keeps the groups disjoint. Several rows could serve other roles. Numbering preserves the original 20 entries and adds 40 more. The count includes related implementations, material states and field effects. It does not imply 60 independent fundamental kinds of electricity. Proposals H01–H10 have their own rankings. Their grades concern the proposed improvement. Supporting papers establish prior work only.

## Nine scales

Grade 5 is most favorable for the named criterion. A grade of 1 for novelty can describe a highly useful, mature technology. Affordability estimates the additional resources for a first discriminating test in an equipped shop. It does not estimate manufacturing cost, cost per kWh or the price of verifying every reported microscopic detail.

| Criterion | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- |
| Evidence | Proposed only | Calculation, analogue or inferred quantity | Reported signal with a serious attribution question | Direct, controlled device result | Established across implementations or used as a standard |
| Bench access | Large facility or extreme environment | Specialist research lab | Special equipment or sample | Shop instruments and a dedicated fixture | Simple measurement with ordinary shop tools |
| Affordability | Major facility or flight access | Bespoke device or specialist instrument | Specialty kit or hard-to-source component | Small module and simple fixtures | Common or low-cost passive parts |
| Safety | Remote, extreme or high-energy professional facility | Specialist controls | Significant containment or protection | Routine precautions for modest energy | Passive or enclosed low-energy example |
| Commercial use | Research question | Laboratory device | Pilot or early engineered implementation | Specialist products or deployed niche | Broad commercial use |
| Scalability | Singular apparatus or infrastructure | Major fabrication or environment barrier | Possible with substantial integration | Repeatable modular hardware | Routine volume manufacture or fleet deployment |
| Novelty | Conventional workhorse | Mature specialized method | Distinctive implementation of established physics | Active frontier in devices or control | Unusual collective state or highly exploratory mechanism |
| Practical value | No clear service advantage | Scientific probe or speculative benefit | Plausible but strong alternatives | Distinct niche benefit with constraints | Strong demonstrated advantage in a defined job |
| Test clarity | Attribution unresolved with present observables | Many coupled artifacts | Several corrections or difficult matched controls | Clear differential control with calibration | Direct null, calibrated load or quantitative invariant |

## Weight choices

Each preset totals 100. Custom weights are relative and need only have a positive sum.

| Criterion | Balanced | Calibration shop | Deployment | Research opportunity |
| --- | ---: | ---: | ---: | ---: |
| Evidence | 20 | 10 | 15 | 10 |
| Bench access | 10 | 25 | 0 | 10 |
| Affordability | 5 | 20 | 0 | 0 |
| Safety | 10 | 20 | 5 | 5 |
| Commercial use | 10 | 0 | 30 | 0 |
| Scalability | 10 | 0 | 25 | 0 |
| Novelty | 10 | 0 | 0 | 40 |
| Practical value | 15 | 5 | 25 | 15 |
| Test clarity | 10 | 20 | 0 | 20 |

**Score = 25 × Σᵢ wᵢ (gradeᵢ − 1) / Σᵢ wᵢ.** All ones score 0 and all fives score 100. For example, the balanced profile gives displacement current 90 because only its novelty grade falls below five. Indoor dye cells score 85. These numbers depend on treating the five ordinal steps as equally spaced and allowing one strength to compensate for another. Safety, cost and bench access overlap. For an absolute constraint, exclude unsuitable options before using the order to make a decision. None of these ratings constitute equipment approval or a safety procedure.

- Rank is one plus the number of strictly higher values. Two entries tied for first leave the next in third place. Ranking uses unrounded scores. A single-criterion sort shares rank for equal grades, with weighted score and then ID used only to order tied rows visually.
- The role filter recomputes rank within that service. A text search hides rows and preserves their ranks. The precomputed CSV files use each full list. All ten proposals share commercial grade 1. Tied first there means that no proposed improvement has established deployment.
- The sensitivity interval drops each balanced criterion once, rescales the remaining eight, and records the best and worst full-list ranks over nine trials. It tests dependence on the priorities only. It is not a statistical confidence interval. Different grades or a new candidate can change every rank.
- The five commercial case studies are a separate, narrower comparison for specific installations. A high research score can identify an unusual test with little commercial value. Novelty does not establish patentability.

## What the top positions mean

**Transfer.** A small capacitor shows displacement current under ordinary low-energy AC excitation. This explains the high bench score. The [field measurement between plates](https://doi.org/10.1103/PhysRevLett.55.59) required a more sensitive experiment. [Capacitive digital isolation](https://www.ti.com/lit/ds/symlink/iso6721-q1.pdf) is a commercial signal-transfer example. A capacitor supplies no net energy over a closed ideal cycle.

**Storage.** Small [double-layer cells](https://www.eaton.com/content/dam/eaton/products/electronic-components/resources/data-sheet/eaton-hv-supercapacitors-cylindrical-cells-data-sheet.pdf) allow a direct discharge and leakage test. Large banks introduce fault-current hazards. Their high overall rank does not establish an advantage for overnight storage. Test the actual voltage window and leakage before choosing a buffer.

**Measurement.** Entry 07 scores the [integer quantum Hall resistance standard](https://www.nist.gov/news-events/news/2017/05/new-standard-resistance-standards). Its [synthetic-dimension extension](https://www.nature.com/articles/nature25000) is an atom experiment. Entry 06 explicitly grades the inference from [cold-atom pumping](https://www.nature.com/articles/nphys3622) to electrical transport. The [Josephson voltage standard](https://www.nist.gov/sri/standard-reference-instruments/sri-6000-series-programmable-josephson-voltage-standard-pjvs) illustrates why a mature standard can score poorly for shop access.

**Motion.** A [Wiegand counter](https://www.mdpi.com/1424-8220/20/14/3840) received about 38 nJ per pulse in one test. One such pulse per second gives just 38 nW on average. The useful job is keeping count without a continuously powered sensor. [Commercial multiturn encoders](https://www.posital.com/en/news-events/20mm-multiturn-magnetic-encoders) illustrate the application.

## Does the generation leader run a 100 µW sensor?

[Ricoh, Figure 3](https://www.ricoh.com/technology/tech/066_dssc) specifies a minimum maximum-power-point output of 276 µW for its 52 × 84 mm DSSC5284b module under a 200 lx daylight-white LED at 25 °C. See the [module announcement](https://www.ricoh.com/release/2021/0513_1) and [sensor application](https://www.ricoh.com/release/2021/0928_1). A [research cell under fluorescent light](https://doi.org/10.1039/C9SC06145B) used different conditions. Illuminance alone does not determine electrical output.

Assume 8 light hours, 16 dark hours, a constant 100 µW load, 10 µW continuous auxiliary demand and 75% aggregate collection, conversion and storage efficiency before that auxiliary demand. Use existing lighting only. At the stated test point, average power available to the load is **N × 276 × 0.75 × hours / 24 − 10 µW** for N identical modules.

| Modules | Average available | Margin over 100 µW | Minimum light per day |
| --- | ---: | ---: | ---: |
| 1 | 59 µW | −41 µW | 12.75 h |
| 2 | 128 µW | +28 µW | 6.38 h |

The dark interval alone needs at least **6.336 J** delivered to the load and auxiliaries. Add reserves for leakage, low-light days and start-up. These are scenario calculations. Verify by logging the installed panel at its actual load, including nights and weekends, then running the sensor with equal initial and final stored energy. Include lamp electricity if dedicated lighting is added. In a dark mechanical room first look for a persistent temperature gradient or an existing DC feed.

## Why there is no universal efficiency order

| Demonstration | Reported or calculated value | What the number covers |
| --- | --- | --- |
| [Thermophotovoltaic cell](https://www.nature.com/articles/s41586-022-04473-y) | 41.1% at 2,400 °C emitter temperature | Net absorbed heat at the cell. Heat-source and storage losses excluded. |
| [Vanadium flow battery](https://www.mdpi.com/2313-0105/5/3/52) | About 73% stack, 65% whole system | Two round-trip boundaries in the same 5 kW demonstrator. |
| [Resonant magnetic link](https://pubmed.ncbi.nlm.nih.gov/17556549/) | About 40% at 60 W over more than 2 m | Transfer result. Include drivers and rectifiers when comparing with wire. |
| [Ultrasonic link](https://www.mdpi.com/1424-8220/19/19/4074) | About 8.3%, from 10^(−10.79/10) | Matched ports near 1.119 MHz. Electrical conversion losses are additional. |
| [Optical link](https://publica-rest.fraunhofer.de/server/api/core/bitstreams/ea3068ee-157b-4952-899e-1d2e980e6d17/content) | 41.6% peak receiver efficiency, 10% DC to DC | Two different boundaries for a 2 m link. |

No common efficiency or power-density measurement covers these services. Missing quantities remain unknown. Use the low-voltage bench protocols for first tests. The atlas describes specialist experiments for context. Consult [Health Canada on lasers](https://www.canada.ca/en/health-canada/services/health-risks-safety/radiation/everyday-things-emit-radiation/laser-products.html) and [Purdue on cryogens](https://www.purdue.edu/operations/ehs/liquid-nitrogen-safety/) for examples of hazards outside those protocols.
