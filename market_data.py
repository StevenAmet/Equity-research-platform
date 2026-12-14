"""Public provider adapter. Never replaces missing live financials with demo figures."""
from datetime import datetime,timezone
import re
import pandas as pd
CATALOG={'MSFT':'Microsoft','AAPL':'Apple','NVDA':'NVIDIA','GOOGL':'Alphabet','META':'Meta Platforms','AMZN':'Amazon','ORCL':'Oracle','CRM':'Salesforce','AMD':'AMD','AVGO':'Broadcom','JPM':'JPMorgan','BAC':'Bank of America','WFC':'Wells Fargo','C':'Citigroup','AIBG.IR':'AIB Group','BIRG.IR':'Bank of Ireland','BARC.L':'Barclays','LLOY.L':'Lloyds Banking Group','NWG.L':'NatWest','HSBA.L':'HSBC','UPR.IR':'Uniphar','GVR.IR':'Glenveagh Properties','OIZ.IR':'Origin Enterprises','CRH':'CRH','KRZ.IR':'Kerry Group','KO':'Coca-Cola','PEP':'PepsiCo','PG':'Procter & Gamble','WMT':'Walmart','COST':'Costco','V':'Visa','MA':'Mastercard','XOM':'ExxonMobil','CVX':'Chevron','JNJ':'Johnson & Johnson','UNH':'UnitedHealth','NVO':'Novo Nordisk','PFE':'Pfizer','LLY':'Eli Lilly'}
PRESETS={'Microsoft | AI investment & cash generation':('MSFT',['AAPL','GOOGL','ORCL']),'Uniphar | growth & leverage':('UPR.IR',[]),'Irish & UK banking | AIB':('AIBG.IR',['BIRG.IR','BARC.L','LLOY.L']),'Glenveagh | development margins':('GVR.IR',[]),'Origin Enterprises | cyclicality':('OIZ.IR',[])}
def ticker(value):
    s=str(value).strip().upper()
    if not re.fullmatch(r'[A-Z0-9.^=\-]{1,30}',s):raise ValueError('Enter an exact listed symbol.')
    return s

def search(q):
    import yfinance as yf
    q=q.strip(); out={k:v for k,v in CATALOG.items() if q.casefold() in (k+' '+v).casefold()}
    try:
        for x in yf.Search(q,max_results=12,news_count=0,lists_count=0,timeout=10).quotes:
            if x.get('quoteType')=='EQUITY' and x.get('symbol'):out[x['symbol']]=x.get('longname') or x.get('shortname') or x['symbol']
    except Exception:
        if not out:raise ValueError('Search unavailable. Try an exact ticker.')
    return out

def fetch(symbol):
    import yfinance as yf
    symbol=ticker(symbol); obj=yf.Ticker(symbol); errors=[]; audit=[]
    def get(label,fn,default):
        try:
            result=fn()
            if result is None or (isinstance(result,(dict,pd.DataFrame)) and len(result)==0):raise ValueError('Empty response')
            audit.append({'Stage':label,'Status':'Retrieved'});return result
        except Exception as e:
            errors.append(f'{label}: {type(e).__name__}: {e}');audit.append({'Stage':label,'Status':'Unavailable'});return default
    info=get('Company and valuation metadata',lambda:obj.info,{})
    statements={k:get(k,fn,pd.DataFrame()) for k,fn in [('income',lambda:obj.get_income_stmt(freq='yearly',pretty=True)),('balance',lambda:obj.get_balance_sheet(freq='yearly',pretty=True)),('cashflow',lambda:obj.get_cashflow(freq='yearly',pretty=True))]}
    history=get('Price history',lambda:obj.history(period='5y',interval='1d',auto_adjust=False,actions=False,timeout=15),pd.DataFrame())
    if not history.empty:history.index=pd.DatetimeIndex(history.index).tz_localize(None)
    if not info and all(x.empty for x in statements.values()) and history.empty:raise ValueError(f'No data available for {symbol}. Verify ticker or retry later.')
    return {'symbol':symbol,'info':info,'statements':statements,'history':history,'errors':errors,'audit':audit,'retrieved':datetime.now(timezone.utc).isoformat(),'source':f'https://finance.yahoo.com/quote/{symbol}/financials/'}
