# A-Share Factor Discovery Research

A quantitative research system for A-shares that continuously discovers
predictive factors for **T+1 to T+3** price moves from broad volume-price data,
and produces daily post-close research candidates for human judgment.

This is a research system, not a trading system. This phase solves
**prediction only**. Position sizing, entry price, orders, fees, slippage
and account returns are out of scope for now.

## What it predicts

Four prediction tasks, evaluated separately by type — not as one up-score:

| Task | Meaning |
| --- | --- |
| A. Strong rise / continuation | A strong move continues |
| B. Start / re-start | A new move starts, or a stalled one restarts |
| C. Weak / downside | Weakness or downside continues |
| D. Repair / reversal | A weak name repairs or reverses |

## Six research lines

- **R1 — Yeren tactics.** Quantitative proxies for a Douyin creator's
  A-share tactics (leading-board龙头, limit-up / limit-down cycles,
  tail-session breaks, first-board forms, volume-price extremes).
  Tactics as stated by the creator are kept distinct from self-defined
  proxy factors.
- **R2 — Ordinary volume-price.** Momentum, reversal, volatility,
  turnover, amplitude and price-structure factors.
- **R3 — Market / peers.** Index state, market breadth, sector and
  peer diffusion, lead-lag.
- **R4 — Multi-period structure.** Daily / multi-day sequences and
  lifecycle stages (start, acceleration, exhaustion, repair).
- **R5 — Autonomous factor discovery.** Pre-registered hypotheses,
  mined and screened with a fixed evaluation gate — see below.
- **R6 — Factor combination.** How factors combine, by task and by
  market state, without hard bull/bear switching.

## Market state first

Cross-year factor comparisons are meaningless if market states differ,
so factors are chosen **by market state**, not unconditionally.

Three pre-registered states, all known at D0 close, from a 5-day
smoothed index return plus market breadth and a downside-diffusion
measure:

- `RISK_ON` — strong
- `NEUTRAL` — neutral
- `RISK_OFF` — weak

The router is frozen champions plus conditional augmentation. It never
does hard bull/bear switching and never maintains two separate
factor sets.

Strong (risk-on) days are rare — roughly 6–8% of days in the
2022–2023 window — so a state-conditional entry needs many more
observations than an unconditional one before it can be judged.

## Evaluation

Factors are judged with a fixed ex-post evaluation set (25 metrics in
the full research contract), including:

- price anchor and state machine for event labels,
- MacroAP / RankIC / LogLoss,
- fixed Top1 / Top3 with paired increments against baselines,
- two baselines: an information baseline (what the close adds over
  a frozen 14:30 control) and a selection baseline (what the factor
  adds over the champion model).

Main research time is **D0 close**, with **14:30 kept as a control**
to measure the incremental value of close / tail information.
No tick-by-tick or Level-2 data is used in this round.

A factor enters only if it passes a pre-registered gate:
bootstrap confidence interval on the RankIC difference, fold
consistency, and directional consistency on a held-out window.
A 60-trading-day forward shadow run is the binding validation;
a single backtest window is not.

See [docs/method.md](docs/method.md) for the method overview, and
[src/evaluation.py](src/evaluation.py) for a small runnable demo of
the core metrics (RankIC, TopK hit rate, lift over base rate) on
synthetic data.

## What is *not* in this repo

- No trading signals, no buy/sell advice, no entry prices.
- No proprietary factor values, candidate lists, or research
  handoffs from the private research archive.
- No tick or Level-2 data.

## Status

Research in progress. The frozen evaluation setup used in the
RC413–RC417 rounds was: 2022–2023, 239 signal days, 287,519
security-days, T+1 labels defined as strict ±5% or next-day
limit-up, a single L2 logistic-regression model, Top3 fixed at
717 seats.

## License

MIT — see [LICENSE](LICENSE).
