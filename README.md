# Formal Mathematical Reasoning via RL and Tactic Induction

Deep learning course project. Reproduction of **Peano** (Poesia & Goodman), an
environment where an RL agent learns beginner algebra from axioms using
policy-guided proof search and tactic induction.

- Original code: https://github.com/gpoesia/peano (version used: see `UPSTREAM_COMMIT.txt`)
- Original paper: "Peano: Learning Formal Mathematical Reasoning"

This repo holds my results, configuration, and analysis scripts. It does not
copy the original source code.

## Setup used
- Windows 11 + WSL2 (Ubuntu 22.04), Python 3.10, Rust stable
- RTX 3050 Laptop GPU, Ryzen 5 6600H, 6 parallel searchers (all sharing one GPU)
- Config: `config/trainer.yaml`, with overrides `n_searchers=6`,
  `gpus=[0,0]`, `iterations=10`, `eval_interval=[0,20]` (20 eval problems per domain)

## Results so far (partial run)
The run completed evaluation for 7 iterations (0-6), then crashed with a CUDA
"unknown error" during iteration 6 training. Last checkpoint: iteration 5.
6 tactics were induced by iteration 5.

Per-domain solve rates (out of 20 eval problems) are in `results/solve_rates.csv`.
Raw log: `logs/run3.log`.

Summary: subst-eval and comb-like reach 100%; one-step equations reach
roughly 45-55%; two-step equations stay at 0% within this budget.

## Reproducing
`python3 scripts/parse_log.py logs/run3.log results/solve_rates.csv`

## Next
Add an inequalities domain and measure whether induced tactics transfer.
