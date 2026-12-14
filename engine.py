"""Deterministic equity research calculations; missing inputs stay missing."""
from dataclasses import dataclass
import math
import numpy as np
import pandas as pd

NAN=float('nan')
def number(x):
    try:
        v=float(x); return v if math.isfinite(v) else NAN
    except (TypeError,ValueError): return NAN

def ratio(a,b,positive=True):
    a,b=number(a),number(b)
    return a/b if np.isfinite(a) and np.isfinite(b) and b!=0 and (not positive or b>0) else NAN

def row(df,*names):
    for name in names:
        if name in df.index:
            return pd.to_numeric(df.loc[name],errors='coerce')
    return pd.Series(dtype=float)

def tidy(df):
    if df is None or df.empty: return pd.DataFrame()
    out=df.copy(); out.columns=pd.to_datetime(out.columns,errors='coerce'); out=out.loc[:,out.columns.notna()]
    return out.loc[:,~out.columns.duplicated()].sort_index(axis=1)

FIELDS={
 'Revenue':('income',('Total Revenue','Operating Revenue')),
 'Gross profit':('income',('Gross Profit',)),
 'Operating profit':('income',('Operating Income','EBIT')),
 'Net income':('income',('Net Income','Net Income Common Stockholders')),
 'Interest expense':('income',('Interest Expense','Interest Expense Non Operating')),
 'Operating cash flow':('cashflow',('Operating Cash Flow','Total Cash From Operating Activities')),
 'Capital expenditure':('cashflow',('Capital Expenditure',)),
 'Total debt':('balance',('Total Debt',)),
 'Cash':('balance',('Cash Cash Equivalents And Short Term Investments','Cash And Cash Equivalents')),
 'Equity':('balance',('Stockholders Equity','Common Stock Equity')),
 'Total assets':('balance',('Total Assets',)),
 'Current assets':('balance',('Current Assets',)),
 'Current liabilities':('balance',('Current Liabilities',)),
}
GUIDE={
 'Revenue growth':'Year-on-year change in annual sales. Positive growth may reflect volume, pricing, FX or acquisitions; statements alone cannot isolate causes.',
 'Gross margin':'Gross profit / revenue. 40% means 40 cents of gross profit per unit of revenue before other operating expenses. Compare within the same industry.',
 'Operating margin':'Operating profit / revenue. 20% means 20 cents of operating profit per unit of revenue. Capital intensity and accounting policies matter.',
 'Net margin':'Net income / revenue. 10% means 10 cents remain after operating expenses, financing and tax. One-off gains can distort it.',
 'FCF margin':'Operating cash flow less absolute capital expenditure, divided by revenue. This cash-flow proxy is not unlevered FCFF or a guaranteed distributable amount.',
 'Cash conversion':'Operating cash flow / net income; above 1 means cash flow exceeds accounting earnings for that year, not automatically higher quality. Negative income is not meaningful.',
 'ROE':'Net income / average beginning and ending common equity. High ROE can reflect leverage or a small equity base.',
 'Debt / equity':'Total debt / ending equity. 1.0x means one unit of debt per unit of equity. Sector context is essential.',
 'Net debt':'Total debt less cash and short-term investments (or cash if unavailable). Negative indicates net cash on this definition.',
 'Current ratio':'Current assets / current liabilities. Below 1 may indicate liquidity pressure, but working-capital business models differ.',
 'Interest coverage':'Operating profit / positive interest expense. 2x means operating profit covers reported interest twice. Not appropriate for banks.',
 'P/E (TTM)':'Provider trailing price/earnings ratio; 20x means investors pay 20 units of price for one unit of trailing earnings. Non-positive multiples omitted.',
 'Forward P/E':'Provider estimate-based P/E. Depends on analyst earnings forecasts, which can change.',
 'P/B':'Price relative to book equity. Particularly relevant for banks when paired with ROE, asset quality and capital adequacy.',
 'EV/EBITDA':'Enterprise value divided by EBITDA. Compare comparable non-financial firms; excludes capex and is not appropriate for banks.',
 'Dividend yield':'Annual indicated dividend relative to share price. A 4% yield is not a guaranteed return.',
 'DCF per share':'Scenario-based value, not a price forecast. Depends on revenue growth, margin, reinvestment, WACC, terminal growth and net debt.',
}
PERCENT={'Revenue growth','Gross margin','Operating margin','Net margin','FCF margin','ROE','Dividend yield'}
MULTIPLES={'Cash conversion','Debt / equity','Current ratio','Interest coverage','P/E (TTM)','Forward P/E','P/B','EV/EBITDA'}
def fmt(key,v):
    v=number(v)
    if not np.isfinite(v): return 'N/A'
    if key in PERCENT: return f'{v:.2%}'
    if key in MULTIPLES: return f'{v:.2f}x'
    return f'{v:,.2f}'

def annual_financials(statements):
    data={name:row(tidy(statements.get(table)),*aliases) for name,(table,aliases) in FIELDS.items()}
    f=pd.DataFrame(data).sort_index(); f.index.name='Fiscal year end'
    if f.empty:return f
    # Do not silently fill missing fiscal periods or treat missing capex as zero.
    f['Capital expenditure']=f['Capital expenditure'].abs()
    f['Free cash flow']=f['Operating cash flow']-f['Capital expenditure']
    f['Revenue growth']=f.Revenue.pct_change(fill_method=None).where(f.Revenue.shift(1)>0)
    for k,n,d in [('Gross margin','Gross profit','Revenue'),('Operating margin','Operating profit','Revenue'),('Net margin','Net income','Revenue'),('FCF margin','Free cash flow','Revenue'),('Cash conversion','Operating cash flow','Net income'),('Debt / equity','Total debt','Equity'),('Current ratio','Current assets','Current liabilities'),('Interest coverage','Operating profit','Interest expense')]:
        f[k]=[ratio(a,b) for a,b in zip(f[n],f[d])]
    f['ROE']=[ratio(a,b) for a,b in zip(f['Net income'],(f.Equity+f.Equity.shift(1))/2)]
    f['Net debt']=f['Total debt']-f.Cash
    return f.replace([np.inf,-np.inf],np.nan)

def financial_sector(info):
    return str(info.get('sector','')).casefold()=='financial services' or any(x in str(info.get('industry','')).casefold() for x in ('banks','insurance','asset management','mortgage reit','capital markets','credit services'))

VALUATION={'P/E (TTM)':'trailingPE','Forward P/E':'forwardPE','P/B':'priceToBook','EV/EBITDA':'enterpriseToEbitda','Dividend yield':'dividendYield'}
def multiples(info):
    out={k:number(info.get(v)) for k,v in VALUATION.items()}
    for k in ('P/E (TTM)','Forward P/E','P/B','EV/EBITDA'):
        if not out[k]>0:out[k]=NAN
    # Yahoo dividendYield is often expressed in percentage points. Prefer trailing annual cash rate / price, only if available.
    out['Dividend yield']=ratio(info.get('trailingAnnualDividendRate'),info.get('regularMarketPrice') or info.get('currentPrice'))
    if financial_sector(info):out['EV/EBITDA']=NAN
    return out

def quote_scale(info):
    q=info.get('currency'); f=info.get('financialCurrency')
    if q and f and q==f:return 1.
    if q in ('GBp','GBX') and f=='GBP':return .01
    return NAN

@dataclass(frozen=True)
class Assumptions:
    growth:float=.05
    margin:float=.20
    tax:float=.25
    sales_to_capital:float=2.
    wacc:float=.09
    terminal_growth:float=.025
    years:int=5

def dcf(revenue,net_debt,shares,price,a=Assumptions()):
    if not all(np.isfinite(number(v)) for v in (revenue,net_debt,shares,price)): raise ValueError('DCF needs revenue, debt, cash, share count and a currency-compatible market price.')
    if not (revenue>0 and shares>0 and price>0 and a.wacc>a.terminal_growth>=0 and a.sales_to_capital>0 and 0<=a.tax<1 and a.growth>-.9 and 0<a.margin<1 and 1<=a.years<=15): raise ValueError('Invalid assumptions: require positive margin, sales-to-capital and WACC above terminal growth.')
    rows=[]; prev=revenue
    for y in range(1,a.years+2):
        g=a.growth if y<=a.years else a.terminal_growth
        rev=prev*(1+g); nopat=rev*a.margin*(1-a.tax); reinvest=max(0.,rev-prev)/a.sales_to_capital
        fcff=nopat-reinvest; pv=fcff/(1+a.wacc)**y
        rows.append((y,rev,nopat,reinvest,fcff,pv)); prev=rev
    frame=pd.DataFrame(rows,columns=['Year','Revenue','NOPAT','Reinvestment','FCFF','Present value'])
    terminal=frame.iloc[-1].FCFF/(a.wacc-a.terminal_growth)
    terminal_pv=terminal/(1+a.wacc)**a.years; ev=frame.iloc[:-1]['Present value'].sum()+terminal_pv
    equity=ev-net_debt; per=equity/shares
    return {'Enterprise value':ev,'Equity value':equity,'DCF per share':per,'Implied upside':per/price-1,'Terminal value share':ratio(terminal_pv,ev)},frame

def assess(fin,info):
    if fin.empty:return ['No annual financial statements retrieved; no fundamental conclusion is supported.']
    f=fin.iloc[-1]; prev=fin.iloc[-2] if len(fin)>1 else None; lines=[]
    for k in ('Revenue growth','Gross margin','Operating margin','Net margin','FCF margin','ROE','Cash conversion','Debt / equity','Current ratio','Interest coverage'):
        if financial_sector(info) and k in ('Gross margin','FCF margin','Debt / equity','Current ratio','Interest coverage','Cash conversion'):continue
        v=number(f.get(k)); old=number(prev.get(k)) if prev is not None else NAN
        if not np.isfinite(v): continue
        delta=(f' Prior year: {fmt(k,old)}.' if np.isfinite(old) else '')
        lines.append(f'{k}: {fmt(k,v)}.{delta} {GUIDE[k]}')
    if financial_sector(info):lines.append('Financial-sector research: prioritise ROE, P/B and profitability. CET1, NIM, loan losses, solvency and asset quality require original regulatory disclosures; not inferred here.')
    if number(f.get('Free cash flow'))<0 and not financial_sector(info):lines.append('Negative cash-flow proxy: review capex timing, working capital and funding needs in the annual report.')
    if number(f.get('Net debt'))>0 and not financial_sector(info):lines.append('Positive net debt: assess maturity profile, interest-rate exposure and liquidity using debt notes.')
    lines.append('Evidence boundary: figures do not establish management quality, catalysts or causation; consult filings before drawing a thesis.')
    return lines
