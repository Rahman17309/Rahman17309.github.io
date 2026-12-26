# Builds the project case-study pages in /work from the data below.
# Run: python3 tools/build_cases.py   (adding a project = add one dict to CASES and re-run)
import html, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
GH = "https://github.com/Rahman17309/"
V = "9"

CASES = [
  dict(
    slug="revenue-demand-forecasting", title="Tamarind Lane: Revenue & Demand Forecasting", kicker="Retail · Forecasting · Backtesting + rupee impact",
    date="Dec 2026", role="Solo project · end to end", cover="assets/projects/forecast.jpg",
    summary="A fictional 12-store grocery chain in Hyderabad, Bengaluru and Vijayawada plans cash and stock by copying last year. Two forecasts (13 weeks of revenue for Finance, 28 days of units for every store and category) tested the way they would be used, with calibrated ranges, a planning dashboard and a rupee value on what the better forecast is worth and what it is not.",
    kpis=[("10.1% vs 16.4%", "spare stock needed to serve 97% of customers: Prophet vs the best simple rule"), ("Rs 35.9 lakh", "a year less stock wasted or carried (Rs 82.2 lakh vs copying last year)"), ("97.0%", "of holdout demand served with buffers sized on the backtest; the rule fell to 95.4%"), ("4.9% vs 7.3%", "holdout revenue WAPE, ETS vs same week last year")],
    problem="Tamarind Lane's Finance team needs a 13-week sales number and a range the cash plan can survive; its stores need to know how many units of each category to order for the next 28 days. Both copy last year, which fails when Diwali moves by three weeks, when new stores carry most of the growth, and when last year's 'sales' were really the size of the delivery because the shelf emptied at 5 pm. Leadership asked one question: is a model worth it, or does a simple rule do as well?",
    data="Eleven raw extracts from a seeded generator with documented assumptions (855,030 POS rows, a stock-out log, offers, price list, store closures, festival calendar), 3 Apr 2023 to 29 Nov 2026, with an answer key the pipeline never reads. Synthetic by choice: demand behind an empty shelf is never recorded in real life, so only generated data can show whether the repair works. Adding up the raw POS file overstates revenue by 23.7%; after 24 logged cleaning rules every one of 13,363 store-days ties to the till, and only 27% of missing till rows turn out to be real zeros.",
    approach=[
      ("Cleaning: sales are not demand", "Every store x item x open day gets a status (normal, sold out early, empty all day, real zero, lost file), and demand behind an empty shelf is rebuilt from the hour it emptied. Sales understate demand by 2.6% in the week before Diwali; the repair is within 0.01% of the answer key."),
      ("Exploratory analysis before any model", "New stores carry 11.5 of 18.8 points of growth, so revenue is modelled per store-day. A fixed yearly shape leaves 72% of its error in the months where festivals move, and price elasticity fitted one category at a time is off by 0.44 against 0.13 pooled."),
      ("Point-in-time SQL", "Rolling-origin backtests in DuckDB with ASOF joins, so each forecast sees only what a planner knew that Monday. A careless backtest would have used 47% of offer days before they were agreed; 13 leakage checks stop the build."),
      ("Models with a rule fixed in advance", "Seasonal naive vs ETS vs Prophet on 16 revenue and 18 demand origins, with a sign-test decision rule committed before the first fit. ETS wins revenue (beats the bar in 15 of 16 origins, ties Prophet 8-8); Prophet wins demand (18 of 18). Model ranges were too narrow (65% coverage), so ranges are calibrated from backtest errors. The holdout was scored once."),
      ("Planning-cockpit dashboard", "One self-contained page in ECharts: a 13-week fan chart, scenario sliders (like-for-like, store closure, range level, cash floor), a scrubber over all 17 forecast dates and a store x category demand heat map. Written only after 14 tie-out checks; a headless browser drives every control."),
      ("Rupee impact at a matched service level", "Each method's order buffers are sized on the backtest to serve exactly 97% of demand; the spare stock that buys is valued with named assumptions, the same buffers are tested on the holdout, and 1,000 origin resamples give a measured interval kept apart from the assumption range. 15 tie-outs."),
    ],
    findings=[
      "To serve 97% of customers, Prophet's orders carry 10.1% spare stock against 16.4% for the last-4-weekdays rule and 21.2% for a copy of last year, and the gap holds at every service level from 90% to 99%.",
      "Out of sample the simple rules also slip on service: with the backtest buffers unchanged, Prophet served 97.0% of holdout demand, the rule 95.4% and the copy of last year 94.5%.",
      "That is worth Rs 35.9 lakh a year against the rule (measured interval Rs 26.4 to 44.5 lakh; Rs 14.9 to 66.2 lakh with the assumptions), and 99.5% of it is in milk, bread and vegetables, where spare stock is thrown away. Perishables go first.",
      "The revenue model does not earn Finance a smaller cash buffer: it wins on weeks (4.9% vs 7.3% WAPE on the holdout) but on 13-week totals its average miss is 2.9% against 3.1% for a copy of last year, and its 1-in-10 buffer is Rs 1.02 cr against Rs 0.83 cr.",
      "Right now the old rule would buy Rs 75.2 lakh more stock at cost for the four weeks after Diwali, Rs 47.3 lakh of it in Snacks & Sweets, because it repeats a month that contained the festival.",
    ],
    table=("Levers, Rs lakh (low / base / high)", ["Lever", "Kind", "Low", "Base", "High"],
      [["Stores order from Prophet instead of the 4-weekday rule, a year", "measured x assumed", "14.9", "35.9", "66.2"],
       ["Stores order from Prophet instead of copying last year, a year", "measured x assumed", "40.5", "82.2", "137.5"],
       ["Cash buffer sized on ETS instead of copying last year, a year", "measured x cost of funds", "-4.6", "-1.9", "4.8"],
       ["Extra stock the old rule would buy, 30 Nov to 27 Dec 2026", "exposure, at cost", "70.5", "75.2", "79.9"]]),
    images=[("assets/cases/forecast/06_tradeoff.webp", "Fill rate against spare stock: a better forecast moves the whole curve, and the holdout dots show the simple rules slipping"),
            ("assets/cases/forecast/06_levers.webp", "The levers side by side: the money is in store replenishment, not in the cash plan"),
            ("assets/cases/forecast/06_cash_buffer.webp", "13-week totals over 16 backtest quarters: ETS and a copy of last year are hard to tell apart, so the cash buffer stays"),
            ("assets/cases/forecast/01_diwali_moves.webp", "Why copying last year fails: Diwali moved by three weeks and the copy put the peak in the wrong week")],
    insight="I expected the revenue model to be the headline, because it beats the spreadsheet on almost every week. It was not. Finance's cash buffer depends on the 13-week total, and over a quarter weekly errors cancel, so a copy of last year is nearly as good there and the model earns no smaller buffer. The money turned out to be in the stores, and only once the comparison was made at a matched service level: a WAPE gap of 3 points means nothing to a store manager, but 'the same 97% of customers served with 38% less spare stock' does. I put the result that went against the model in the report next to the one that went for it.",
    limits=["Tamarind Lane and its data are generated; the method carries over, the rupees describe a fictional chain.", "The replenishment comparison treats each store-category-day on its own (no lead times, pack sizes or carry-over) and values a lost sale at margin only.", "The write-off share of spare perishables is assumed (30% to 70%) and moves the saving more than the measurement does; a six-store pilot that logs waste would settle it.", "The backtest contains one Diwali, so a festival-adjusted revenue model cannot be chosen honestly yet; the build-up week gets a review flag."],
    tools=["SQL (DuckDB)", "Python", "statsmodels (ETS)", "Prophet", "pandas", "SciPy", "ECharts", "matplotlib", "Playwright", "Jupyter"],
    links=[("View code on GitHub", GH + "revenue-demand-forecasting"), ("Read the recommendations report", GH + "revenue-demand-forecasting/blob/main/reports/recommendations.md"), ("Open the planning dashboard", "forecast-cockpit-dashboard.html")],
    embed="forecast-cockpit-dashboard.html",
  ),
  dict(
    slug="sql-business-case-study", title="HomeCo: Advanced SQL Case Study", kicker="Retail · Data warehouse · SQL + statistics",
    date="Dec 2026", role="Solo project · end to end", cover="assets/projects/sqlcase.jpg",
    summary="A fictional Indian home-and-kitchen retailer with stores, a website, an app and a marketplace, each on its own system: building its first analytics warehouse from twelve messy extracts, answering 24 leadership questions in DuckDB SQL with every answer tied to finance totals, and putting a rupee value on what to do next.",
    kpis=[("+50.6%", "realised sales growth in FY26, once CDC versions, duplicates and returns are handled"), ("110 / 110", "checks from raw file to published answer, including an independent pandas path"), ("Rs 95.6 lakh", "margin the list-price increases added; they pay at any elasticity the data allow"), ("+12.9%", "units from the GST cut, net of a placebo year (95% CI +4.2% to +22.5%)")],
    problem="HomeCo grew from a store chain into an omnichannel retailer over two financial years, and every department reports a different number: e-commerce counts orders from the order export, finance counts cash from the payment gateway, and the CRM counts some customers twice. The new analytics lead is asked to build one warehouse with a documented grain for every table, a customer dimension that remembers each customer's city and loyalty tier at the time of every order, and effective-dated prices and tax, and then to answer 24 questions from leadership on sales, customers, pricing and tax, operations and order-to-cash.",
    data="Twelve CSV extracts from six systems (162,351 order versions, 215,781 lines, 136,310 payments, 60,862 shipments, a CRM with a change log, effective-dated prices and GST rates), produced by a seeded generator so that every problem in them is known: CDC versions and replayed batches, five timestamp formats across time zones, duplicate customers and shared family phones, a marketplace feed that sent prices without GST for a quarter, zero quantities, duplicate gateway callbacks and courier clock errors. HomeCo, its brands and customers are fictional. The clean base is 124,361 orders and Rs 46.08 crore of sales including GST, and a six-step revenue bridge ties it to the raw files to Rs 0.00.",
    approach=[
      ("Staging and cleaning in SQL", "39 logged DuckDB rules, a quarantine table with the reason for every removed row and 28 validation checks. Keeping only the latest CDC version alone stops orders being overstated by 30.5% and sales by 27.9%; the pipeline is scored against the generator's answer key and matches it to the paisa."),
      ("Star-schema warehouse", "Five dimensions and five facts with 37 tests. The CRM keeps only current values, so the SCD Type 2 customer history is rebuilt: tiers from the spend rule (all 4,219 logged upgrades reproduced to the minute) and pre-move cities from store visits (601 movers, all correct). A Type 1 dimension would credit Gold members with 3.2x the sales they made while Gold."),
      ("24 questions in SQL", "One file per question with its grain stated: CTEs at one grain each, LAG and LEAD, running and centred windows, RANK and NTILE, GROUPING SETS, point-in-time joins to effective-dated prices, range joins to a month-end spine and a difference-in-differences with a placebo year. 17 tie-outs stop the run on a mismatch; the first failure was a real finding, Rs 12.6 lakh of March cash collected in April."),
      ("Validation and statistics", "An independent pandas path from the raw CSVs reproduces 12 headline numbers. Week-block, SKU-cluster and customer bootstraps put 95% intervals on the three causal answers, and 12 placebo spend thresholds give the Gold upgrade a comparison group. Query plans for all 27 queries; one range join rewritten as a running sum (1.31 million intermediate rows down to 240,827)."),
      ("Query-console dashboard", "A single-file page in Vega-Lite: pick a question and see the finding as a headline, then the chart, the answer table or the SQL itself. The build re-runs every query and requires byte-identical output before the page is written (29 checks), and a headless-browser test checks all 72 question-and-view combinations."),
      ("Rupee impact and recommendations", "Eight impact queries feed seven levers sized as low / base / high ranges, with measured intervals kept apart from named assumptions and 14 tie-outs to the published answers. Break-even points, a placebo for the one store closure and within-cell comparisons for late deliveries keep the figures from being overstated."),
      ("Fresh-clone check", "A clean clone in a new environment rebuilds everything in 81 seconds, and a verify script compares all 74 committed data files and 6 notebooks with the committed versions, leaving query timings out. 70 data files come back byte-identical, two move in the 12th digit with newer NumPy and SciPy, and 80 of 80 results reproduce."),
    ],
    findings=[
      "Growth is volume, not baskets: realised sales rose 50.6% in FY26, orders 47.3% and average order value 2.1%. Like-for-like stores grew 27.8%; online made 55% of the increase.",
      "Pricing is where the money was made. 400 list-price increases (average +8.6%) added Rs 95.72 lakh of margin, units did not measurably react, and the increases would only have lost money at an elasticity of -2.39, far outside the measured interval (-0.42 to +0.70).",
      "The GST cut raised units 12.9% net of a placebo year. National brands passed on only 55% of it and kept Rs 12.77 lakh in 191 days, and the private label, which passed on 95%, gained no measurably larger volume (+9.9% vs +13.6%, intervals overlapping).",
      "Gold changes nothing measurable: spend falls 58% after an upgrade, but the same fall follows placebo spend thresholds, and the calibrated effect is +0.4% (95% CI -3.1% to +4.0%). That caps what Gold benefits should cost at Rs 98 per new member.",
      "Operational fixes are small in rupees. Courier C is on time 44.5% of the time against 70.7%, but late parcels are not returned more or reordered less, and a prepaid nudge for COD orders is worth Rs 0.1-1.4 lakh a year.",
    ],
    table=("Seven levers, gross margin in Rs lakh (low / base / high)", ["Lever", "Kind", "Low", "Base", "High"],
      [["List-price increases already taken", "realised", "81.77", "95.59", "116.55"], ["GST cut kept on national brands (191 days)", "realised", "12.77", "12.77", "12.77"],
       ["JAI01 store closure, a year", "decision taken", "-9.13", "-7.25", "-5.36"], ["Gold tier, FY26 new members, 180 days", "programme", "-2.13", "0.31", "2.78"],
       ["Receivables carrying cost, a year", "cost", "-1.44", "-1.26", "-1.08"], ["Prepaid nudge for COD (Rs 50), a year", "action", "0.09", "0.58", "1.41"],
       ["Move Courier C volume, customer value, a year", "action", "0.00", "0.00", "0.33"]]),
    images=[("assets/cases/sqlcase/06_impact_ranges.webp", "Seven levers side by side: realised pricing gains dwarf the operational fixes"),
            ("assets/cases/sqlcase/06_price_increase_net.webp", "Extra margin from the price increases at every elasticity, with the measured interval and the break-even"),
            ("assets/cases/sqlcase/04_gold_placebo_thresholds.webp", "Gold against 12 placebo spend thresholds: the drop after an upgrade is the same with or without the tier"),
            ("assets/cases/sqlcase/06_jaipur_vs_cities.webp", "After the Jaipur store closed, its customers grew least of the 19 cities given the same comparison")],
    insight="The answers that changed were the ones with a trap in them, and the trap was always about what you compare with. Gold members spend 58% less after upgrading, which reads as a failing programme, until you see that spend falls by the same amount after any spend threshold, because a burst of buying is what crosses it. 25% of customers whose COD parcel came back ordered again within a month, which reads as most of the sale recovered, until you see that 22% of customers whose parcel arrived did the same. Each causal number in this project was checked against a comparison where nothing should happen before it was allowed into the report.",
    limits=["HomeCo and its data are generated. The generator's true effects are known, and the methods recover them; on real data they would not be known in advance.", "The extracts hold unit cost but no rent, staff, courier rates or marketing spend, so every rupee figure is gross margin. A closure or a courier switch needs those costs to be judged in full.", "For Gold and price increases the data say 'no effect detected'. The money is sized on the interval, not on zero, and the next round of increases should be run as a randomised test.", "Jaipur has one quarter after the closure and the GST comparison uses eight-week windows; both should be re-measured as data arrive."],
    tools=["SQL (DuckDB)", "Python", "pandas", "SciPy", "Vega-Lite", "matplotlib", "Playwright", "Jupyter"],
    links=[("View code on GitHub", GH + "sql-business-case-study"), ("Read the recommendations report", GH + "sql-business-case-study/blob/main/reports/recommendations.md"), ("Open the query console", "sql-console-dashboard.html")],
    embed="sql-console-dashboard.html",
  ),
  dict(
    slug="customer-retention-cohort-rfm", title="Customer Retention: Cohorts, RFM & Churn Signals", kicker="Retail · Retention & CRM · SQL + modelling",
    date="Dec 2026", role="Solo project · end to end", cover="assets/projects/retention.jpg",
    summary="Two years of real transactions from a UK online gift-ware wholesaler: how well it keeps customers, which ones are worth fighting for, which behaviours warn that a customer is going quiet, and what a targeted win-back call list is worth against calling everyone.",
    kpis=[("£1.70m", "revenue at stake, measured (not the £1.96m shortcut)"), ("4.1%", "save rate at which the top 850 calls pay, vs 7.5% calling everyone"), ("69.9%", "of 12-month revenue from the 16.6% who are Champions"), ("0.771", "out-of-time AUC, vs 0.765 for plain RFM")],
    problem="The company sells all-occasion gift-ware through its own website, mostly to small shops that restock through the year, so revenue depends on customers coming back. The Head of CRM has a small retention budget and five questions: how cohorts retain, who the customers are today, which behaviours predict a customer going quiet, how much of the apparent churn is just Christmas-only buying, and what a targeted win-back programme is worth compared with contacting everyone.",
    data="UCI Online Retail II (CC BY 4.0): every invoice line between 1 Dec 2009 and 9 Dec 2011, 1,067,371 rows, downloaded from a pinned mirror and checked against SHA-256 hashes. 28 logged cleaning rules move 40,301 rows (3.78%) to a quarantine table with a reason, and 17 validation checks must pass. The biggest trap: 1–9 Dec 2010 appears in both workbook sheets (22,844 rows, £378,710). The clean data supports 5,839 customers, 36,319 orders and £16.40m of net product revenue.",
    approach=[
      ("Logged cleaning pipeline", "Sheet-overlap duplicates, stock write-offs, bad-debt adjustments, returns matched back to the purchase they reverse, and orders cancelled in full. Two caveats carried all week: Dec 2009 is left-censored, and guests (22.77% of lines) are invisible."),
      ("EDA with survival analysis", "Kaplan-Meier time to second order (70.5% of new customers reorder within a year, median wait 126 days), Lorenz curve (Gini 0.736), and a log-rank test showing Sep–Nov joiners reorder less within a year (61.2% vs 73.2%, p = 0.00044)."),
      ("SQL deep-dive in DuckDB", "Six queries with CTEs and window functions: cohort retention on a zero-filled grid, cumulative revenue per new customer (£446 in month 0, £1,512 by month 12), tie-safe RFM scores at any snapshot, segment migration and lapse against each customer's own rhythm."),
      ("Churn model, out of time", "Point-in-time features at 15 monthly snapshots, a purge gap so no training label overlaps the test window, logistic regression vs gradient-boosted trees chosen on validation, and a paired bootstrap against the RFM score on a test snapshot scored once."),
      ("Lab-notebook dashboard", "One self-contained page built with Observable Plot: hover a cohort and it lights up in every chart; click a segment to list its customers with churn risk. 10 tie-out checks must pass before the page is written."),
      ("Impact and recommendations", "The value of a save measured on the same Dec–Mar window a year earlier, four call policies compared on break-even save rate, call depth, a power calculation for a holdout test, a Christmas-buyer test and a second-order programme, with 1,000 seeded bootstrap draws."),
      ("Fresh-clone check", "A clean clone in a new environment rebuilds everything in 68 seconds, and a verify script compares every table and notebook output with the committed version. It caught float noise from parallel sums in three dashboard marts and a missing dependency; after the fixes, 32 of 32 results reproduce."),
    ],
    findings=[
      "Retention is a calendar effect as much as a decay: 20.9% of new customers order again in month 1, it slides to 13.4% by month 10, and Christmas pulls month 12 back to 18.4%.",
      "RFM was already most of the answer. Fifteen features beat the RFM score by +0.006 AUC (95% CI 0.000 to 0.011). The model earns its place by ranking money: ordered by risk × spend, the riskiest 20% hold 48.9% of churners' spend, against 10.8% ordered by risk alone.",
      "A save is worth £0.59 to £2.24 of next-year revenue per £1 of last year's spend, because churners still bring something back and big accounts that stay spend less. That puts revenue at stake at £1.70m (95% CI £1.54m–£1.86m), not £1.96m.",
      "The 850 customers with the most value at stake pay for £12 calls if 4.1% of would-be churners are kept; calling all 4,250 needs 7.5%. A 425 / 425 holdout detects a 10% save rate only 34% of the time, so the first step is a properly sized test.",
    ],
    table=("Four ways to spend the calls (£12 a call, 40% margin: assumptions)", ["Policy", "Calls", "Revenue at stake", "Per call", "Break-even save rate"],
      [["Call everyone scored", "4,250", "£1,696,404", "£399", "7.5%"], ["Top 850 by risk × spend (model list)", "850", "£611,872", "£720", "4.2%"],
       ["Top 850 by risk × value of a save", "850", "£622,836", "£733", "4.1%"], ["Top 850 by risk alone", "850", "£259,795", "£306", "9.8%"]]),
    images=[("assets/cases/retention/24_programmes.webp", "Money per call and the save rate each call list needs to break even"),
            ("assets/cases/retention/23_value_of_a_save.webp", "What a save is worth per £1 of last year's spend, by spend band"),
            ("assets/cases/retention/10_cohort_retention_heatmap.webp", "Monthly cohort retention: the Christmas diagonal"),
            ("assets/cases/retention/19_churn_gains.webp", "Out-of-time gains: churners caught vs churners' spend caught")],
    insight="Nobody knows how many churners a call keeps, and the data has no campaign to learn it from. So I sized every option by the save rate it needs to break even rather than by a guess: the value-ranked list pays at half the rate that calling everyone does, whatever the true number turns out to be. The surprise was Christmas buyers. I expected customers who buy almost only in Sep–Dec to come back in the autumn on their own and planned to keep them off the January list; on history they returned no more often than other churners (32.3% vs 29.3%, p = 0.100), so they stay on it.",
    limits=["The data covers Dec 2009 – Dec 2011. The method transfers to current data; the £ figures do not.", "Call cost (£12), email cost (£1) and gross margin (40%) are assumptions; every result also comes as a break-even and a sensitivity grid.", "The value of a save and of a second order are observational, so they are upper estimates of what a call or an email causes. A holdout test measures the real effect.", "Guest checkouts (22.77% of lines) have no customer ID and are not covered."],
    tools=["SQL (DuckDB)", "Python", "pandas", "scikit-learn", "statsmodels", "SciPy", "Observable Plot", "matplotlib", "Jupyter"],
    links=[("View code on GitHub", GH + "customer-retention-cohort-rfm"), ("Read the recommendations report", GH + "customer-retention-cohort-rfm/blob/main/reports/recommendations.md"), ("Open the live dashboard", "retention-dashboard.html")],
    embed="retention-dashboard.html",
  ),
  dict(
    slug="olist-ecommerce-analytics", title="Olist E-commerce Analytics", kicker="E-commerce · Delivery & reviews · SQL + statistics",
    date="Dec 2026", role="Solo project · end to end", cover="assets/projects/olist.jpg",
    summary="About 100,000 real orders from Olist, a Brazilian marketplace: what drives 1-star reviews, which part of delivery fails, and what each fix is worth, from a hash-verified download to a ranked, sized action list.",
    kpis=[("−1.94★", "per late order, after controls and seller fixed effects"), ("36.8%", "of 1-star reviews come from the 6.7% of orders that arrive late"), ("58.9%", "of late orders removable with three levers"), ("1,609", "1-star reviews a year avoided")],
    problem="Olist lets small Brazilian sellers sell on the big marketplaces through one contract and handles payments and logistics partners. Between January 2017 and August 2018 monthly orders grew from 800 to more than 6,000. The Head of Marketplace Operations wanted to know whether the customer experience kept up, what really drives bad reviews, and which fix to fund first.",
    data="The public Olist dataset (CC BY-NC-SA 4.0): nine related tables with 99,441 orders, 112,650 items, payments, 99,224 reviews, products, sellers and 1 M geolocation rows. A pinned download checks every file against a SHA-256 hash. 32 logged cleaning rules flag rather than drop bad rows (for example 166 orders handed to the carrier before they were placed), and 23 validation checks pass.",
    approach=[
      ("Logged cleaning pipeline", "32 rules with row counts, a quarantine table and 23 validation checks; key counts re-derived in DuckDB SQL; a complete-months window (Jan 2017 – Aug 2018, 99,092 orders)."),
      ("EDA", "Growth was volume (orders +135%, average order value flat at R$137). On-time orders average 4.29★; 8–14 days late average 1.67★. Lateness peaks in Nov 2017 and Feb–Mar 2018 and in states far from São Paulo."),
      ("SQL deep-dive in DuckDB", "Delivery split into three legs (87% of the extra time on late orders is carrier transit), a lane matrix (SP → RJ: 8.5% of orders, 17.6% of late ones), a seller scorecard with Wilson and Bayesian guards (78 sellers flagged), cohorts and split-basket detection."),
      ("Statistics", "The 2-star gap tested against confounding: controls for month, geography, category, basket and promised time, seller fixed effects with clustered errors, a matched comparison, dose-response, a negative control and a power check on repeat purchases."),
      ("Interactive report", "A hand-built d3 report: brush the timeline, click a state on a Brazil tile map or a route, and every number recalculates from an additive cube. 9 tie-out checks must pass before the page is written."),
      ("Impact and recommendations", "Three levers sized per month × lane × handoff cell on the last 12 months with targets taken from Olist's own data, 1-star reviews from the refit model, 300 bootstrap draws, sensitivity checks and a carrier break-even; 6 ranked actions with owners."),
    ],
    findings=[
      "A late delivery costs 1.94 stars (95% CI 1.89–1.99) even when each seller is compared with itself: 96% of the raw gap survives the controls. Lateness accounts for 2,984 of 9,313 1-star reviews.",
      "74.5% of late orders are reviewed before the parcel arrives, because the survey goes out around the promised date. Most of the damage is done while the customer is waiting.",
      "In the last 12 months, sellers handing over by the shipping limit, SP → RJ at the median São Paulo lane and peak months at off-peak reliability would remove 3,392 of 5,762 late orders (58.9%) and 1,609 1-star reviews. The late rate would fall from 7.76% to 3.19% and the rating rise from 4.134 to 4.221.",
      "Repeat revenue is not the business case: with a ~2% return rate the levers keep about R$1,579 of repeat GMV a year. The case rests on the rating every future buyer sees.",
    ],
    table=("What each lever is worth (Sep 2017 – Aug 2018, 95% intervals)", ["Lever", "Late orders avoided", "1-star reviews avoided"],
      [["A · Sellers hand over by the shipping limit", "1,182 (1,130–1,260)", "522 (493–564)"], ["B · SP → RJ at the median SP lane (17.59% → 8.30%)", "574 (474–650)", "294 (246–332)"],
       ["C · Peak months at off-peak reliability (ceiling)", "2,152 (2,073–2,277)", "1,056 (1,007–1,133)"], ["A + B + C, overlap removed", "3,392 (3,303–3,527)", "1,609 (1,546–1,699)"]]),
    images=[("assets/cases/olist/06_levers.webp", "Late orders and 1-star reviews avoided a year, by lever"),
            ("assets/cases/olist/06_monthly_scenario.webp", "Monthly late rate, actual vs with the three levers"),
            ("assets/cases/olist/04_dose_response.webp", "Each extra week late costs more stars, after controls and seller fixed effects"),
            ("assets/cases/olist/06_lane_premium.webp", "SP → RJ carrier premium vs cost per 1-star review avoided")],
    insight="Late orders look different before they ship (more peak months, more Rio and North-East), so the raw 2-star gap could have been about where and when people buy. It wasn't: the penalty survives every control. The surprise was timing. Three in four late orders are reviewed before the parcel arrives, so a revised-date message before the survey is the cheapest thing to test first. After that: a call list of 69 sellers who cause half of the missed shipping limits, a longer promise in peak months, and a re-tender of the SP → RJ lane, where each R$1 of premium per parcel costs about R$21 per 1-star review avoided.",
    limits=["The public data has no margins, carrier prices or support costs, so value is given in late orders, 1-star reviews and GMV, with the carrier choice as a break-even.", "Lever targets are observational. Lever C (peak capacity) is a ceiling; with half the peak gap closed, the three levers remove 44.2% of late orders.", "The revised-date message's ceiling (675 1-star reviews a year) is observational and needs an A/B test before it counts.", "The data covers 2017–2018. The method transfers to current data; the reais figures do not."],
    tools=["SQL (DuckDB)", "Python", "pandas", "statsmodels", "SciPy", "d3.js", "matplotlib", "Jupyter"],
    links=[("View code on GitHub", GH + "olist-ecommerce-analytics"), ("Read the recommendations report", GH + "olist-ecommerce-analytics/blob/main/reports/recommendations.md"), ("Open the live dashboard", "olist-dashboard.html")],
    embed="olist-dashboard.html",
  ),
  dict(
    slug="reconciliation-engine", title="Transaction Reconciliation Engine", kicker="Finance · Reconciliation · SQL engine",
    date="Nov 2026", role="Solo project · end to end", cover="assets/projects/recon.jpg",
    summary="A three-way month-end reconciliation (ERP ledger ↔ payment gateway ↔ bank) in DuckDB SQL that explains every rupee of a ₹15.41 L gap, validates itself against ground truth and tells finance what each exception is worth.",
    kpis=[("₹0.00", "unexplained in a ₹15.41 L gap"), ("98.05%", "of 23,976 keys auto-matched"), ("100% / 99.90%", "precision / recall vs ground truth"), ("₹6.71 L", "cash to recover this close")],
    problem="A mid-size Indian D2C retailer takes nearly all its revenue through a payment gateway. Every month end, finance has to prove that each sale was paid, that the gateway paid what it owed after its contracted fees, refunds and chargebacks, and that the money reached the bank. It was done by hand in Excel over ~25,000 rows, took three to four days and still ended with an unexplained difference that got written off.",
    data="Four reproducible exports from a seeded generator with documented assumptions: an ERP ledger (24,261 rows, IST, three date formats, text amounts), a gateway transaction report (24,298 rows, UTC, amounts in paise, messy order refs), 32 daily payouts and the October bank statement. Twelve kinds of real reconciliation problems are injected and labelled, so the engine can be scored; the engine never reads the labels.",
    approach=[
      ("Logged cleaning pipeline", "18 rules, each logging the rows it touched; removed rows go to a quarantine table with a reason; 19 validation checks (unique keys, GST = 18% of fee, payout arithmetic, bank balance recomputes) must pass."),
      ("EDA", "A plain order-id join gets 97.7%. The rest splits into an IST/UTC cut-off artefact (112 rows), one-directional checkout discounts, fees above contract, unbooked refunds and a held payout."),
      ("SQL engine in DuckDB", "A 9-rule cascade with FULL OUTER JOIN and ordered CASE, a per-transaction fee audit with LAG() to find rate changes, many-to-one payout rebuilds, a 619-item exception register with owners, and a cash bridge from ERP sales to bank credits."),
      ("Validation against ground truth", "Precision and recall per exception type with Wilson intervals, error analysis that found and fixed two engine bugs, rule-sensitivity sweeps, and the frozen rules rerun on 20 newly generated months."),
      ("Dashboard", "Four Power BI-style pages on six SQL marts, published only after 7 tie-out checks against the engine pass."),
      ("₹ impact and recommendations", "Cash to recover, revenue misstatement tested against materiality, and annual cost at current rates with bootstrap intervals over 20 months; 8 ranked actions with owners."),
    ],
    findings=[
      "The ₹15.41 L gap between ERP net sales and bank credits is explained line by line to ₹0.00: fees, timing, a held payout, and real breaks.",
      "The gateway raised the wallet fee from 2.00% to 2.25% on 15 Oct with no contract change. October's wallet overcharge is ₹3,445, but at the new rate it is ₹75k a year including GST, about 22× as much.",
      "Closing without the engine would overstate October revenue by ₹2.29 L (1.04% of sales), twice a 0.5% materiality threshold, and it is material in all 20 test months.",
      "Nearly half the breaks (227 of 485) were over 14 days old at close. Running the same engine daily would cut value-weighted exposure by 91.7%.",
    ],
    table=("What the exceptions are worth (October)", ["Section", "Line", "₹"],
      [["Recover now", "Settlement held by the gateway (19 Oct)", "₹6,41,741.68"], ["Recover now", "Fee overcharge claim", "₹3,953.16"],
       ["Books wrong if closed now", "Net revenue overstatement", "₹2,28,750.50 (1.04%)"], ["Recurring cost", "Fee overcharge at current rates, incl. GST", "₹81,299 / year"],
       ["Revenue at risk (not a cost)", "Receipts with no captured payment", "₹1,61,250 / month"]]),
    images=[("assets/cases/recon/07_cash_bridge.webp", "Cash bridge: ERP net sales to bank credits, ₹0.00 unexplained"),
            ("assets/cases/recon/15_impact_overview.webp", "What the exceptions are worth: cash to recover, revenue misstatement, recurring cost"),
            ("assets/cases/recon/08_scorecard.webp", "Engine scored against ground truth, per exception type"),
            ("assets/cases/recon/12_dashboard_exceptions.webp", "Exceptions page: owner work queue with slicers and export")],
    insight="A clean bridge doesn't prove the classification is right, so the engine was scored against labelled ground truth: 0 false positives and 2,073 of 2,075 in-scope problems caught. Scoring found two real bugs (31 Oct refunds and a 31 Oct/1 Nov booking) that a ₹0.00 bridge had hidden. For the controller, the result is a short, owned work list: recover the held ₹6.42 L payout, post receipts from the payment-capture event, and get the wallet rate back to contract.",
    limits=["The data is synthetic, built to look like real exports with documented assumptions; the SQL runs unchanged on real files.", "Annual figures assume flat volume and no fixes, and the 20-month ranges only measure noise at fixed error rates.", "Receipts with no payment are revenue at risk; the dispatch log is needed to confirm the actual loss."],
    tools=["SQL (DuckDB)", "Python", "pandas", "SciPy", "Plotly", "matplotlib", "Jupyter"],
    links=[("View code on GitHub", GH + "transaction-reconciliation-engine"), ("Read the recommendations report", GH + "transaction-reconciliation-engine/blob/main/reports/recommendations.md"), ("Open the live dashboard", "recon-dashboard.html")],
    embed="recon-dashboard.html",
  ),
  dict(
    slug="product-funnel", title="Product Funnel & Conversion Optimization", kicker="E-commerce · Funnel analytics · A/B testing",
    date="Nov 2026", role="Solo project · end to end", cover="assets/projects/funnel.jpg",
    summary="Where is an e-commerce brand losing customers, why, and what should it fix first? I took 80,000 sessions of messy clickstream data from raw export to a costed, tested recommendation.",
    kpis=[("+17%", "conversion from one-page checkout"), ("p ≈ 0.001", "A/B test significance"), ("~₹26 L/yr", "biggest single fix"), ("285k", "events cleaned")],
    problem="ShopNest, a fictional Indian D2C brand, gets about 80,000 sessions a quarter but only 3.4% become orders. Two-thirds of traffic is mobile, and the product team had just launched a one-page checkout experiment. Leadership wanted to know which step loses the most customers, which segments under-perform, whether the new checkout works, and what each fix is worth in rupees.",
    data="A reproducible synthetic clickstream (sessions, events, orders) with the problems real exports have: bot traffic, duplicate events, mixed timestamp formats and test orders. A cleaning pipeline handles each one and validates that every session's funnel steps happen in order.",
    approach=[
      ("Data quality first", "Bot detection, de-duplication, timestamp parsing and funnel-order validation, so every later number is trustworthy."),
      ("Exploratory analysis", "Funnel by device, channel, city tier, page speed and visitor type, plus timing and payment behaviour."),
      ("SQL deep-dive", "Seven DuckDB queries (CTEs, UNPIVOT, window functions, QUALIFY, QUANTILE_CONT) rank each segment's weakest step and size every lever in ₹."),
      ("A/B test, done properly", "Sample-ratio and balance checks, primary metric with confidence interval, mechanism and guardrail metrics, Bonferroni correction, regression adjustment and power."),
      ("Dashboard", "An interactive Plotly dashboard with KPIs, a segment-filterable funnel, A/B lift and opportunity sizing."),
    ],
    findings=[
      "Mobile converts 41% worse than desktop (2.84% vs 4.80%), and the gap opens after the cart.",
      "Pages slower than 3 seconds roughly halve conversion, on mobile and desktop alike.",
      "1 in 5 card payments fails (80% success vs 90% for UPI).",
      "Paid social is the second-largest channel but the weakest: 2.0% conversion, ₹31 revenue per session vs ₹69 for paid search.",
    ],
    table=("What each fix is worth (closing half the gap to a realistic benchmark)", ["Priority", "Lever", "Est. extra revenue"],
      [["1", "Mobile checkout UX", "~₹26 L / year"], ["2", "Page speed under 3s", "~₹11 L / year"], ["3", "Paid social landing pages", "~₹3 L / year"], ["4", "Card payment success", "~₹2.6 L / year"]]),
    images=[("assets/cases/funnel/01_overall_funnel.webp", "Overall funnel with drop-off at each step"),
            ("assets/cases/funnel/08_segment_heatmap.webp", "Step conversion by segment: where each segment under-performs"),
            ("assets/cases/funnel/10_opportunity_sizing.webp", "Revenue opportunity for each lever"),
            ("assets/cases/funnel/11_ab_test_results.webp", "One-page checkout A/B test results")],
    insight="Conversion rose from about 2.4% to 4.0% over the quarter, but returning visitors rose from 23% to 79% of traffic at the same time. A before/after comparison would have wrongly credited the new checkout, so the decision rests on the randomised A/B test: 3.55% → 4.16% (+0.61 pp, 95% CI +0.25 to +0.98 pp). Recommendation: roll out to mobile now and to desktop with a small holdout, then fix page speed (~₹11 L/yr, to be confirmed by a test).",
    limits=["The data is synthetic, built to mirror real e-commerce patterns; the method transfers directly to a real export.", "Opportunities overlap (slow pages are mostly mobile), so the ₹ figures are not additive."],
    tools=["SQL (DuckDB)", "Python", "pandas", "statsmodels", "Plotly", "Jupyter"],
    links=[("View code on GitHub", GH + "product-funnel-conversion-analytics"), ("Read the recommendations report", GH + "product-funnel-conversion-analytics/blob/main/reports/recommendations.md"), ("Open the live dashboard", "funnel-dashboard.html")],
    embed="funnel-dashboard.html",
  ),
  dict(
    slug="bankruptcy-risk", title="Bankruptcy Risk Prediction", kicker="Credit risk · Classification · Streamlit",
    date="", role="End-to-end project", cover="assets/projects/bankruptcy.jpg",
    summary="An explainable early-warning model that ranks companies by bankruptcy risk from six qualitative ratings, built for credit teams who need to focus their due diligence.",
    kpis=[("0.996", "cross-validated score"), ("147", "duplicate rows caught"), ("5", "models compared and tuned"), ("−0.90", "competitiveness correlation")],
    problem="Lending to a company that later goes bankrupt is expensive; refusing a healthy one loses business. A credit team needs a quick, explainable way to rank applicants by risk.",
    data="250 companies with six ratings (industrial, management and operating risk, financial flexibility, credibility, competitiveness) on a low/medium/high scale, and a bankruptcy label.",
    approach=[
      ("Caught a data-quality trap", "Only 103 of the 250 rows were unique. Training on duplicates would leak identical rows into train and test and inflate the scores, so they were removed before splitting."),
      ("Handled imbalance correctly", "SMOTE applied to the training set only, after a stratified 80/20 split."),
      ("Compared five models", "Logistic Regression, Decision Tree, Random Forest, Gradient Boosting and SVM, with ROC and learning curves."),
      ("Tuned and deployed", "GridSearchCV / RandomizedSearchCV pipelines, then a Streamlit app where users set the ratings and get a probability."),
    ],
    findings=["Competitiveness (r = −0.90), credibility (−0.76) and financial flexibility (−0.75) almost completely separate the classes.", "The 'risk' ratings matter much less (r between +0.23 and +0.37).", "A simple Logistic Regression is as accurate as the complex models and fully explainable, so it's the recommended model."],
    table=("Model results", ["Model", "Test accuracy (21 companies)", "CV score (tuned)"],
      [["Logistic Regression", "1.00", "0.996"], ["Random Forest", "1.00", "1.000"], ["SVM", "1.00", "1.000"], ["Decision Tree", "0.95", "–"]]),
    images=[], insight="Near-perfect scores on 21 test companies would not hold on messy real-world credit data. The cross-validated scores and the feature analysis are the reliable part, and the explainable model is the one I'd put in front of a credit committee.",
    limits=["Small, very cleanly separable dataset.", "Next: validate on a larger, real credit dataset with financial ratios."],
    tools=["Python", "scikit-learn", "imbalanced-learn", "pandas", "Streamlit"],
    links=[("View code on GitHub", GH + "Bankruptcy-Prevention-Project"), ("Watch the demo", "https://youtu.be/jHw8JbTdTC4")], embed=None,
  ),
  dict(
    slug="review-sentiment", title="Customer Review Sentiment Analysis", kicker="NLP · Web scraping · Classification",
    date="", role="End-to-end project", cover="assets/projects/nlp.jpg",
    summary="An NLP pipeline that scrapes product reviews, cleans the text and classifies sentiment, so negative feedback surfaces automatically instead of being buried in thousands of reviews.",
    kpis=[("96%", "accuracy"), ("0.92", "macro F1"), ("1,468", "unique reviews"), ("7", "models compared")],
    problem="Product and marketing teams receive thousands of reviews and can't read them all. They need to know which products get negative feedback, quickly enough to act.",
    data="2,318 scraped e-commerce reviews across five categories, reduced to 1,468 unique reviews after removing duplicates and empty text.",
    approach=[
      ("Scraping", "requests + BeautifulSoup across shoes, skincare, gadgets and fitness categories."),
      ("Text cleaning", "Lower-casing, punctuation and stop-word removal, tokenisation and lemmatisation with NLTK."),
      ("Labelling", "No human labels existed, so sentiment was labelled with VADER and cross-checked with TextBlob."),
      ("Modelling", "TF-IDF features, SMOTE on training data only; Logistic Regression, Naive Bayes, trees, boosting, LSTM and GRU compared."),
      ("Deployment", "A Streamlit app that classifies any review a user types."),
    ],
    findings=["Negative reviews are only 17% of the data, so a model that always says 'positive' already scores 83%. I judged models on negative-class F1 instead.", "TF-IDF + Logistic Regression beat the deep-learning models; at ~1.5k reviews the LSTM/GRU never learned beyond the majority class."],
    table=("Results (test set: 213 reviews)", ["Model", "Accuracy", "Negative-class F1", "Macro F1"],
      [["Logistic Regression (TF-IDF)", "0.96", "0.87", "0.92"], ["Random Forest", "0.95", "0.86", "0.92"], ["Naive Bayes", "0.94", "0.84", "0.90"], ["Decision Tree", "0.90", "0.76", "0.85"]]),
    images=[], insight="At this data size, the simple, explainable model is the right choice, and the right metric is the one that measures what the business needs to catch: negative reviews.",
    limits=["Labels come from VADER, so the models partly learn to reproduce it; hand-labelling a few hundred reviews would give true ground truth.", "Next: aspect-based sentiment (delivery, quality, price) and a fine-tuned transformer."],
    tools=["Python", "NLTK", "VADER", "scikit-learn", "TensorFlow/Keras", "BeautifulSoup", "Streamlit"],
    links=[("View code on GitHub", GH + "NLP-Sentiment-Classification-Analysis"), ("Watch the demo", "https://youtu.be/ChRp_Pf63jE")], embed=None,
  ),
  dict(
    slug="solar-power", title="Solar Power Generation Prediction", kicker="Regression · Energy · Streamlit",
    date="", role="End-to-end project", cover="assets/projects/solar.jpg",
    summary="Predicting a solar installation's power output from weather conditions, so a grid operator can plan supply and storage ahead of time.",
    kpis=[("0.905", "R² on test set"), ("0.855", "5-fold CV R²"), ("8", "models compared"), ("243", "tuning configs searched")],
    problem="Solar output swings with sun angle, cloud cover and humidity. Under-forecasting means paying for unneeded backup power; over-forecasting means buying expensive power at short notice.",
    data="2,920 three-hour periods with nine weather features (distance to solar noon, temperature, wind, sky cover, visibility, humidity, pressure) and the power generated.",
    approach=[("Cleaning and EDA", "Missing values and outliers treated; distance to solar noon (r = −0.75) and humidity (r = −0.52) have the strongest relationships."),
              ("Model comparison", "Eight regressors on a 70/30 split."), ("Tuning", "GridSearchCV over 243 Gradient Boosting configurations with 5-fold CV."),
              ("Deployment", "A Streamlit app that takes weather inputs and returns predicted output.")],
    findings=["Tuned Gradient Boosting explains about 90% of the variance on unseen data (RMSE ≈ 3,054 J).", "Cross-validated R² of 0.855 is the more honest estimate; one fold scores 0.77, so performance varies with the weather pattern."],
    table=None, images=[], insight="I report the cross-validated score alongside the single test split, because one lucky split can overstate how a model will perform in production.",
    limits=["A time-based split would better reflect real forecasting than a random split.", "Next: use weather-forecast inputs for a true day-ahead forecast and compare against a persistence baseline."],
    tools=["Python", "scikit-learn", "pandas", "Seaborn", "Streamlit"],
    links=[("View code on GitHub", GH + "Solar-Power-Prediction"), ("Watch the demo", "https://youtu.be/sFNEGxjOMiI")], embed=None,
  ),
  dict(
    slug="apple-forecasting", title="Apple (AAPL) Stock Price Forecasting", kicker="Time series · Forecasting · Streamlit",
    date="", role="End-to-end project", cover="assets/projects/apple.jpg",
    summary="A 30-day forecast of Apple's closing price from eight years of daily data, comparing five time-series approaches and being honest about which comparison is fair.",
    kpis=[("5", "approaches compared"), ("2,011", "trading days"), ("≈ $6", "LSTM 1-day RMSE"), ("30-day", "forecast in the app")],
    problem="Investment and treasury teams want a view of where a stock is heading over the next month, and how much to trust that view.",
    data="2,011 trading days of AAPL prices, January 2012 to December 2019; the closing price is the target.",
    approach=[("EDA", "Trend, moving averages, returns, volatility and seasonality."), ("Statistical models", "ARIMA (ADF test, differencing, auto_arima), SARIMA and Holt-Winters (multiplicative trend and season)."),
              ("Prophet and LSTM", "Prophet with trend and seasonality; a 2-layer LSTM on 60-day windows."), ("Evaluation", "Time-ordered 80/20 split, never shuffled."), ("Deployment", "Streamlit app with interactive Plotly forecasts.")],
    findings=["The LSTM's RMSE of about $6 is for one-day-ahead prediction using real prices up to yesterday, a much easier task than forecasting a whole period at once.", "Holt-Winters improved with a multiplicative trend and season, consistent with a price whose swings grow as it rises."],
    table=None, images=[], insight="A fair model comparison needs the same forecast horizon for every model. That rolling 30-day comparison against a naive baseline is the next step, and it's the kind of check I apply before trusting any forecast.",
    limits=["Forecast returns rather than prices, with prediction intervals.", "Add external drivers such as market index and earnings dates."],
    tools=["Python", "statsmodels", "pmdarima", "Prophet", "TensorFlow/Keras", "Plotly", "Streamlit"],
    links=[("View code on GitHub", GH + "Apple-Stock-Forecasting"), ("Watch the demo", "https://www.youtube.com/watch?v=r2wZKC7ocJk")], embed=None,
  ),
]

e = html.escape
def link(text, href):
    ext = href.startswith("http")
    return f'<a class="btn {"btn--primary" if "GitHub" in text else "btn--glass"}" href="{e(href)}"{" target=\"_blank\" rel=\"noopener\"" if ext else ""}>{e(text)}{" ↗" if ext else ""}</a>'

def page(c, prev, nxt):
    kp = "".join(f'<li class="glass"><b>{e(a)}</b><span>{e(b)}</span></li>' for a, b in c["kpis"])
    ap = "".join(f'<li><h3>{e(t)}</h3><p>{e(d)}</p></li>' for t, d in c["approach"])
    fi = "".join(f"<li>{e(f)}</li>" for f in c["findings"])
    tb = ""
    if c["table"]:
        cap, head, rows = c["table"]
        tb = f'<div class="case-table glass"><table><caption>{e(cap)}</caption><thead><tr>{"".join(f"<th>{e(h)}</th>" for h in head)}</tr></thead><tbody>{"".join("<tr>" + "".join(f"<td>{e(x)}</td>" for x in r) + "</tr>" for r in rows)}</tbody></table></div>'
    im = "".join(f'<figure class="glass"><img src="../{e(s)}" alt="{e(a)}" loading="lazy"><figcaption>{e(a)}</figcaption></figure>' for s, a in c["images"])
    em = f'<section class="case-sec"><h2>Live dashboard</h2><div class="case-embed glass"><iframe src="{c["embed"]}" title="Interactive dashboard" loading="lazy"></iframe></div><p class="case-note">Interactive: filter by segment and hover any chart. <a href="{c["embed"]}" target="_blank" rel="noopener">Open full screen ↗</a></p></section>' if c["embed"] else ""
    li = "".join(f"<li>{e(x)}</li>" for x in c["limits"])
    tl = "".join(f"<li>{e(x)}</li>" for x in c["tools"])
    lk = "".join(link(t, h) for t, h in c["links"])
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{e(c["title"])} · M A Rahman</title>
  <meta name="description" content="{e(c["summary"])}">
  <meta property="og:title" content="{e(c["title"])} · M A Rahman, Data Analyst">
  <meta property="og:description" content="{e(c["summary"])}">
  <meta property="og:image" content="https://rahman17309.github.io/{e(c["cover"])}">
  <meta name="theme-color" content="#1b1028">
  <link rel="icon" href="../assets/profile.jpg">
  <link rel="stylesheet" href="../css/style.css?v={V}">
  <link rel="stylesheet" href="../css/case.css?v={V}">
</head>
<body class="case">
  <header class="nav case-nav" id="nav">
    <a class="nav__logo" href="../index.html#top"><img src="../assets/profile.jpg" alt="" width="32" height="32"><span>M A Rahman</span></a>
    <a class="case-back" href="../index.html#work">← All projects</a>
    <a class="btn btn--small btn--primary nav__cta" href="../assets/MA_Rahman_Data_Analyst_Resume.pdf" target="_blank" rel="noopener">Resume</a>
  </header>
  <main class="container case-main">
    <section class="case-hero">
      <p class="eyebrow">{e(c["kicker"])}</p>
      <h1>{e(c["title"])}</h1>
      <p class="case-lead">{e(c["summary"])}</p>
      <p class="case-meta"><span>{e(c["role"])}</span>{f'<span>{e(c["date"])}</span>' if c["date"] else ""}</p>
      <div class="case-links">{lk}</div>
      <ul class="case-kpis">{kp}</ul>
      <img class="case-cover glass" src="../{e(c["cover"])}" alt="" width="1200" height="750">
    </section>
    <section class="case-sec"><h2>The problem</h2><p>{e(c["problem"])}</p></section>
    <section class="case-sec"><h2>The data</h2><p>{e(c["data"])}</p></section>
    <section class="case-sec"><h2>Approach</h2><ol class="case-steps">{ap}</ol></section>
    <section class="case-sec"><h2>What I found</h2><ul class="case-list">{fi}</ul>{tb}</section>
    {f'<section class="case-sec"><h2>Charts</h2><div class="case-figs">{im}</div></section>' if im else ""}
    {em}
    <section class="case-sec case-insight glass"><h2>The key insight</h2><p>{e(c["insight"])}</p></section>
    <section class="case-sec"><h2>Limitations &amp; next steps</h2><ul class="case-list">{li}</ul></section>
    <section class="case-sec"><h2>Tools</h2><ul class="tags">{tl}</ul></section>
    <nav class="case-pager" aria-label="More projects">
      <a class="glass" href="{prev["slug"]}.html"><span>← Previous</span>{e(prev["title"])}</a>
      <a class="glass" href="{nxt["slug"]}.html"><span>Next →</span>{e(nxt["title"])}</a>
    </nav>
  </main>
  <footer class="footer container"><p>© 2026 M A Rahman · <a href="mailto:rahmandatascience09@gmail.com">rahmandatascience09@gmail.com</a></p></footer>
  <script data-goatcounter="https://rahman17309.goatcounter.com/count" async src="https://gc.zgo.at/count.js"></script>
</body>
</html>
'''

n = len(CASES)
for i, c in enumerate(CASES):
    (ROOT / "work" / f'{c["slug"]}.html').write_text(page(c, CASES[i - 1], CASES[(i + 1) % n]), encoding="utf-8")
    print("built work/" + c["slug"] + ".html")
