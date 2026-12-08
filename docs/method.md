# Method overview

## 1. Labels

T+1 labels are defined as strict moves: ±5% or next-day limit-up.
The label definition is frozen before evaluation, and is not
re-tuned after seeing results.

Two price anchors are kept separate:

- **O1** — for ex-post factor metrics.
- **C0** — for the RC413–RC417 prediction rounds.

Mixing anchors is a look-ahead / leakage risk, so they are never
interchanged.

## 2. Controls

- **Time control:** D0 close is the main input. A frozen 14:30
  input is the control. A factor is only credited with what the
  close adds over 14:30, not with what 14:30 already knew.
- **Model control:** a single frozen champion model per task.
  A new factor must beat the frozen champion, not just a refit
  baseline on the same window — refitting the baseline on the
  test window can hide the difference.
- **Base rates:** every hit rate is reported with its base rate.
  A hit rate that rises while the base rate rises faster is
  water level, not model improvement. Lift is reported as
  hit rate minus base rate, and as hit rate divided by base rate.

## 3. Regime-conditional selection

1. Compute the market state at D0 close (risk-on / neutral /
   risk-off, pre-registered thresholds).
2. Evaluate each factor **within** each state: RankIC / AP per
   state, TopK only as lift over that state's base rate
   (TopK is underpowered after splitting the sample).
3. Accept a state-conditional augmentation only if its
   bootstrap interval on the RankIC difference excludes zero,
   folds agree in direction, and the held-out window agrees
   in direction.
4. The router adds the augmentation to the frozen champion
   in that state only. It does not switch factor sets.

## 4. Deduplication

New factors are screened for algebraic and rank equivalence
before evaluation (for example, two formulas that are the same
function of the same inputs, or rank-equivalent within a day).
Duplicates are closed at screening, not after a backtest.

## 5. What counts as evidence

- A dev-window pass alone is not evidence.
- A replay on a window the research process has already read
  is an exposed-window replay, not a clean test set. It is
  reported as such.
- Binding validation is a forward shadow run of frozen
  models / routers on genuinely new dates, with no iteration
  during the shadow.

## 6. Data

Daily and minute volume-price data only in this round.
No tick-by-tick or Level-2 data. Near-real-time quotes for
the daily watchlist use a public quote interface; that is
monitoring, not the research dataset.
