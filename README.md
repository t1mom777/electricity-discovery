# Electricity beyond AC and DC

**30 December 2026 · Research and simulation report · No new hardware measurements**

<!-- repository-guide -->
**[Open the public website](https://electricity-discovery.t1m0m.chatgpt.site/)** · [Explore the atlas](https://electricity-discovery.t1m0m.chatgpt.site/#atlas) · [Adjust the rankings](https://electricity-discovery.t1m0m.chatgpt.site/#rank) · [Run a simulation](https://electricity-discovery.t1m0m.chatgpt.site/#models) · [Bench experiments](https://electricity-discovery.t1m0m.chatgpt.site/#bench)

The ChatGPT Site works in a browser without an account. Use the search icon or Ctrl / ⌘ K to find a phenomenon, proposal, simulation, experiment or reference. The interactive diagram on the homepage traces the direction of the electric field around two ideal point charges. Line spacing is illustrative.

What could distinguish two devices with identical voltage and current at their terminals? This investigation compares 60 electrical phenomena and implementations, proposes 10 falsifiable hypotheses and tests engineering predictions in nine numerical sweeps.

**[Download the complete research package](https://github.com/t1mom777/electricity-discovery/archive/refs/heads/main.zip)** · [View the four main plots](predictions.png)

For offline use, extract the ZIP and open **index.html** in a browser. The interactive dashboard runs offline without installing Python. To get just the dashboard, open [index.html](index.html) on GitHub and select **Download raw file**.

| Explore | Research files |
| --- | --- |
| Interactive rankings | [Full 60 + 10 tables](Rankings.md) · [Scoring and sensitivity](Ranking-guide.md) · [All 60 ranks](rankings.csv) · [Proposal ranks](hypothesis-rankings.csv) |
| Evidence and prior art | [60 phenomena](comparison.csv) · [10 hypotheses](hypotheses.csv) · [Sources and patents](sources.csv) |
| Engineering | [Five commercial case studies](commercial.csv) · [Costs and alternatives](Economics.md) |
| Scientific review | [Equations and assumptions](Methods.md) · [Independent skeptical review](skeptic.md) |
| Lean 4 proofs | [Proof guide](Formal.md) · [Thermal](Thermal.lean) · [Motion](Motion.lean) · [Transport](Transport.lean) · [Signals](Signals.lean) |
| Verification | [Run the checker](check_lean.py) · [Theorem inventory and audit](lean-checks.json) |
| Bench protocols | [Thermal sleeve](e01.md) · [Coil emulator](e02.md) · [Rinse tubing](e03.md) |
| Website source | [HTML and chart controls](template.html) · [Field diagram and search](site.js) · [Responsive styles](site.css) · [Rankings](ranking.js) · [Build](build.py) |
| Reproduction | [Simulations](simulate.py) · [Trace replay](replay.py) · [Synthetic input](example-cycle.csv) · [Numerical results](results.json) |

The proposed designs have not been tested on hardware. Prior-art searches do not establish patent novelty.

## Website build

Run `python build.py` with the dependencies in requirements.txt to create **index.html**. Serve the single file on any static server or open it locally. It contains the data, CSS, scripts and report. The ChatGPT Site serves the same file. Publishing a new version is separate from a GitHub push.

## Findings
<!-- end-repository-guide -->

**What ranks first depends on the job.** Among 60 entries, capacitive displacement current leads transfer, and double-layer capacitors lead storage under the balanced weights. Of the generators, indoor dye-sensitized cells lead on balance while Seebeck conversion leads for the calibration shop. For fundamental transport research, fractional Hall quasiparticles and hydrodynamic electron flow tie for first. These are judgments on nine explicit criteria. They do not measure efficiency. The ten untested proposals are ranked separately. H01 leads under all four presets.

**What changed with 40 more entries?** One practical alternative to a thermal harvester is using light that is already on. With eight daily light hours at [Ricoh’s specified test point](https://www.ricoh.com/technology/tech/066_dssc), an assumed 75% net conversion and storage efficiency and 10 µW of overhead, one 276 µW module leaves 59 µW averaged over the day. Two leave 128 µW. Check the actual spectrum, dark intervals and storage before relying on either estimate.

**Most surprising loaded result.** A humidity cycle can recharge a concentration difference. [Komazaki et al. (2025), §3.3 and Fig. 6](https://advanced.onlinelibrary.wiley.com/doi/full/10.1002/aesr.202400342) measured an average 17.5 µW into 36 Ω during the first three months outdoors, about 1.51 J/day. The cell later stopped. Electrode damage was suspected. Their separate two-cell sensor demonstration included a rechargeable buffer. Neither result supports unlimited power from equilibrium air.

**Commercial example.** Use a press to power its own wireless switch where adding wire is expensive. The [ECO 260 specification](https://www.enocean.com/wp-content/uploads/downloads-produkte/en/products/enocean_modules/ECO-260/ECO_260_Datasheet_Datasheet_Nov2025.pdf) lists 120–210 µJ per actuation with suitable electronics. For a continuously powered sensor, start with existing DC or a cell and compare the cost of access.

**Cheapest experiment.** E02 uses about CAD $8 of parts with a shop generator and scope to show two equal sources both cancelling and combining. It emulates coil voltages. It cannot demonstrate a self-powered machine.

**Highest-risk opportunity.** H09 would load zenith and horizon infrared detectors separately. Recovering mismatch may be possible. The [2019 sky-facing diode paper, Eq. 1 and Fig. 3](https://energyzhao.github.io/pdf/NI%20Experiment.pdf) infers power and appears internally inconsistent about resistance units. No credible power budget follows until measured under load.

## Is there a third kind of electricity?

A magnetic field measured between capacitor plates, a change in electrode mass per coulomb, a spin signal that reverses with magnetization, or quantized transport per drive cycle can distinguish devices with identical terminal traces. AC and DC describe the time dependence of electrical quantities. They do not specify what moves, how the fields convey energy, or what replenishes the source. None of the reviewed evidence requires a new conservation law or a new fundamental kind of electricity. The [Earth-rotation claim](https://doi.org/10.1103/PhysRevResearch.7.013285) remains disputed. See the independent review for the earlier negative test, correction, competing theory and a thermal-offset budget.

## Best discovery opportunity

**Test whether a removable insulating sleeve helps or hurts a generator on a cycling surface.** Heat stored behind a module can preserve the temperature difference that produces power. During sustained heating the same insulation traps heat and reduces output. [Thermal storage](https://doi.org/10.1088/1742-6596/773/1/012025) and [thermal resonators](https://www.nature.com/articles/s41467-018-03029-x) are established prior work. The proposed contribution is predicting the selection boundary from a temperature trace and two cooling tests. Patent novelty is unestablished.

| Assumed drive | Sleeve | Exposed | Comparison |
|---|---:|---:|---|
|±5 K, 900 s, raw into 2 Ω|1.320 mW|1.056 mW|+25.0%|
|±5 K, 3,600 s, raw into 2 Ω|0.212 mW|0.401 mW|−47.0%|
|±5 K, 900 s, modeled conditioning|436 µW|342 µW|Both clear the chosen 100 µW target|
|0 to +10 K, half the time hot, 900 s, conditioned|959 µW|1,033 µW|Exposed wins|

![Four sensitivity plots](predictions.png)

The raw advantage reverses around 33.6 minutes for the assumed zero-mean sinusoid. At 15 minutes, a mean temperature offset above 3.22 K also favours the exposed block. A weak exposed leak of 0.064 W/K reduces the predicted gain to 3.8%. The nonlinear heat check gives only 0.168% electrical output per unit of positive boundary heat for the nominal sleeve. The case rests on avoiding service calls, not selling electricity.

H02 switching improves a fixed series connection in the model but loses to separate converters. H03 splitting mass lifts the two-speed power floor from 73 to 223 µW while losing on optimum mean power. H05 is the stronger plant-scale research lead if rinse tubing accounts for a material pump cost. A 1.5× bore and 2.25× length ideally reduce that line’s pressure loss by 56% while multiplying fluid inventory by 5.06. The [natural-water pilot, Figs. 3–4](https://ris.utwente.nl/ws/portalfiles/portal/294433493/1_s2.0_S1385894722038955_main.pdf) shows why pumping matters, without testing this particular manifold.

## Reproduce and inspect

Open **index.html** locally. Select **Rankings** to filter by service, change the weights, sort on any criterion and export the current view. All interactive views, nine data sweeps, report, simulation source and tables work without a server. External papers require a connection. Use **Rankings.md**, **Ranking-guide.md**, **rankings.csv**, **hypothesis-rankings.csv**, **comparison.csv**, **hypotheses.csv**, **commercial.csv**, **sources.csv**, **Methods.md**, **Economics.md**, **skeptic.md** and **e01.md** through **e03.md** for direct access. All thresholds are proposed. The investigation involved no purchases or hardware operation. Some prior work was accessible only as abstracts. Patent records establish adjacent disclosures only.

**Lean 4 verification.** Run `python check_lean.py` with Lean 4.34.1 available to verify 41 public theorems covering mathematical claims in H01–H10 and 503 exported numerical values. The thermal proof checks that the nominal sign rule is strictly increasing in squared frequency. At the stated rational approximation to π the preferred mounting reverses between 2,016.23 and 2,016.24 seconds. This is a property of the ideal model. Physical uncertainty is much larger. The dashboard's **Lean proofs** section includes the source, assumptions and exact scope.

With Python 3.12 in this folder and the listed packages available, run

```powershell
python -m pip install -r requirements.txt
python simulate.py
python replay.py example-cycle.csv --self-test
python build.py
python -m unittest test_rankings
```

Simulation regenerates the nine CSV sweeps, results.json with numerical checks and predictions.png. The replay command checks six cases and processes a synthetic temperature cycle. Replace example-cycle.csv with a uniformly sampled full period of source and air temperatures to test your own waveform. See Methods for sampling and parameter details. Build reads the local records, Markdown and template to regenerate the dashboard and comparison files. The 60 atlas records live in physics.json and the four `added-*.json` files. Edit **assessments.csv** for grades and rationales or **criteria.json** for profiles. Update the matching weight table in **Ranking-guide.md** if you change a preset. Run `python build.py` again to regenerate the tables. The ranking tests independently recompute each exported score, rank and sensitivity range. The Lean audit covers the stated model results only. It does not certify decision scores. The checked environment is recorded in results.json. Reruns can differ slightly by solver version. [GLN](https://github.com/constantterm/gln) offered no demonstrated device prediction. Fourier analysis and reversal symmetries led directly to falsifiable tests.

## Next measurement

1. Log an actual candidate surface and local air over representative shifts, including idle intervals. Before spending on electronics, measure cooling in both mountings. Stop if the source is essentially steady or the expected margin is below 10%.
2. Follow E01 with the same module and load. Randomize at least five remount pairs. Verify the predicted period reversal and match starting and ending stored heat. Use the best achievable passive alternative as the decision baseline.
3. Repeat on held-out traces with the same converter and matched storage. Advance only if the lower 95% bound exceeds a 10% net improvement and 100 µW useful average. Count assistance and missed starts.

**The one measurement most likely to change this recommendation is the paired difference in net usable joules per real operating cycle between the sleeved module and the best feasible exposed sink, with storage returned to its initial state.**
