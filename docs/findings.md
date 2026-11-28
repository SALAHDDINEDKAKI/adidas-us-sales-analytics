# Findings

## Data quality

Before trusting any of the numbers below, I checked whether they could be trusted at all. They couldn't, not fully — the raw `Total Sales` and `Operating Profit` columns didn't line up with `Price per Unit × Units Sold` for a large share of rows. Rather than patch around it, I recalculated both columns from `price_per_unit`, `units_sold`, and `operating_margin`, and every figure in this document is based on the corrected values. I also dropped 4 rows (out of 9,648) with a zero or negative price or unit count.

## Revenue and profit

- Total revenue: **$120,166,650**
- Total profit: **$47,224,967.70**
- Overall margin: **39.30%**

## Products

| Product | Revenue | Margin | Units sold |
|---|---|---|---|
| Men's Street Footwear | $27.68M | 42.01% | 593,320 |
| Women's Apparel | $23.87M | 40.57% | 433,827 |
| Men's Athletic Footwear | $20.58M | 36.14% | 435,526 |
| Women's Street Footwear | $17.20M | 37.75% | 392,269 |
| Men's Apparel | $16.52M | 38.63% | 306,683 |
| Women's Athletic Footwear | $14.32M | 39.10% | 317,236 |

Men's Street Footwear leads on every metric — highest revenue, highest margin, most units. Men's Athletic Footwear is the one to flag: second-highest unit sales, but the weakest margin of any product (36.14%, more than 3 points under the 39.30% average).

## Regions

| Region | Revenue | Avg. margin |
|---|---|---|
| West | $36.44M | 39.67% |
| Northeast | $25.08M | 41.05% |
| Southeast | $21.37M | 41.92% |
| South | $20.60M | 46.69% |
| Midwest | $16.67M | 43.52% |

West brings in the most money by a wide margin — over $11M ahead of the next closest region — but it's also the least efficient. South does just over half of West's revenue and converts at about seven points higher margin.

## Retailers

| Retailer | Revenue | Avg. margin |
|---|---|---|
| West Gear | $32.41M | 41.79% |
| Foot Locker | $29.02M | 41.79% |
| Sports Direct | $24.62M | 44.49% |
| Kohl's | $13.51M | 41.93% |
| Walmart | $10.51M | 40.65% |
| Amazon | $10.10M | 41.79% |

Same pattern as regions: Sports Direct isn't the biggest partner, but it's the most efficient one, ahead of West Gear and Foot Locker on margin despite doing about three-quarters of West Gear's revenue.

## Sales channel

| Channel | Revenue | Margin |
|---|---|---|
| Online | $44.97M | 46.41% |
| Outlet | $39.54M | 39.49% |
| In-store | $35.66M | 35.61% |

No trade-off here — Online wins on both revenue and margin, and In-store loses on both. Whatever's driving that gap (lower overhead, less discounting, different customer behavior, or simply a different product and region mix) is worth digging into further, since it's the cleanest signal in the whole dataset.

## Growth

Revenue nearly tripled from 2020 to 2021 — every single month of 2021 outsold its 2020 counterpart, including the slowest months. The dataset alone doesn't say why (pandemic recovery, a specific campaign, a new retail partnership are all plausible), and I haven't yet checked whether 2020 covers the same retailers and products as 2021. I'm flagging this as something to follow up on rather than explaining it away.