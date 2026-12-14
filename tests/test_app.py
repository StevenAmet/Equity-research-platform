from pathlib import Path
import pandas as pd
from streamlit.testing.v1 import AppTest
import market_data

APP=Path(__file__).resolve().parents[1]/'app.py'

def test_app_research(monkeypatch):
    dates=pd.to_datetime(['2023-12-31','2024-12-31'])
    def fake(t):
        return {'symbol':t,'info':{'longName':t,'sector':'Technology','financialCurrency':'USD','currency':'USD','regularMarketPrice':20.,'sharesOutstanding':10},'statements':{'income':pd.DataFrame([[100,120],[20,30],[10,15]],index=['Total Revenue','Operating Income','Net Income'],columns=dates),'cashflow':pd.DataFrame([[20,25],[-5,-8]],index=['Operating Cash Flow','Capital Expenditure'],columns=dates),'balance':pd.DataFrame([[50,60],[20,25],[40,50]],index=['Total Debt','Cash And Cash Equivalents','Stockholders Equity'],columns=dates)},'history':pd.DataFrame(),'errors':[],'audit':[],'retrieved':'2025-01-01','source':'https://example.com'}
    monkeypatch.setattr(market_data,'fetch',fake)
    a=AppTest.from_file(str(APP),default_timeout=120).run()
    assert not a.exception
    next(b for b in a.button if b.label=='Microsoft | AI investment & cash generation').click().run(timeout=120)
    assert not a.exception and not a.error,[e.value for e in a.error]
    assert any('DCF' in m.label for m in a.metric)


def test_guide_navigation():
    a=AppTest.from_file(str(APP),default_timeout=120).run()
    a.button(key='open_guide').click().run()
    assert not a.exception and not a.error
    assert any('How to use me — AI Equity Research Analyst' in x.value for x in a.markdown)
    assert any('hypothetical teaching figures' in x.value for x in a.markdown)
    a.button(key='close_guide').click().run()
    assert not a.exception and a.button(key='open_guide') is not None

def test_guide_preserves_ticker():
    a=AppTest.from_file(str(APP),default_timeout=120).run()
    a.selectbox(key='company').set_value('AAPL').run()
    a.button(key='open_guide').click().run()
    a.button(key='close_guide').click().run()
    assert not a.exception and a.selectbox(key='company').value=='AAPL'
