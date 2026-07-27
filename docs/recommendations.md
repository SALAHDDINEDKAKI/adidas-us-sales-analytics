# Recommendations - Adidas US Sales Analytics

## Project Overview
This document translates the findings in `docs/findings.md` into
concrete, prioritized actions. Each recommendation is tied to a
specific number from the analysis - nothing here is generic retail
advice that could apply to any dataset.

---

## 1. Investigate West region's margin gap before scaling it further
West generates the most revenue of any region ($36.44M) but the
**weakest margin (35.73%)** - nine points below South, which runs the
leanest operation in the dataset (44.76% margin on $20.60M revenue).
The same pattern repeats at the retailer level: West Gear leads revenue
($32.41M) but not margin (37.63%), while Sports Direct is third in
revenue yet posts the best margin of any retailer (43.23%).

**Action**: before allocating more inventory or marketing spend to
West/West Gear on the assumption that "biggest = best," compare their
discounting practices, cost structure, and product mix against South
and Sports Direct. If West's lower margin is just economies of scale at
higher volume, that's fine - but if it's avoidable margin leakage
(deeper discounting, higher fulfillment cost, etc.), it's the single
largest profit-recovery opportunity in this dataset given West's size.

---

## 2. Review pricing or cost structure on Men's Athletic Footwear
It has the second-highest unit volume of any product (435,526 units)
but the **lowest margin (36.14%)** - nearly 6 points below the
top-performing Men's Street Footwear (42.01%), despite both being
in the same broad "Men's" segment.

**Action**: because this product already moves significant volume, even
a small margin improvement (closing part of that 6-point gap) would
produce an outsized profit gain compared to trying to grow a
lower-volume product's margin by the same amount. Worth a direct
comparison against Men's Street Footwear to understand what's
structurally different - unit cost, discount frequency, or retailer mix.

---

## 3. Shift incremental investment toward the Online channel
Online is the only sales method with no revenue/margin tradeoff in this
data - it leads on units sold (939,093), revenue ($44.97M), profit
($19.55M), **and** margin (43.48%). In-store trails on every one of
those same metrics, including the weakest margin of the three channels
(35.78%).

**Action**: treat Online as the channel to prioritize for incremental
marketing and inventory investment. Separately, investigate what's
structurally weighing down In-store margin (occupancy cost, staffing,
heavier discounting to drive foot traffic) before investing further
there.

---

## 4. Renegotiate terms with Walmart or reassess the relationship
Walmart has the **weakest margin of any retailer (37.15%)** combined
with the second-lowest revenue ($10.51M) - underperforming on both
dimensions simultaneously, unlike West Gear (strong revenue, weak
margin) or Sports Direct (moderate revenue, strong margin).

**Action**: this is the retailer relationship with the least
justification for its current terms. Worth a pricing/terms review, or
at minimum benchmarking against Amazon - similar revenue ($10.10M) but
a meaningfully better margin (39.46%).

---

## 5. Confirm the driver behind 295.8% year-over-year growth before planning around it
Revenue grew from $24.24M in 2020 to $95.93M in 2021 - a jump large
enough that it changes the shape of the entire dataset (every single
month of 2021 outsold every single month of 2020). This is the biggest
number in the whole analysis, and also the one with the least available
explanation in the data itself.

**Action**: before building forecasts or strategic plans that assume
continued ~300% growth, confirm what actually drove it - genuine demand
growth, expanded retailer/region coverage, or a data collection change
between years. Treat this finding as "reported, not yet explained" (see
`docs/findings.md`, Category 6) until that's confirmed.

---

## Summary priority order
1. **West region margin review** - largest dollar opportunity given its
   size
2. **Men's Athletic Footwear pricing/cost review** - high volume makes
   small margin gains valuable
3. **Online channel investment** - no-tradeoff opportunity, already the
   best-performing channel
4. **Walmart relationship review** - weakest performer on both revenue
   and margin
5. **YoY growth driver confirmation** - a prerequisite for any
   forward-looking planning, not a standalone action