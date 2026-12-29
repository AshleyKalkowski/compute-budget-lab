# Compute Budget Lab provenance

Ashley Kalkowski · Synthetic scheduling benchmark · Local CPU

The [original public commit](https://github.com/AshleyKalkowski/compute-budget-lab/commit/f108c1ee899fac3857fe1b159a08dff05d5b7c91) is dated 28 December 2026 at 22:13:38 UTC. It includes the protocol, script and 200 recorded cases together. The protocol describes the intended test. The commit alone cannot establish what was fixed before execution. There was no external preregistration.

## Original files

These SHA-256 digests cover the raw bytes at that commit. A checkout that converts line endings can differ. The [machine-readable record](research.json) includes pinned download URLs.

| Original file | Bytes | SHA-256 |
|---|---:|---|
| [benchmark.py](https://raw.githubusercontent.com/AshleyKalkowski/compute-budget-lab/f108c1ee899fac3857fe1b159a08dff05d5b7c91/benchmark.py) | 2,840 | `0c392af74fb6a3369d46277ff7b8b233620db8ea0ccd7e0133a353e10a43c284` |
| [protocol.md](https://raw.githubusercontent.com/AshleyKalkowski/compute-budget-lab/f108c1ee899fac3857fe1b159a08dff05d5b7c91/protocol.md) | 1,734 | `794416dfa5034e74998852c494d023425a8d5cb5de56bc6a303a0c64106965d4` |
| [results.json](https://raw.githubusercontent.com/AshleyKalkowski/compute-budget-lab/f108c1ee899fac3857fe1b159a08dff05d5b7c91/results.json) | 83,017 | `01a2277ae2c89a3312fc4255d41bc2446b693874e9cc6c0b0a88340e07d56d72` |

## Reproduce the result

Put a copy of `benchmark.py` in an empty directory. In that directory, use Python 3.14 with assertions enabled and run

```sh
python benchmark.py
```

It prints a summary and writes `results.json` beside the script, replacing any existing file there. Preserve the downloaded reference separately and compare the parsed JSON. A local replay with Python 3.14.7 reproduced the recorded fields for every seed from 61000 through 61199.

For each case the script scores all 4,096 combinations of four choices across six projects, including infeasible choices. It checks the dynamic program's winning score against the maximum by enumeration. This checks consistency inside one program. Both methods use the same generated inputs. The budgets of 20 CPU units and 10 GPU units are abstract constraints.

| Rule | Total synthetic points | Cases at optimum | Mean shortfall |
|---|---:|---:|---:|
| Exact | 19,465 | 200 | 0% |
| Greedy | 17,957 | 48 | 7.69% |
| Better of greedy and the best single or pair | 17,969 | 48 | 7.62% |

Shortfall is the average of each case's lost fraction of its optimum. It says nothing about real queue times or money saved.

## Quantum evidence

[IBM's Grover lesson](https://quantum.cloud.ibm.com/learning/en/modules/computer-science/grovers) supplies background. **This study used no IBM hardware, cloud job or quantum simulator.** The script counts feasible schedules that strictly beat the greedy score, divides by 4,096 to obtain p and compares p(3−4p)² with 1−(1−p)². Their means over all cases are 4.96% and 1.25%. They concern improvement over greedy. They do not measure success at reaching the optimum, hardware throughput or quantum advantage.

## Attribution and rights

Ashley Kalkowski prepared the benchmark with assistance from OpenAI Codex. Cite the [recorded snapshot](CITATION.cff). The current [MIT grant](LICENSE.txt) applies only to `benchmark.py`. It excludes the protocol, data, documentation and third-party materials.
