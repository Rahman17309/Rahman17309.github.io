# Weekly project plan

One end-to-end data analytics project per week (Monday → Sunday), committed daily.
The daily 10:40 IST run reads this file to know what to build. Update the **Status** column as weeks finish.

| Week | Dates (Mon–Sun) | Project | Repo name | Merges from the wider list | Status |
|---|---|---|---|---|---|
| 0 | 20–22 Nov 2026 | Product Funnel & Conversion Optimization | product-funnel-conversion-analytics | Funnel CRO | ✅ Done |
| 1 | 23–29 Nov 2026 | Transaction Reconciliation Engine (bank vs ledger vs payment gateway, matching rules, exception reporting, Power BI-style dashboard) | transaction-reconciliation-engine | Reconciliation | ✅ Done |
| 2 | 30 Nov–6 Dec 2026 | E-commerce Analytics on the Olist public dataset (sales, delivery, reviews, sellers) | olist-ecommerce-analytics | Sales performance | ✅ Done |
| 3 | 7–13 Dec 2026 | Customer Retention: cohorts, RFM segmentation and churn signals | customer-retention-cohort-rfm | Cohort analysis | ✅ Done |
| 4 | 14–20 Dec 2026 | Advanced SQL Case Study (warehouse-style schema, 20+ business questions) | sql-business-case-study | Data warehouse / ETL basics | ✅ Done |
| 5 | 21–27 Dec 2026 | Revenue & Demand Forecasting (baseline vs ETS vs Prophet, backtesting) | revenue-demand-forecasting | Revenue forecasting | In progress |
| 6 | 28 Dec 2026–3 Jan 2027 | Transaction Fraud Monitoring (rules + anomaly detection + network of linked accounts) | fraud-monitoring-analytics | Fraud detection, fraudulent account network | Planned |
| 7 | 4–10 Jan 2027 | Marketing ROI & Attribution (channel ROAS, multi-touch attribution, CAC) | marketing-roi-attribution | Marketing attribution, customer acquisition | Planned |
| 8 | 11–17 Jan 2027 | A/B Testing Framework (reusable Python toolkit + 3 worked experiments) | ab-testing-framework | A/B testing framework | Planned |
| 9 | 18–24 Jan 2027 | Financial Ratios & KPI Pipeline with automated alerts | financial-kpi-pipeline | KPI alerting | Planned |
| 10 | 25–31 Jan 2027 | Executive BI Platform (star schema + executive dashboard) | executive-bi-dashboard | BI executive platform | Planned |
| 11 | 1–7 Feb 2027 | Customer Churn Prediction (explainable model + retention playbook) | customer-churn-prediction | Churn prediction | Planned |
| 12 | 8–14 Feb 2027 | Customer Lifetime Value Modelling (BG/NBD + Gamma-Gamma) | customer-lifetime-value | CLV | Planned |
| 13 | 15–21 Feb 2027 | Real-time Operations Monitoring (streaming simulation + live dashboard) | realtime-ops-monitoring | Real-time monitoring | Planned |
| 14 | 22–28 Feb 2027 | Workforce Efficiency Analytics | workforce-efficiency-analytics | Workforce efficiency | Planned |
| 15 | 1–7 Mar 2027 | Pricing & Discount Elasticity Analysis | pricing-elasticity-analysis | Pricing | Planned |
| 16 | 8–14 Mar 2027 | Inventory & Supply Chain Analytics (ABC/XYZ, safety stock, stock-outs) | inventory-supply-chain-analytics | Inventory / supply chain | Planned |
| 17 | 15–21 Mar 2027 | Customer Journey Analytics (paths, Markov chains, drop-off) | customer-journey-analytics | Customer journey | Planned |

## Daily rhythm
- **Mon:** create repo, problem statement, data dictionary, data generation or download, data-quality pipeline.
- **Tue:** EDA and first findings.
- **Wed:** SQL deep-dive.
- **Thu:** core method (test, model or forecast) with proper validation.
- **Fri:** dashboard, built to this week's row in **Dashboard design** below. Every project gets a new look.
- **Sat:** ₹ impact sizing, recommendations report, case-study page on the portfolio.
- **Sun:** final README, LEARNING.md interview Q&A, fresh-clone check, results post draft.

## Rules
- Commits as **Abdul Rahman <126219061+Rahman17309@users.noreply.github.com>**, with no co-author or session lines.
- Every number in a README, post or page must come from code output in the repo.
- Portfolio: add a build-log entry daily (`js/log-data.js`); on Sunday add a project card and case study (`tools/build_cases.py`).
- LinkedIn: draft daily posts for Rahman's approval; never post without his explicit OK.

## Dashboard design: a new look every week

Rahman's rule (4 Dec 2026): each project's dashboard must look like it was designed for that project, not
generated from a template. The Friday run follows this week's row below and these rules.

**Before building**
- Open the dashboards already published (`work/*-dashboard.html`) and the row for this week. Do not copy CSS,
  layout or chart code from an earlier project; start the page fresh.
- Self-host the fonts (npm `@fontsource/<font>`, inline the woff2 as base64) and the chart library (npm, inline
  the minified file), so the page is one file with no external requests.

**What must change week to week:** layout model, typography (1–2 fonts, never the same pair twice), a palette
taken from the domain, chart library, and one signature interaction that suits the data.

**Avoid (these make a page look machine-made):** grids of identical KPI cards with coloured left borders;
uppercase micro-labels everywhere; "Reading this page" / "Key insights" boxes; library default colours and
fonts; dual axes where a direct label would do; titles like "Overview" or "Dashboard"; em dashes and stock
phrases in the copy. Headlines state the finding. Labels sit on the data rather than in far-away legends.

**Always keep:** every number computed from the marts, tie-out checks before the page is written, works at
390 px wide with no sideways scroll, and a screenshot script that fails on JavaScript errors.

| Week | Project | Design direction | Type | Chart library | Signature interaction | Status |
|---|---|---|---|---|---|---|
| 1 | Reconciliation | Power BI-style tabbed finance report, navy and teal | Segoe UI / system | Plotly | slicers + exception register with CSV export | used |
| 2 | Olist | Editorial "field report": warm paper, serif headlines, green / ochre / terracotta | Fraunces + IBM Plex Sans | d3 | brushable timeline, Brazil tile map and route matrix that cross-filter | used |
| 3 | Customer retention | Lab notebook: off-white, monochrome with one cobalt accent, dense small multiples | IBM Plex Mono + Source Serif 4 | Observable Plot | hover a cohort to highlight it in every chart; click an RFM segment to list its customers | used |
| 4 | SQL case study | Query console: dark IDE-style theme, question list on the left, answer on the right | JetBrains Mono + Manrope | Vega-Lite | pick one of the 24 questions; toggle chart / table / the SQL itself | used |
| 5 | Forecasting | Planning cockpit: deep navy, wide fan chart as the hero | Space Grotesk + Inter Tight | ECharts | scenario sliders and a backtest-window scrubber | used |
| 6 | Fraud monitoring | Investigation board: cool grey, red alerts, case-file cards | Archivo + Archivo Narrow | d3-force | click an account to expand its linked network; triage the alert queue | |
| 7 | Marketing ROI | Agency client deck: bold colour blocks, very large numbers | DM Serif Display + DM Sans | ECharts (Sankey) | budget reallocation sliders with projected ROAS | |
| 8 | A/B testing | Swiss minimal: white, strict grid, black type, one signal colour | Space Grotesk | Chart.js | live sample-size and power calculator; posterior slider | |
| 9 | Financial KPIs | Salmon-paper financial newspaper | Libre Franklin + Libre Caslon Text | Vega-Lite | alert feed timeline; editable alert thresholds | |
| 10 | Executive BI | Print-first board one-pager (A4 landscape), crisp and sparse | Public Sans | Observable Plot | small multiples that open a detail panel | |
| 11 | Churn prediction | SaaS product screen: customer health app | Plus Jakarta Sans | Chart.js | look up a customer and see their risk drivers | |
| 12 | CLV | Investor memo: dark green on cream, distribution-first | Newsreader + Work Sans | Plotly (custom theme) | discount-rate and horizon sliders | |
| 13 | Real-time ops | Ops wallboard: dark, status lights, live stream | Barlow Condensed + Barlow | uPlot + canvas | simulated live feed with pause / replay | |
| 14 | Workforce | People report: soft pastels, rounded type, calendar heatmaps | Nunito + Literata | Vega-Lite | team picker; calendar heatmap drill-down | |
| 15 | Pricing | Pricing lab: interactive demand curve as the hero | Sora + IBM Plex Mono | plain SVG | price slider showing volume, revenue and margin | |
| 16 | Inventory | Warehouse floor: ABC/XYZ 3×3 matrix as the navigation | Rubik + Rubik Mono One (headings only) | ECharts | click a matrix cell; safety-stock sliders | |
| 17 | Customer journey | Transit map: journeys drawn as lines and stations | Overpass + Overpass Mono | d3 (Sankey) | click a step to see the paths through it | |

After building, write "used" in the Status column. If a direction no longer suits the data, pick a new one that
differs from every "used" row and record it here.

