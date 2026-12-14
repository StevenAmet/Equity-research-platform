# AI Equity Research Analyst | Investment Research Platform

**Author: Steven Amet**

An institutional-style Streamlit research agent that retrieves public company information, analyses annual statements, calculates financial ratios, evaluates scenario-based valuations, compares peers and produces an auditable Excel report. It is an educational research tool, not an investment recommendation or trading system.

## Live dashboard

**Live dashboard:** [https://equity-research-platform-sa.streamlit.app/](https://equity-research-platform-sa.streamlit.app/)

## Compact report layout

The shared report stylesheet uses 13px body text, 26px titles, 20px section headings, 16px subheadings, 24px metric values and compact spacing. The institutional dark theme remains the default. Browser Print / Save as PDF uses a light A4 print stylesheet for the current visible content; interactive data grids, charts, collapsed sections and inactive tabs are subject to browser rendering limits. This is a visual-only update; financial models and assumptions are unchanged.

## How to use the platform

Click **How to use me** at the top of the dashboard to open the full learning guide. It explains each tab, the worked Microsoft example, the DCF assumptions, peer analysis, sector-specific examples and how to interpret the exported report.

- [Complete user guide](docs/HOW_TO_USE.md)
- [Microsoft (MSFT): worked research example and calculated financial snapshot](examples/MSFT.md)

### Microsoft example

Choose **Microsoft | AI investment & cash generation** to automatically run Microsoft with Apple, Alphabet and Oracle as illustrative peers. The research question is whether growth and cash generation can sustain investment in AI and cloud infrastructure. Start with revenue growth, operating margin, ROE, operating cash flow and capex; then review valuation sensitivity and peer differences. For example, a hypothetical operating margin of 42% means $42 of operating profit per $100 of revenue, and cash conversion of 1.25x means operating cash flow exceeds positive net income by 25%. These teaching figures are not Microsoft's verified financial results. The separate report is generated using the same research engine and actual provider data when available.

## Agent workflow

1. Select a company by ticker/name or choose a preset.
2. Retrieve company metadata, income statement, balance sheet, cash-flow statement and historical prices.
3. Align fiscal years and calculate profitability, growth, leverage, liquidity and cash-generation metrics.
4. Compare selected peers using provider-supplied valuation multiples and calculated annual ratios.
5. Calculate an illustrative FCFF DCF if the necessary inputs are available and the sector is appropriate.
6. Generate deterministic evidence-based research notes, expose missing data and export the underlying calculations and assumptions.

The hosted application uses deterministic Python rather than a paid language model. Optional locally hosted Ollama provides a generative narrative layer, but never changes calculated financial results. This is not a self-learning agent or autonomous investment manager.

## One-click examples

| Company | Research focus | Selected peers |
|---|---|---|
| Microsoft (MSFT) | AI investment and cash generation | Apple, Alphabet, Oracle |
| Uniphar (UPR.IR) | Growth, acquisitions and leverage | User-selected |
| AIB (AIBG.IR) | Bank profitability and valuation | Bank of Ireland, Barclays, Lloyds |
| Glenveagh (GVR.IR) | Housing development margins | User-selected |
| Origin Enterprises (OIZ.IR) | Cyclical earnings and cash generation | User-selected |

These are research starting points, not established conclusions or verified current financial results. No example figures have been fabricated. The banking preset focuses on P/B, ROE and profitability; CET1, NIM, loan losses and other regulatory metrics must be obtained from published disclosures.

## Features

- Institutional dark interface, searchable company names/tickers and extra Yahoo listings.
- Annual financial statements, historical charts, ratio definitions and interpretation notes.
- FCFF valuation with bear/base/bull scenarios and WACC/terminal-growth sensitivity. User assumptions are illustrative, not forecasts.
- Peer comparisons with fiscal year and source information. Multiples are provider-supplied; forward P/E uses estimates.
- Financial-sector safeguards, currency checks (including GBp-to-GBP conversion), missing-data warnings, source links and audit trail.
- Excel download: annual statements, calculated ratios, valuation, assumptions, peers, metric guide and provenance.
- Automated financial calculation and UI tests.

## Data and valuation methodology

Yahoo Finance is accessed through [yfinance](https://ranaroussi.github.io/yfinance/reference/api/yfinance.Ticker.html). Data may be delayed, incomplete, revised or rate-limited; free hosting and provider access are subject to limits and data-use terms. No financial statements are invented when a request fails. Verify material information against original issuer filings. The data returned is a current snapshot, not point-in-time historical data suitable for investment backtests.

- Fiscal-year ratios use aligned annual statement values; ROE uses average prior/current equity. Missing values are N/A, not zero. Cash flow proxy is operating cash flow less absolute capex, not unlevered FCFF.
- FCFF = revenue × operating margin × (1 − tax rate) − incremental revenue / sales-to-capital ratio (non-negative reinvestment). Five forecast years, with terminal-year growth reinvestment, WACC discounting and Gordon growth terminal value. Equity value is enterprise value less reported net debt; per-share value uses provider shares outstanding. This simplified model omits detailed working capital, stock compensation, leases, minority interests and other claims. Annual financials and current shares/quotes may be asynchronous. DCF is disabled for financial institutions and missing or incompatible input currencies.
- Ratio and valuation comparisons need industry context; growth alone does not demonstrate organic growth, and margin alone does not establish a competitive advantage. No independent news, management quality, catalysts or investment ratings are inferred from financial statements.

## Run locally

Python 3.11 or 3.12 recommended.

```bash
pip install -r requirements.txt
streamlit run app.py
```

### Optional local generative AI

Install Ollama on your own computer, choose a locally runnable model (e.g. `qwen2.5:7b`), download it using `ollama pull qwen2.5:7b` and start Ollama. On Linux/macOS, launch `ENABLE_LOCAL_OLLAMA=1 streamlit run app.py`; on PowerShell, set `$env:ENABLE_LOCAL_OLLAMA='1'` before launching. The app contacts only `127.0.0.1:11434`, never a hosted model API. Local hardware, internet downloads and electricity are your responsibility. AI prose may contain errors and must be checked against calculations. The default Streamlit Cloud deployment leaves local AI disabled, with all deterministic functions available.

### Deploy free on Streamlit Community Cloud

1. Open https://share.streamlit.io/ and create an app from `StevenAmet/Equity-research-platform`, branch `main`, entry point `app.py`.
2. Choose Python 3.12 and leave Secrets blank. Do not enable local Ollama on the hosted app.
3. Set a custom subdomain if available and update this README with its verified URL.

## Tests

```bash
pip install pytest
python -m pytest -q
```

## Project structure

```text
app.py                       Streamlit interface
engine.py                    Financial ratios, DCF and interpretation
market_data.py               Data retrieval, search and presets
agent.py                     Research workflow and optional local narrative
requirements.txt             Python dependencies
.streamlit/config.toml       Institutional dark theme
.github/workflows/tests.yml  Automated tests
tests/                       Unit and application smoke tests
docs/HOW_TO_USE.md           Shared in-app and GitHub learning guide
examples/MSFT.md             Microsoft worked example and historical snapshot
generate_msft.py             Reproducible example report generator
```
