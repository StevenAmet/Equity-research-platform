# How to use me — AI Equity Research Analyst

This guide takes you from a company selection to a documented research thesis. The platform is an educational research assistant: it retrieves public data, calculates financial metrics, explains their meaning, compares peers and builds an assumption-driven valuation. It does not independently read annual reports or issue investment recommendations.

## 1. Start with Microsoft (MSFT)

On the main dashboard, click **Microsoft | AI investment & cash generation**. The company and three illustrative peers (Apple, Alphabet and Oracle) populate automatically and the research workflow runs. Alternatively, select a company by ticker or name in the sidebar, choose up to four peers and click **Run equity research**. Use **Search global listings / add ticker** for securities outside the built-in list.

Allow the data request to complete. Confirm the ticker, reporting currency, quote currency, retrieval timestamp and latest fiscal year before interpreting anything. Expand provider warnings if data is incomplete. N/A means missing or not meaningful, not zero.

**Research question:** Can Microsoft sustain its profitability and cash generation while investing in AI infrastructure and cloud capacity?

## 2. Executive summary — understand the numbers

The executive summary shows market price, annual revenue growth, operating margin, ROE, financial trends and the agent's calculated interpretation. Look at several years rather than just the latest figure.

The following numbers are **hypothetical teaching figures**, not Microsoft's actual results. The live example and generated GitHub report provide the available provider data.

| Metric | Illustrative result | Interpretation |
|---|---:|---|
| Revenue growth | 15% | Revenue increased from $100 to $115 per $100 of prior-year revenue. Determine whether growth came from volumes, pricing, FX or acquisitions using filings. |
| Operating margin | 42% | $42 of operating profit for each $100 of revenue, before financing and tax. Compare with prior years and relevant peers. |
| Return on equity (ROE) | 28% | $28 of annual net income for every $100 of average shareholder equity. High ROE can reflect leverage or buybacks as well as profitability. |
| Cash conversion | 1.25x | $125 of operating cash flow for each $100 of positive accounting profit. Review working capital and non-cash expenses. |
| Free cash flow margin | 20% | $20 of operating cash flow less capex per $100 of sales. This proxy is not unlevered FCFF or distributable cash. |
| P/E | 30x | The price is 30 times trailing earnings per share. Compare growth, risk and business mix rather than interpreting a high multiple alone. |

Hover over the question marks next to the key metrics, and open the detailed metric explanations in **Ratios & learning**. A high ratio is not automatically favourable: compare it with history, business economics and accounting policies.

## 3. Financial statements — trace the evidence

- **Income statement:** revenue, gross profit, operating profit and net income. Check whether operating profit is growing faster or slower than revenue.
- **Balance sheet:** assets, equity, debt and cash. Examine funding and financial resilience.
- **Cash-flow statement:** cash from operations and capital expenditure. For Microsoft, compare the direction of operating cash flow, capex and free cash flow. Rising AI-related capex could reduce near-term free cash flow; identifying the amount attributable to AI requires disclosures, not an inference from total capex.

Values are in original reporting-currency units. Periods are annual fiscal year ends, not necessarily calendar years or trailing twelve months. Financial statement rows may be unavailable from the provider. Compare the raw tables against original company reports.

## 4. Ratios & learning — turn figures into conclusions

Open a ratio's explanation and examine the latest and previous years. Consider profitability (gross, operating and net margins), growth, return on equity, cash conversion, debt/equity, net debt and interest coverage where appropriate. ROE uses average beginning and ending equity. A cash-flow measure may improve because of working-capital timing rather than underlying earnings quality.

For Microsoft, a useful research note would be: “Operating margin is [latest] compared with [previous]; cash-flow proxy is [latest] compared with [previous]. I need the cloud segment results, capex commitments and management discussion to determine whether AI investments are generating an adequate return.” The bracketed items must be populated from actual results, not assumed.

## 5. Valuation — learn the DCF

Open **Valuation** and inspect revenue, net debt, share count and currency-compatible market price before adjusting assumptions. The base case uses the latest available annual operating margin by default (bounded by the control). The other default assumptions are 5% growth, 25% tax, 9% WACC, 2.5% terminal growth and sales-to-capital of 2x. They are illustrative, not analyst forecasts.

| Input | Meaning |
|---|---|
| Revenue growth | Forecast annual change in sales over the next five years. |
| Operating margin | Assumed EBIT as a share of sales. |
| Tax rate | Assumed tax on operating profit. |
| Sales-to-capital | How much extra annual revenue each additional unit of invested capital supports. Higher values imply less reinvestment for the same growth. |
| WACC | Weighted average cost of capital; the rate used to discount operating cash flows for debt and equity capital providers. |
| Terminal growth | Assumed sustainable cash-flow growth after the explicit forecast. Must be below WACC. |

The engine calculates NOPAT (operating profit after tax), subtracts estimated reinvestment, discounts projected FCFF, adds the discounted terminal value, subtracts net debt and divides by shares outstanding.

**Worked teaching example (not Microsoft):** $100bn revenue, 30% margin, 25% tax, 5% growth, sales-to-capital 2x, 9% WACC, 2.5% terminal growth, zero net debt, one billion shares and a hypothetical $300 market price. In year one revenue is $105bn, NOPAT is $23.625bn, reinvestment is $2.5bn and FCFF is $21.125bn. The valuation compounds the subsequent years and adds a terminal value; a small change in WACC or terminal growth can materially change the answer. The engine's complete numerical example is available in the GitHub report.

The bear case lowers revenue growth by 3 percentage points and raises WACC by 2 points. The bull case raises growth by 3 points and lowers WACC by up to 2 points, while keeping it above terminal growth. Margins and other assumptions remain unchanged. The sensitivity table varies WACC and terminal growth independently. Implied upside is model value divided by the observed market price minus one; it is not an expected return, target-price recommendation or guarantee.

## 6. Peer comparison — compare like with like

The Microsoft preset loads Apple, Alphabet and Oracle. These are useful large-cap technology comparisons, not perfectly matched businesses. Examine P/E, forward P/E, P/B, EV/EBITDA, operating margin, ROE and growth. Fiscal dates, growth expectations, capital intensity and segment mix may differ.

Forward P/E is based on provider estimates; P/E and EV/EBITDA are not meaningful when their denominators are non-positive. Dividend yield is based on trailing annual dividends divided by the available quote when both exist. Do not rank companies solely by the cheapest multiple.

## 7. Other one-click examples

| Example | What to focus on | What to verify separately |
|---|---|---|
| Uniphar (UPR.IR) | Revenue growth, operating margins, cash conversion, leverage | Acquisition contributions, integration, organic growth and debt notes |
| AIB (AIBG.IR) | ROE, P/B, profitability; compare Bank of Ireland, Barclays and Lloyds | CET1, net interest margin, cost of risk, asset quality and distributions in original bank disclosures |
| Glenveagh (GVR.IR) | Development margins, cash flow, capital invested and leverage | Land bank, completions, development pipeline, inventory and housing demand |
| Origin Enterprises (OIZ.IR) | Cyclical revenue, margins, cash conversion and leverage | Seasonality, weather, commodity prices and segment/geographic mix |

Bank research does not use a normal industrial-company FCFF DCF or EV/EBITDA. If financial-sector data is incomplete, check the issuer's reporting classification. Sector-specific information not supplied by the data provider must be verified independently.

## 8. Research agent & Excel export

Review the workflow and audit trail, then download the Excel research report. It contains the research notes, annual financials, raw statements, calculated ratios, peers, DCF scenarios/forecast/sensitivity, assumptions, metric guide and provenance. The file records the data retrieval time and missing data; it is an auditable snapshot rather than a live spreadsheet.

Use the output to draft your own investment thesis:

- Business economics and earnings drivers.
- Financial strengths and risks, supported by figures and periods.
- Valuation assumptions, range and sensitivity.
- Comparison with appropriate peers.
- Catalysts and risks that still need evidence.
- What could invalidate the thesis.

## 9. What the agent is — and is not

The hosted agent is deterministic Python: it follows a research workflow and generates explanations based on calculated values. It is not a generative AI model reading reports or independently making investment decisions. Optional local Ollama can summarise the evidence on your own computer, but is disabled in the default hosted application and can produce errors. No paid API keys are required.

Yahoo Finance can return incomplete, stale or revised data. Use original filings for material conclusions. Neither the valuation nor the automated commentary is a recommendation.

## Further resources

- [Microsoft investor relations](https://www.microsoft.com/en-us/Investor/)
- [Microsoft worked example and generated report](https://github.com/StevenAmet/Equity-research-platform/blob/main/examples/MSFT.md)
- [Project README](https://github.com/StevenAmet/Equity-research-platform)
