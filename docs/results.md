# Verified results

## Frozen evaluation setup (RC413–RC417)

- Window: 2022–2023, 239 signal days, 287,519 security-days
- T+1 labels: strict ±5% or next-day limit-up
- Model: a single L2 logistic-regression model per task
- Top3 fixed at 717 seats in the 2022–2023 window,
  726 seats in the 2024 replay (242 days)

## 2024 replay — Top3, with base rates

This is an **exposed-window replay, not a clean test set**:
the research process had already read 2024 labels in earlier
rounds (RC366 / RC372), so 2024 cannot be used as an
independent test set. It is reported here as a consistency
check, with base rates shown so the lift is interpretable.

| Task | Top3 hits / seats | Hit rate | Base rate | Lift (pp) | Hit / base |
| --- | --- | --- | --- | --- | --- |
| Strong rise / continuation (U_STATE) | 342 / 726 | 47.11% | 5.64% | +41.47 | 8.4× |
| Strong downside (D_ACCEPT) | 303 / 726 | 41.74% | 4.63% | +37.11 | 9.0× |
| Ordinary upside (ORD_E_U) | 438 / 726 | 60.33% | 47.88% | +12.45 | 1.26× |
| Ordinary downside (ORD_BOTH_D) | 465 / 726 | 64.05% | 49.41% | +14.64 | 1.30× |

Two readings matter more than the hit rates themselves:

1. **The 2024 base rate rose sharply.** Overall Y1 base rate
   was 5.64% in 2024 vs ~2.6% in the 2023 out-of-sample window
   (risk-on days: 11.15% vs 2.91%). The champion hit rate rose
   with it, so the rise is mostly water level, not model
   improvement: lift rose only ~6pp while the hit/base ratio
   fell from ~14.5× to ~8.4×.
2. **Downside factors systematically beat upside ones** in
   these rounds. In the RC416 dev gate, only 3 of 80
   role×factor combos passed, all on D_ACCEPT; the ordinary-down
   combination worked while the ordinary-up combination did not.

## What did *not* work

- Close (D0) adds nothing for strong-up over the frozen 14:30
  control in RC415 (U_STATE 271/717 ties M_EVENT 271).
- No new factor in RC416 beat the frozen champion on the
  2024 replay (best new factors were −12/−13 seats vs the
  frozen champion, with intervals crossing zero).
- A regime-conditional entry (F55 × U_STATE × RISK_ON) was
  only an unjudged observation on 14 risk-on days in the
  2023 out-of-sample window (Top3 19/42 vs champion 17/42,
  +2 seats) — not a validated regime factor.

## Binding validation

A 60-trading-day forward shadow run of frozen champions /
routers on genuinely new dates, with no iteration during
the shadow. A dev-window pass alone is not evidence.
