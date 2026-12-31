# Independent challenge review

Literature checked 30 December 2026. Equations below are analytical checks. No apparatus was operated. An effect can be real while its proposed energy source or advantage remains unproven.

## A striking measurement that survives a load

[Komazaki et al. (2025), §3.3 and Fig. 6](https://advanced.onlinelibrary.wiley.com/doi/full/10.1002/aesr.202400342) recorded 17.5 µW on average over the first three months into 36 Ω from one outdoor cell. That implies 25.1 mV RMS and 1.51 J/day at the resistor. Daily changes in water activity regenerate a salt concentration difference. Output stopped in September, with evidence of electrode damage. The authors report ¥36,980 for one cell in materials, 98% for its selective membrane. A separate two-cell trial sent readings every ten minutes for over four months with a converter and 0.8 mAh rechargeable buffer. Battery voltage began declining after day 76.

Treat the humidity swing as the resource. Include any energy spent drying air or restoring electrolyte. A constant, equilibrated bath cannot supply indefinite cyclic work. [Zheng et al. (2023), abstract](https://www.sciopen.com/article/10.1007/s12274-023-5881-x) found large contributions from reactive electrodes in paper devices. To isolate a wet film effect, use matched inert electrodes, a sealed blank, humidity reversal at fixed temperature and a check for metal dissolution. For a deliberate redox cell, compare cumulative charge against changes in electrode inventory and verify restoration over many cycles.

## A bold claim under dispute

**Can a stationary tube harvest Earth's rotation?** The usual steady, rigidly co-rotating circuit predicts zero sustained loop electromotive force in an axisymmetric field with no changing linked flux. [Chyba and Hand (2016)](https://doi.org/10.1103/PhysRevApplied.6.014017) proposed an exception involving a magnetically permeable hollow conductor and significant magnetic diffusion. Earth would lose rotational energy if the interpretation held.

[Chyba, Hand and Chyba (2025), §§V–VII, Figs. 3–7](https://journals.aps.org/prresearch/pdf/10.1103/PhysRevResearch.7.013285) predicted −13.7 ± 7.2 µV in one orientation. They reported a fitted offset magnitude of 17.3 ± 1.5 µV reversing with orientation, plus 25.4 ± 1.5 nA in separate ammeter runs. These measurements cannot be multiplied to establish delivered power. The authors measured temperature, used solid and high magnetic Reynolds number controls, checked interference and repeated the test at a second site. The 28 May 2025 correction fixed equations 24, 25 and A13.

**Why withhold judgment?** At the reported Seebeck coefficient magnitude of 417 µV/K, an unmeasured contact temperature difference of 41.5 mK could mimic the offset. The calculation sets a control target. It does not establish an error. [Veltkamp and Wijngaarden (2018), abstract](https://doi.org/10.1103/PhysRevApplied.10.054023) reported a negative experimental test of the earlier proposal. Geometry and rotation axis differed from the later test, as the 2025 authors explain in §VII. The [June 2026 Comment](https://doi.org/10.1103/6qlw-cjr2) disputes the theory and energy attribution. The [authors’ Reply](https://doi.org/10.1103/fwtw-h9xd) contests the treatment of magnetic diffusion. Neither paper supplies a decisive new independent replication. I found none matching the long shell, material, geometry and thermal controls. Only abstracts and indexed excerpts were accessible for parts of this exchange.

**Decision.** Exclude it from power forecasts. Require blinded replication across latitudes with local field correction, identical geometry, randomized orientation, direct junction thermometry and repeated simultaneous loaded measurements. Aim for residual temperature error below 2 mK, equivalent to 0.83 µV. Check for dependence on magnetic state, contact pair, thermal gradients and pickup before assigning a source. [Faraday's 1832 Thames test, §§188–190](https://library.oarcloud.noaa.gov/docs.lib/htdocs/rescue/Rarebook_treasures/QC503F211839_PDF/QC503F211839v1.pdf#page=66) involved moving water. His account of misleading contact and thermal voltages remains instructive.

## H01 · Can redistribution of thermal mass help?

**Conditional bound derived here.** A sinusoidal surface of amplitude A drives a near face via conductance G. The far face leaks to fixed ambient via H. Near and far heat capacities x and y sum to C. Let K be the loaded conductance joining them. For small temperature swings with a resistive load, K ≈ K₀ + α²T̄/(Rᵢ + Rₗ) in W/K. [Apertet et al. (2011 preprint), Eqs. 2–4 and 7–8](https://arxiv.org/pdf/1108.6164) give the coupling and heat balance. With angular frequency ω and imaginary unit i, the face difference obeys

ΔT/A = G/D, where D = G + K + iωx + K(G + iωx)/(H + iωy).

|D|² = (G + K)² + ω²x² + [(G² + ω²x²)(2KH + K²) + 2K²(GH + ω²xy)]/(H² + ω²y²).

At fixed C, the derivative of the bracketed numerator with respect to x is 4KHω²x + 2K²ω²y. The denominator decreases. Thus for positive frequencies and conductances, the smallest allowable x wins at every harmonic, and |ΔT| ≤ AG/(G + K). The optimum is an endpoint. Splitting the extra capacity equally makes a weak benchmark. An ideal stabilized sink bounds this model, though it may cost energy to maintain.

When both boundaries follow the same cycling ambient, multiply the transfer function G/D by iωy/(H + iωy) × [1 − Hx/(Gy)]. This gives a sharp control. The differential signal vanishes at x/G = y/H even when both temperatures swing strongly. On the side x/G ≤ y/H, each factor decreases in magnitude as capacity moves toward the near face. Swapping faces gives the opposite trend on the other side, so compare both endpoints.

**Stop rule.** Compare against the best feasible passive sink under the same volume and mounting limits. Stop pursuing the buffer for this site if repeating the actual cycle with equal starting and ending stored heat and charge gives no clear gain after cold start, reverse polarity and standby losses. A gain over the theoretical bound calls for rechecking the forcing and interfaces. Two independently varying boundaries, changing conductance or phase change require another model.

## H02 · Does switching create extra induction power?

For independent equal-resistance sources R with prescribed open-circuit waveforms v₁ and v₂, negligible reactance and optimized resistive loading, define S = ⟨v₁² + v₂²⟩ and c = ⟨v₁v₂⟩ per interval. The better series polarity gives (S + 2|c|)/(8R), bounded by S/(4R) for independent ideal matching because 2|c| ≤ S. A perfect selector can gain at most (⟨|c|⟩ − |⟨c⟩|)/(4R) over the best fixed polarity, averaging over intervals by duration. A constant sign gives no gain. This assumes selection per interval and excludes switching losses.

**Stop rule.** Use a causal decision from past samples on unseen traces. Compare against both polarities and separate rectifiers under equal excitation. Count sensing, timing, switch leakage and increased source work. Stop if the measured gain cannot pay these costs. For moving coils verify velocity and reaction force, since load changes can change both waveforms. See the [2022 double-coil study, Fig. 5](https://www.mdpi.com/2076-3417/12/3/1166).

## H03 · Does spreading resonances raise energy?

For independent linear branches whose power scales with mass, mean specific power is a weighted average of the individual mean specific powers. This cannot beat the best single tuning on a known spectrum. The opportunity is fewer outages across changing frequencies. [Cantilever array measurements (2017), Figs. 10–12](https://www.mdpi.com/2076-3417/7/12/1324) show why phase cancellation and bridge losses matter.

**Stop rule.** Hold total moving mass, piezo volume, allowed travel, damping and measured base acceleration constant. Optimize the single resonator against the same objective as the pair. Count missed reports under unseen frequency sequences, with equal initial storage, while checking input work. Drop the pair if improved availability disappears after rectification or requires more mass or travel.

## The decisive measurement

Measure the paired difference in net usable joules per complete real operating cycle against the best feasible baseline. Count load energy and change in storage, subtract external assistance and restoration, and include uncertainty from repeated independent remounts. Stop if the upper uncertainty bound lies below the minimum useful gain. A range spanning that gain leaves the case open.
