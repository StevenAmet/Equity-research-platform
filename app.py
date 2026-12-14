import io, os
from pathlib import Path
from dataclasses import asdict,replace
import numpy as np
import pandas as pd
import streamlit as st
from market_data import CATALOG,PRESETS,fetch,search,ticker
from engine import GUIDE,PERCENT,MULTIPLES,Assumptions,dcf,fmt,number,financial_sector,quote_scale
from agent import PLAN,run,local_narrative
st.set_page_config(page_title='AI Equity Research Analyst',layout='wide')
st.markdown('''<style>.block-container{padding-top:2rem} [data-testid="stMetric"]{background:#101923;border:1px solid #263549;padding:15px;border-radius:8px}.kicker{color:#4bd8ca;letter-spacing:2px;font-size:12px}.hero{padding:18px;border:1px solid #263549;border-radius:10px;background:#10151e}</style><div class="hero"><div class="kicker">EQUITY RESEARCH / FUNDAMENTAL ANALYTICS / V1.1</div><h1>AI Equity Research Analyst</h1><p>Financial analysis · Valuation · Peer research · Steven Amet</p></div>''',unsafe_allow_html=True)
st.markdown('<style>' + (Path(__file__).resolve().parent / '.streamlit' / 'report.css').read_text(encoding='utf-8') + '</style>', unsafe_allow_html=True)
st.caption('Free research agent · rule-based by default · optional local Ollama only · no API keys')
@st.cache_data(ttl=1800,show_spinner=False)
def load(s):return fetch(s)
@st.cache_data(ttl=3600,show_spinner=False)
def lookup(q):return search(q)

def apply(name):
    s,p=PRESETS[name]; st.session_state.update(company=s,peers=p,auto=True,show_guide=False)

def open_guide():
    # Keep research result and restore the company/peer widget selections on return.
    st.session_state['guide_selection']={k:st.session_state[k] for k in ('company','peers') if k in st.session_state}
    st.session_state['show_guide']=True

def close_guide():
    st.session_state['show_guide']=False
    st.session_state.update(st.session_state.pop('guide_selection',{}))

if st.session_state.get('show_guide'):
    left,right=st.columns([3,2])
    left.button('Return to research dashboard',key='close_guide',on_click=close_guide,use_container_width=True)
    right.button('Run Microsoft example',key='guide_msft',on_click=apply,args=(next(iter(PRESETS)),),use_container_width=True)
    st.markdown('<span class="report-guide-marker" aria-hidden="true"></span>',unsafe_allow_html=True)
    st.markdown((Path(__file__).resolve().parent/'docs'/'HOW_TO_USE.md').read_text(encoding='utf-8'))
    st.caption('Returning preserves the research snapshot and ticker selections; valuation widgets may return to their defaults.')
    st.stop()

st.button('How to use me',key='open_guide',on_click=open_guide,use_container_width=True,help='Open the full walkthrough, worked Microsoft example, financial definitions and valuation guide.')
cols=st.columns(len(PRESETS))
for col,name in zip(cols,PRESETS):col.button(name,on_click=apply,args=(name,),use_container_width=True)
with st.sidebar:
    st.header('Research settings')
    directory={**CATALOG,**st.session_state.get('extra',{})}
    with st.expander('Search global listings / add ticker'):
        q=st.text_input('Company or symbol')
        if st.button('Find listings'):
            try:
                if not q.strip():raise ValueError('Enter a search term.')
                st.session_state['extra']={**st.session_state.get('extra',{}),**lookup(q)}; st.rerun()
            except Exception as e:st.warning(str(e))
        exact=st.text_input('Exact ticker')
        if st.button('Add listing'):
            try:
                s=ticker(exact); st.session_state['extra']={**st.session_state.get('extra',{}),s:s};st.rerun()
            except Exception as e:st.warning(str(e))
    selected=st.selectbox('Ticker or company name',sorted(directory),index=sorted(directory).index('MSFT'),format_func=lambda x:f'{x} — {directory[x]}',key='company')
    peers=st.multiselect('Peer companies',sorted(directory),default=['AAPL','GOOGL','ORCL'] if 'peers' not in st.session_state else None,format_func=lambda x:f'{x} — {directory[x]}',key='peers',max_selections=4)
    go=st.button('Run equity research',type='primary',use_container_width=True)
    st.divider(); st.caption('Fundamental data: Yahoo Finance via yfinance. No automatic orders or trading signals.')
auto=st.session_state.pop('auto',False)
if go or auto:
    st.session_state.pop('report',None);st.session_state.pop('failure',None);st.session_state.pop('ai_note',None)
    try:
        with st.spinner('Retrieving statements, calculating ratios and preparing research...'):
            st.session_state['report']=run(selected,[p for p in peers if p!=selected],load)
    except Exception as e:st.session_state['failure']=str(e)
if 'failure' in st.session_state:st.error(st.session_state['failure'])
if 'report' not in st.session_state:
    st.info('Choose a one-click research example or a company and press Run equity research. Missing provider data is never replaced with synthetic financials.')
    st.stop()
r=st.session_state['report']; c=r['company']; f=r['financials']; info=c['info']; p=r['peers']; bank=financial_sector(info); symbol=c['symbol']; latest=f.iloc[-1] if not f.empty else {}
ccy=info.get('financialCurrency') or 'Unknown'; quote=info.get('currency') or 'Unknown'; price=number(info.get('regularMarketPrice') or info.get('currentPrice'))
if not np.isfinite(price) and not c['history'].empty and 'Close' in c['history']:price=number(c['history'].Close.dropna().iloc[-1]) if c['history'].Close.notna().any() else np.nan
st.subheader(f'{info.get("longName",symbol)} | {symbol}');st.caption(f'{info.get("sector","Unknown sector")} · financial currency {ccy} · quote currency {quote} · retrieved {c["retrieved"]} · latest fiscal year {f.index[-1].date() if not f.empty else "Unavailable"}')
st.markdown(f'[Yahoo Finance financials]({c["source"]})')
if c['errors']:
    with st.expander('Data quality / provider warnings',expanded=True):
        for e in c['errors']:st.write(e)
if bank:st.info('Financial-sector research: industrial-company DCF and debt/EBITDA-style metrics are not appropriate for banks and insurers. Use P/B, ROE and verified capital/asset-quality disclosures.')
tabs=st.tabs(['Executive summary','Financial statements','Ratios & learning','Valuation','Peer comparison','Research agent & export'])
scenario=pd.DataFrame(); sensitivity=pd.DataFrame(); forecast=pd.DataFrame(); valuation_status='Not calculated'; assumptions=None
with tabs[0]:
    for col,k,v in zip(st.columns(4),['Share price','Revenue growth','Operating margin','ROE'],[price,latest.get('Revenue growth'),latest.get('Operating margin'),latest.get('ROE')]):col.metric(k,fmt(k,v),help=GUIDE.get(k,'Provider quote; may be delayed or last available.'))
    if not f.empty:
        st.markdown('#### Annual revenue and profitability');st.line_chart(f[['Revenue','Operating profit','Net income']]);st.caption(f'Annual values in reporting currency units ({ccy}); fiscal-year-end dates, not TTM.')
    if not c['history'].empty and 'Adj Close' in c['history']:
        st.markdown('#### Dividend/split-adjusted price history');st.line_chart(c['history']['Adj Close'])
    st.markdown('#### Research interpretation')
    for n in r['notes']:st.write(n)
with tabs[1]:
    for key,table in c['statements'].items():
        st.markdown('#### '+key.capitalize());st.dataframe(table,use_container_width=True)
with tabs[2]:
    keys=[k for k in GUIDE if k in f.columns and (not bank or k in ('Revenue growth','Net margin','Operating margin','ROE'))]
    if keys:st.dataframe(f[keys].style.format({k:(lambda x,k=k:fmt(k,x)) for k in keys}),use_container_width=True)
    for k in keys:
        with st.expander(k):st.write(GUIDE[k]);st.write('Latest fiscal year: '+fmt(k,latest.get(k)))
with tabs[3]:
    st.caption('Assumption-driven FCFF DCF: revenue × operating margin × (1 − tax), less growth reinvestment estimated via sales-to-capital. Discount at WACC; subtract net debt; divide by shares. No recommendation.')
    if bank:st.info('DCF disabled for financial institutions; use peer P/B and ROE analysis. No bank fair value is inferred.')
    else:
        scale=quote_scale(info); shares=number(info.get('sharesOutstanding')); revenue=number(latest.get('Revenue')); debt=number(latest.get('Net debt')); converted=price*scale
        if not all(np.isfinite(x) for x in [revenue,debt,shares,converted]) or min(revenue,shares,converted)<=0:st.warning('DCF unavailable: missing latest annual revenue, debt/cash, shares, or verified matching financial and quote currencies.')
        else:
            st.caption(f'Inputs: latest fiscal year revenue {revenue:,.0f}; net debt {debt:,.0f}; shares {shares:,.0f}; market price {converted:,.2f} {ccy}. Annual accounts and market snapshot dates may differ. Assumptions below are illustrative, not forecasts.')
            c1,c2,c3=st.columns(3);g=c1.number_input('Revenue growth (%)',-20.,50.,5.)/100; margin=c2.number_input('Operating margin (%)',1.,80.,float(np.clip(number(latest.get('Operating margin'))*100,1,80)) if np.isfinite(number(latest.get('Operating margin'))) else 20.)/100;tax=c3.number_input('Tax rate (%)',0.,60.,25.)/100
            c1,c2,c3=st.columns(3);w=c1.number_input('WACC (%)',3.,30.,9.)/100;tg=c2.number_input('Terminal growth (%)',0.,6.,2.5)/100;reinv=c3.number_input('Sales / capital',.25,10.,2.)
            assumptions=Assumptions(g,margin,tax,reinv,w,tg)
            try:
                rows=[]
                for name,gg,ww in [('Bear',g-.03,w+.02),('Base',g,w),('Bull',g+.03,max(tg+.005,w-.02))]:
                    vals,ff=dcf(revenue,debt,shares,converted,replace(assumptions,growth=gg,wacc=ww));rows.append({'Scenario':name,'Growth':gg,'WACC':ww,**vals})
                    if name=='Base':forecast=ff
                scenario=pd.DataFrame(rows);base=scenario.iloc[1];st.metric('Illustrative base DCF / share',f'{base["DCF per share"]:,.2f} {ccy}',delta=f'{base["Implied upside"]:+.1%} vs quote',help=GUIDE['DCF per share']);st.dataframe(scenario.style.format({'Growth':'{:.1%}','WACC':'{:.1%}','Implied upside':'{:.1%}','Terminal value share':'{:.1%}'}),hide_index=True)
                growth_grid=sorted(set([max(0,tg-.01),tg,tg+.01]))
                sensitivity=pd.DataFrame(index=[f'{x:.1%}' for x in (w-.02,w-.01,w,w+.01,w+.02)],columns=[f'{x:.1%}' for x in growth_grid],dtype=float)
                for wi,ww in enumerate((w-.02,w-.01,w,w+.01,w+.02)):
                    for gi,tt in enumerate(growth_grid):
                        if ww>tt and ww>0:sensitivity.iloc[wi,gi]=dcf(revenue,debt,shares,converted,replace(assumptions,wacc=ww,terminal_growth=tt))[0]['DCF per share']
                st.markdown('#### WACC / terminal growth sensitivity');st.dataframe(sensitivity.style.format('{:,.2f}',na_rep='N/A'));st.dataframe(forecast);valuation_status='Calculated illustrative scenarios'
            except ValueError as e:st.warning(str(e));valuation_status=str(e)
with tabs[4]:
    st.caption('Peer multiples supplied by provider; no FX conversion needed for ratios. Different fiscal periods, accounting policies and business models limit comparability. Forward P/E is estimate-based.')
    if not p.empty:
        formats={k:(lambda x,k=k:fmt(k,x)) for k in p.columns if k in GUIDE};st.dataframe(p.style.format(formats),hide_index=True,use_container_width=True)
    for k in ('P/E (TTM)','Forward P/E','P/B','EV/EBITDA'):
        with st.expander(k):st.write(GUIDE[k])
with tabs[5]:
    st.markdown('#### Research workflow & audit trail');st.write(' → '.join(PLAN));st.dataframe(r['audit'],hide_index=True);st.caption('Rule-based research agent: every numerical result comes from Python calculations or identified provider fields. No generative model is invoked on Community Cloud.')
    st.markdown('#### Draft research thesis');st.write('Review the verified financial trends, valuation assumptions, peer differences and risk flags before deciding whether a thesis is supported. Missing evidence: company filings, management commentary, current catalysts and sector-specific KPIs.')
    if os.getenv('ENABLE_LOCAL_OLLAMA')=='1':
        model=st.text_input('Local Ollama model','qwen2.5:7b')
        if st.button('Generate optional local AI memo'):
            try:st.session_state['ai_note']=local_narrative(r['notes'],model)
            except Exception as e:st.warning(str(e))
        if 'ai_note' in st.session_state:st.markdown(st.session_state['ai_note']);st.caption('AI-generated interpretation; verify against the deterministic evidence.')
    buf=io.BytesIO()
    with pd.ExcelWriter(buf,engine='xlsxwriter',engine_kwargs={'options':{'strings_to_formulas':False,'strings_to_urls':False}}) as wr:
        sheets={'Summary':pd.DataFrame({'Research notes':r['notes']}),'Annual financials':f.reset_index(),'Peers':p,'DCF scenarios':scenario,'DCF forecast':forecast,'DCF sensitivity':sensitivity.reset_index(),'Assumptions':pd.DataFrame((asdict(assumptions) if assumptions else {}).items(),columns=['Input','Value']),'Audit':r['audit'],'Metric guide':pd.DataFrame(GUIDE.items(),columns=['Metric','Explanation']),'Provenance':pd.DataFrame({'Field':['Ticker','Retrieved UTC','Financial currency','Quote currency','Source','Valuation status'],'Value':[symbol,c['retrieved'],ccy,quote,c['source'],valuation_status]})}
        for key,df in c['statements'].items():sheets['Raw '+key]=df.reset_index()
        for name,df in sheets.items():
            df.to_excel(wr,sheet_name=name,index=False);ws=wr.sheets[name];ws.freeze_panes(1,0);ws.set_column(0,max(0,len(df.columns)-1),24)
            if name in ('Summary','Metric guide'):ws.set_column(0,0,45);ws.set_column(0 if name=='Summary' else 1,0 if name=='Summary' else 1,110,wr.book.add_format({'text_wrap':True,'valign':'top'}))
    st.download_button('Download equity research Excel report',buf.getvalue(),f'{symbol}_research.xlsx','application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')
