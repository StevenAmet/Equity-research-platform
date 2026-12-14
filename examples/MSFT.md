# Microsoft (MSFT) — worked equity research example

Generated UTC: 2026-12-14T21:22:04.899299+00:00

Research question: Can Microsoft sustain profitability and cash generation while investing in AI and cloud infrastructure? This is a research question, not an established conclusion.

Open the Microsoft preset in the Streamlit dashboard to reproduce the workflow with the latest available provider snapshot. Peers: AAPL, GOOGL, ORCL. [Full walkthrough](../docs/HOW_TO_USE.md).

## Hypothetical teaching example (not Microsoft financial data)

| Metric | Teaching figure | Meaning |
|---|---:|---|
| Revenue growth | 15% | Sales grow from 100 to 115. |
| Operating margin | 42% | Operating profit is 42 per 100 of sales. |
| ROE | 28% | Net income is 28 per 100 of average equity. |
| Cash conversion | 1.25x | Operating cash flow is 125 per 100 of positive accounting profit. |

Illustrative DCF inputs: revenue $100bn, zero net debt, one billion shares, hypothetical price $300, 30% margin, 5% growth, 25% tax, sales-to-capital 2x, 9% WACC, 2.5% terminal growth, five years.

Calculated teaching value per share: $368.41; model-implied upside/downside: 22.80%. This is not a valuation of Microsoft.

| Year | Revenue ($bn) | NOPAT ($bn) | Reinvestment ($bn) | FCFF ($bn) |
|---:|---:|---:|---:|---:|
| 1 | 105.000 | 23.625 | 2.500 | 21.125 |
| 2 | 110.250 | 24.806 | 2.625 | 22.181 |
| 3 | 115.763 | 26.047 | 2.756 | 23.290 |
| 4 | 121.551 | 27.349 | 2.894 | 24.455 |
| 5 | 127.628 | 28.716 | 3.039 | 25.678 |
| 6 | 130.819 | 29.434 | 1.595 | 27.839 |

## Actual provider snapshot

Source: https://finance.yahoo.com/quote/MSFT/financials/
Retrieved: 2026-12-14T21:22:06.704347+00:00; reporting currency: USD; quote currency: USD.

### Annual results and ratios

| Metric | 2022-06-30 | 2023-06-30 | 2024-06-30 | 2025-06-30 | 2026-06-30 |
|---|---:|---:|---:|---:|---:|
| Revenue | N/A | 211,915,000,000.00 | 245,122,000,000.00 | 281,724,000,000.00 | 331,839,000,000.00 |
| Operating profit | N/A | 88,523,000,000.00 | 109,433,000,000.00 | 128,528,000,000.00 | 155,237,000,000.00 |
| Net income | N/A | 72,361,000,000.00 | 88,136,000,000.00 | 101,832,000,000.00 | 133,749,000,000.00 |
| Operating cash flow | N/A | 87,582,000,000.00 | 118,548,000,000.00 | 136,162,000,000.00 | 182,935,000,000.00 |
| Capital expenditure | N/A | 28,107,000,000.00 | 44,477,000,000.00 | 64,551,000,000.00 | 115,948,000,000.00 |
| Free cash flow | N/A | 59,475,000,000.00 | 74,071,000,000.00 | 71,611,000,000.00 | 66,987,000,000.00 |
| Revenue growth | N/A | N/A | 15.67% | 14.93% | 17.79% |
| Operating margin | N/A | 41.77% | 44.64% | 45.62% | 46.78% |
| ROE | N/A | N/A | 37.13% | 33.28% | 34.04% |
| Cash conversion | N/A | 1.21x | 1.35x | 1.34x | 1.37x |
| FCF margin | N/A | 28.07% | 30.22% | 25.42% | 20.19% |
| Net debt | N/A | -51,291,000,000.00 | -8,404,000,000.00 | -33,967,000,000.00 | -19,825,000,000.00 |

Monetary amounts in reporting currency units, not millions. Free cash flow is operating cash flow less absolute capex.

### Interpretation

- Revenue growth: 17.79%. Prior year: 14.93%. Year-on-year change in annual sales. Positive growth may reflect volume, pricing, FX or acquisitions; statements alone cannot isolate causes.
- Gross margin: 67.94%. Prior year: 68.82%. Gross profit / revenue. 40% means 40 cents of gross profit per unit of revenue before other operating expenses. Compare within the same industry.
- Operating margin: 46.78%. Prior year: 45.62%. Operating profit / revenue. 20% means 20 cents of operating profit per unit of revenue. Capital intensity and accounting policies matter.
- Net margin: 40.31%. Prior year: 36.15%. Net income / revenue. 10% means 10 cents remain after operating expenses, financing and tax. One-off gains can distort it.
- FCF margin: 20.19%. Prior year: 25.42%. Operating cash flow less absolute capital expenditure, divided by revenue. This cash-flow proxy is not unlevered FCFF or a guaranteed distributable amount.
- ROE: 34.04%. Prior year: 33.28%. Net income / average beginning and ending common equity. High ROE can reflect leverage or a small equity base.
- Cash conversion: 1.37x. Prior year: 1.34x. Operating cash flow / net income; above 1 means cash flow exceeds accounting earnings for that year, not automatically higher quality. Negative income is not meaningful.
- Debt / equity: 0.13x. Prior year: 0.18x. Total debt / ending equity. 1.0x means one unit of debt per unit of equity. Sector context is essential.
- Current ratio: 1.23x. Prior year: 1.35x. Current assets / current liabilities. Below 1 may indicate liquidity pressure, but working-capital business models differ.
- Interest coverage: 50.88x. Prior year: 53.89x. Operating profit / positive interest expense. 2x means operating profit covers reported interest twice. Not appropriate for banks.
- Evidence boundary: figures do not establish management quality, catalysts or causation; consult filings before drawing a thesis.

### Peer comparison

| Ticker | Fiscal year end | P/E (TTM) | Forward P/E | P/B | Operating margin | ROE |
|---|---|---:|---:|---:|---:|---:|
| MSFT | 2026-06-30 | 22.35x | 17.69x | 6.76x | 46.78% | 34.04% |
| AAPL | 2026-09-30 | 37.05x | 31.46x | 43.13x | 33.01% | 142.26% |
| GOOGL | 2025-12-31 | 13.92x | 17.30x | 4.97x | 32.03% | 35.70% |
| ORCL | 2026-05-31 | 15.45x | 8.93x | 4.82x | 33.32% | 54.28% |

Multiples are provider fields, not independent analyst estimates. Peer business models and fiscal dates differ.

### Illustrative valuation using retrieved Microsoft inputs

Revenue 331,839,000,000; net debt -19,825,000,000; shares 7,426,194,552; compatible quote 428.19. Default growth 5%, operating margin 46.78%, tax 25%, sales-to-capital 2x, WACC 9%, terminal growth 2.5%. Assumptions, not forecasts.

| Scenario | Growth | WACC | DCF/share | Model upside/downside |
|---|---:|---:|---:|---:|
| Bear | 2.0% | 11.0% | 181.79 | -57.54% |
| Base | 5.0% | 9.0% | 266.03 | -37.87% |
| Bull | 8.0% | 7.0% | 435.88 | 1.80% |

### Data-quality audit

- Company and valuation metadata: Retrieved
- income: Retrieved
- balance: Retrieved
- cashflow: Retrieved
- Price history: Retrieved
- Peer MSFT: Retrieved
- Peer AAPL: Retrieved
- Peer GOOGL: Retrieved
- Peer ORCL: Retrieved

## Research next steps

Verify segment revenue, cloud profitability, AI-related capex and commitments, working capital and management commentary in [Microsoft investor relations](https://www.microsoft.com/en-us/Investor/). The engine does not establish AI-specific returns or future growth from annual ratios alone. Review original filings and valuation sensitivity. This is educational research, not a buy/sell recommendation.

Reproduce: python generate_msft.py.
