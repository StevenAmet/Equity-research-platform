import pandas as pd
import numpy as np
import pytest
from engine import annual_financials,dcf,Assumptions,quote_scale,financial_sector,multiples
from agent import run

def sample():
    dates=pd.to_datetime(['2023-12-31','2024-12-31'])
    return {'income':pd.DataFrame([[100,120],[20,30],[10,15]],index=['Total Revenue','Operating Income','Net Income'],columns=dates),'cashflow':pd.DataFrame([[20,25],[-5,-8]],index=['Operating Cash Flow','Capital Expenditure'],columns=dates),'balance':pd.DataFrame([[50,60],[20,25],[40,50]],index=['Total Debt','Cash And Cash Equivalents','Stockholders Equity'],columns=dates)}

def test_ratios_and_missing():
    f=annual_financials(sample());x=f.iloc[-1]
    assert np.isclose(x['Revenue growth'],.2) and np.isclose(x['Operating margin'],.25)
    assert x['Free cash flow']==17 and x['Net debt']==35
    assert np.isclose(x.ROE,15/45) and np.isnan(x['Gross margin'])
    s=sample();s['cashflow']=pd.DataFrame();assert np.isnan(annual_financials(s).iloc[-1]['Free cash flow'])

def test_dcf_and_wacc():
    x,_=dcf(120,35,10,20);y,_=dcf(120,35,10,20,Assumptions(wacc=.12))
    assert x['DCF per share']>y['DCF per share']
    with pytest.raises(ValueError):dcf(120,35,10,20,Assumptions(wacc=.02))

def test_currency_and_banks():
    assert quote_scale({'currency':'GBp','financialCurrency':'GBP'})==.01
    assert np.isnan(quote_scale({'currency':'USD','financialCurrency':'EUR'}))
    i={'sector':'Financial Services','enterpriseToEbitda':8,'trailingPE':-10};assert financial_sector(i) and np.isnan(multiples(i)['EV/EBITDA']) and np.isnan(multiples(i)['P/E (TTM)'])

def test_agent_partial_failure():
    def loader(t):
        if t=='BAD':raise ValueError('Unavailable')
        return {'symbol':t,'info':{'longName':t},'statements':sample(),'audit':[],'errors':[],'source':'https://example.com'}
    r=run('MSFT',['BAD','AAPL'],loader);assert list(r['peers'].Ticker)==['MSFT','AAPL'];assert any('Unavailable' in v for v in r['audit'].Status)
