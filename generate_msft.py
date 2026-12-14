"""Generate Microsoft example using the same engine and default assumptions as the app."""
from pathlib import Path
from datetime import datetime,timezone
from dataclasses import replace
import numpy as np
from agent import run
from market_data import fetch,PRESETS
from engine import Assumptions,dcf,fmt,number,quote_scale,financial_sector,GUIDE

OUT=Path('examples/MSFT.md')
def make_report(loader=fetch):
    lines=['# Microsoft (MSFT) — worked equity research example','',
           'Generated UTC: '+datetime.now(timezone.utc).isoformat(),'',
           'Research question: Can Microsoft sustain profitability and cash generation while investing in AI and cloud infrastructure? This is a research question, not an established conclusion.','',
           'Open the Microsoft preset in the Streamlit dashboard to reproduce the workflow with the latest available provider snapshot. Peers: AAPL, GOOGL, ORCL. [Full walkthrough](../docs/HOW_TO_USE.md).','']
    lines+=['## Hypothetical teaching example (not Microsoft financial data)','',
            '| Metric | Teaching figure | Meaning |','|---|---:|---|',
            '| Revenue growth | 15% | Sales grow from 100 to 115. |',
            '| Operating margin | 42% | Operating profit is 42 per 100 of sales. |',
            '| ROE | 28% | Net income is 28 per 100 of average equity. |',
            '| Cash conversion | 1.25x | Operating cash flow is 125 per 100 of positive accounting profit. |','',
            'Illustrative DCF inputs: revenue $100bn, zero net debt, one billion shares, hypothetical price $300, 30% margin, 5% growth, 25% tax, sales-to-capital 2x, 9% WACC, 2.5% terminal growth, five years.']
    v,forecast=dcf(100e9,0,1e9,300,Assumptions(margin=.30))
    lines+=['',f'Calculated teaching value per share: ${v["DCF per share"]:,.2f}; model-implied upside/downside: {v["Implied upside"]:.2%}. This is not a valuation of Microsoft.','',
            '| Year | Revenue ($bn) | NOPAT ($bn) | Reinvestment ($bn) | FCFF ($bn) |','|---:|---:|---:|---:|---:|']
    for _,x in forecast.iterrows():lines.append(f'| {int(x.Year)} | {x.Revenue/1e9:.3f} | {x.NOPAT/1e9:.3f} | {x.Reinvestment/1e9:.3f} | {x.FCFF/1e9:.3f} |')
    lines+=['','## Actual provider snapshot','']
    try:
        symbol,peers=next(iter(PRESETS.values())); r=run(symbol,peers,loader)
        c=r['company']; f=r['financials']; info=c['info']
        lines+=['Source: '+c['source'],f'Retrieved: {c["retrieved"]}; reporting currency: {info.get("financialCurrency","Unknown")}; quote currency: {info.get("currency","Unknown")}.','']
        if f.empty:lines+=['Annual statements unavailable. No fabricated data.','']
        else:
            keys=['Revenue','Operating profit','Net income','Operating cash flow','Capital expenditure','Free cash flow','Revenue growth','Operating margin','ROE','Cash conversion','FCF margin','Net debt']
            lines+=['### Annual results and ratios','', '| Metric | '+' | '.join(str(d.date()) for d in f.index)+' |','|---|'+'---:|'*len(f)]
            for k in keys:lines.append('| '+k+' | '+' | '.join(fmt(k,v) for v in f[k])+' |')
            lines+=['','Monetary amounts in reporting currency units, not millions. Free cash flow is operating cash flow less absolute capex.','', '### Interpretation','']+['- '+n for n in r['notes']]
        lines+=['','### Peer comparison','', '| Ticker | Fiscal year end | P/E (TTM) | Forward P/E | P/B | Operating margin | ROE |','|---|---|---:|---:|---:|---:|---:|']
        for _,x in r['peers'].iterrows():lines.append('| '+str(x.Ticker)+' | '+str(x['Fiscal year end'])+' | '+' | '.join(fmt(k,x[k]) for k in ['P/E (TTM)','Forward P/E','P/B','Operating margin','ROE'])+' |')
        lines+=['','Multiples are provider fields, not independent analyst estimates. Peer business models and fiscal dates differ.','', '### Illustrative valuation using retrieved Microsoft inputs','']
        try:
            if f.empty or financial_sector(info):raise ValueError('Annual data or sector unsuitable.')
            latest=f.iloc[-1]; price=number(info.get('regularMarketPrice') or info.get('currentPrice'))
            if not np.isfinite(price) and not c['history'].empty and 'Close' in c['history'] and c['history'].Close.notna().any():price=number(c['history'].Close.dropna().iloc[-1])
            price*=quote_scale(info)
            m=number(latest.get('Operating margin')); margin=float(np.clip(m,.01,.8)) if np.isfinite(m) else .20
            a=Assumptions(margin=margin); revenue=number(latest.get('Revenue')); debt=number(latest.get('Net debt')); shares=number(info.get('sharesOutstanding'))
            lines += [f'Revenue {revenue:,.0f}; net debt {debt:,.0f}; shares {shares:,.0f}; compatible quote {price:,.2f}. Default growth 5%, operating margin {margin:.2%}, tax 25%, sales-to-capital 2x, WACC 9%, terminal growth 2.5%. Assumptions, not forecasts.','',
                      '| Scenario | Growth | WACC | DCF/share | Model upside/downside |','|---|---:|---:|---:|---:|']
            for name,g,w in [('Bear',.02,.11),('Base',.05,.09),('Bull',.08,.07)]:
                value,_=dcf(revenue,debt,shares,price,replace(a,growth=g,wacc=w));lines.append(f'| {name} | {g:.1%} | {w:.1%} | {value["DCF per share"]:,.2f} | {value["Implied upside"]:.2%} |')
        except ValueError as exc:lines+=['Valuation unavailable: '+str(exc)]
        lines+=['','### Data-quality audit','']+['- '+str(x.Stage)+': '+str(x.Status) for _,x in r['audit'].iterrows()]
        if c['errors']:lines+=['','Company provider warnings:']+['- '+str(x) for x in c['errors']]
    except Exception as exc:lines+=['Actual Microsoft snapshot unavailable: '+str(exc),'No simulated substitute has been used.']
    lines+=['','## Research next steps','','Verify segment revenue, cloud profitability, AI-related capex and commitments, working capital and management commentary in [Microsoft investor relations](https://www.microsoft.com/en-us/Investor/). The engine does not establish AI-specific returns or future growth from annual ratios alone. Review original filings and valuation sensitivity. This is educational research, not a buy/sell recommendation.','',
            'Reproduce: python generate_msft.py.']
    return '\n'.join(lines)+'\n'

if __name__=='__main__':
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text(make_report(),encoding='utf-8')
