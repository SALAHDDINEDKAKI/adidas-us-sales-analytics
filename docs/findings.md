# Findings - Adidas US Sales Analytics

## Headline KPIs

| Metric | Value |
|---|---|
| Total Revenue | $120,166,650.00 |
| Total Profit | $47,224,967.70 |
| Overall Margin | 39.30% |
| Distinct Retailers | 6 |
| Distinct Regions | 5 |
| Distinct Products | 6 |

---

## Category 1: Overall performance

Adidas generated **$120.2M in revenue** and **$47.2M in profit** across the
dataset, an overall margin of **39.30%** - a healthy figure for footwear
and apparel retail. Sales run through 6 retailers across 5 US regions and
6 product lines.

---

## Category 2: Product performance

| Product | Units Sold | Revenue | Profit | Margin |
|---|---|---|---|---|
| Men's Street Footwear | 593,320 | $27.68M | $11.63M | **42.01%** |
| Women's Apparel | 433,827 | $23.87M | $9.69M | 40.57% |
| Men's Athletic Footwear | 435,526 | $20.58M | $7.44M | 36.14% |
| Women's Street Footwear | 392,269 | $17.20M | $6.49M | 37.75% |
| Men's Apparel | 306,683 | $16.52M | $6.38M | 38.63% |
| Women's Athletic Footwear | 317,236 | $14.32M | $5.60M | 39.10% |

**Men's Street Footwear leads on every dimension** - highest units sold,
highest revenue, highest profit, and the best margin of any product line.
It's the clear flagship.

**Men's Athletic Footwear is the one to watch**: it has the second-highest
unit volume (435,526 - almost identical to Women's Apparel), but the
**lowest margin of all six products (36.14%)**. It's moving volume without
converting that into proportional profit - exactly the "sells well but
underperforms on margin" pattern this project set out to find.

---

## Category 3: Regional performance

| Region | Revenue | Profit | Margin |
|---|---|---|---|
| West | $36.44M | $13.02M | 35.73% |
| Northeast | $25.08M | $9.73M | 38.81% |
| Southeast | $21.37M | $8.39M | 39.27% |
| South | $20.60M | $9.22M | **44.76%** |
| Midwest | $16.67M | $6.86M | 41.14% |

The clearest finding in the whole dataset: **the region with the highest
revenue has the lowest margin, and vice versa.** West leads revenue by a
wide margin ($36.44M, nearly 45% more than second-place Northeast) but
posts the weakest margin of any region (35.73%). South, by contrast,
generates the least revenue of the top four regions but converts it most
efficiently - a 44.76% margin, nine points higher than West.

---

## Category 4: Retailer performance

| Retailer | Revenue | Profit | Margin |
|---|---|---|---|
| West Gear | $32.41M | $12.20M | 37.63% |
| Foot Locker | $29.02M | $11.32M | 38.99% |
| Sports Direct | $24.62M | $10.64M | **43.23%** |
| Kohl's | $13.51M | $5.18M | 38.35% |
| Walmart | $10.51M | $3.90M | 37.15% |
| Amazon | $10.10M | $3.98M | 39.46% |

Same pattern as the regional data: **West Gear is the revenue leader but
not the margin leader.** Sports Direct, in third place on revenue, runs
the most efficient book of business in the entire retailer list at 43.23%
margin - nearly 6 points above West Gear. Walmart has the weakest margin
of all six retailers (37.15%), paired with near-bottom revenue.

---

## Category 5: Sales method performance

| Sales Method | Units Sold | Revenue | Profit | Margin |
|---|---|---|---|---|
| Online | 939,093 | $44.97M | $19.55M | **43.48%** |
| Outlet | 849,778 | $39.54M | $14.91M | 37.72% |
| In-store | 689,990 | $35.66M | $12.76M | 35.78% |

Unlike the regional and retailer breakdowns, this one has no
revenue/margin tradeoff: **Online wins on every metric** - most units
sold, most revenue, most profit, and the best margin, nearly 8 points
above In-store. In-store is the weakest channel across the board.

---

## Category 6: Time trends

| Period | Revenue |
|---|---|
| 2020 (full year) | $24.24M |
| 2021 (full year) | $95.93M |
| YoY growth | **+295.8%** |

The dominant pattern in this dataset isn't seasonality within a year -
it's growth **between** years. 2021 revenue is nearly 4x 2020's, and
that gap holds up in every single month: even 2021's weakest month
(March, $5.22M) beat 2020's strongest month (April, $3.19M) by 64%.

Within each year there is a shape worth noting, though it isn't the
same shape twice:
- **2020** peaked early (April, $3.19M) and declined steadily through
  the back half of the year, bottoming out in December ($1.08M, tied
  with June as the year's weakest months). There's no holiday-season
  uptick in 2020 at all - Q4 is this year's weakest quarter.
- **2021** dipped in Q1 (trough in March, $5.22M), climbed through
  the middle of the year, and peaked in **July** ($10.37M) - not
  December, though December ($10.34M) comes in a close second. Unlike
  2020, 2021 doesn't show a consistent decline into year-end.

Chart: `outputs/charts/01_monthly_revenue_trend.png`

**Worth flagging as a limitation** (see `docs/methodology.md`): a
~296% jump between two consecutive years is large enough that it's
worth asking *why* before treating it purely as organic growth -
possibilities include genuine business expansion, a change in how many
retailers/regions were reporting into the dataset, or a partial-year
data collection difference. This dataset doesn't include the
information needed to distinguish between those, so the finding is
reported as observed rather than explained.