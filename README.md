# When a CPU can settle the scheduling question

**December 28, 2026 · Synthetic benchmark · No remote compute used**

Suppose six projects compete for a shared processor budget. Each can run a CPU pilot, a GPU test, both for a cross-check, or neither. The decision is whether to take the most attractive test first or consider all six together. Tests draw on separate CPU and GPU pools. Two of twelve nominal GPU units stay in reserve.

| Choice rule | Cases at the optimum | Mean shortfall | Worst shortfall |
| --- | ---: | ---: | ---: |
| Exact CPU planner | 200 of 200 | 0% | 0% |
| Points per combined budget share | 48 of 200 | 7.69% | 41.18% |
| Same rule with a check of all singles and pairs | 48 of 200 | 7.62% | 32.94% |

Independent enumeration checked 4,096 schedules on each of 200 seeded cases and agreed with the exact planner every time. Shortfall measures the share of optimal points left unused in each case, then averages across cases. These artificial priorities do not measure saved compute hours, actual leaderboard gains, revenue or profit.

## The model

For project i, choose one mode m with CPU and GPU costs c and g and synthetic value v. A combined pilot and test earns the better single-mode value plus a small cross-check bonus. That prevents double counting the same experiment. The exact recurrence uses remaining budgets C and G.

    F(i,C,G) = max over fitting modes m of
               v(i,m) + F(i-1, C-c(i,m), G-g(i,m))
    F(0,C,G) = 0

The implementation uses the equivalent forward update over used budgets. There are only 231 possible budget pairs per layer, which makes the local CPU a natural choice. The model assumes additive values across projects and known costs. Real queue delays, repeated experiments and uncertain scores need separate validation.

## Is a quantum run justified?

In a thought experiment, an ideal oracle marks feasible schedules that beat the greedy selection. With a marked fraction p, one Grover iteration succeeds with probability p(3−4p)². Averaging that probability over all cases gives **4.96%**, compared with **1.25%** for two independent uniform draws. Neither method guarantees the optimum. This analytical calculation does not include oracle construction, error, queueing or hardware runtime. It demonstrates no speed advantage over the exact planner. Keep these small allocations on CPU.

## Prior work and reproducibility

The group and budget constraints follow the [multidimensional multiple-choice knapsack literature](https://globals.ieice.org/en_transactions/fundamentals/10.1587/e80-a_3_582/_p). The ideal probability follows [IBM's Grover lesson](https://quantum.cloud.ibm.com/learning/en/modules/computer-science/grovers). [Gilliam, Woerner and Gonciulea](https://arxiv.org/abs/1912.04088) study threshold search for constrained optimization and its oracle costs. This study contributes a reproducible test configuration and negative routing result. A priority or new-algorithm claim would be unwarranted.

With Python 3.14 and assertions enabled, run `python benchmark.py` on a copy of the script in a fresh directory. It writes `results.json` beside the script and replaces any existing file of that name. The included protocol.md describes the inputs and metrics. The results.json file contains all 200 cases. The protocol and script were prepared together before the first run, without an external preregistration.

More independent experiments at [Ashley Kalkowski Research](https://ashleykalkowski.com/projects/competition-lab/).

## Evidence and citation

See the [source and verification notes](PROVENANCE.md), [machine-readable record](research.json) and [citation file](CITATION.cff).

The [MIT license](LICENSE.txt) covers only `benchmark.py`. The results, documentation, third-party materials and other software are outside this grant.
