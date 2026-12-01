import streamlit as st
import pandas as pd
import plotly.express as px
from data import fetch, SERIES

st.set_page_config(page_title='UK Economic Intelligence',layout='wide')
st.title('UK Economic Intelligence Dashboard')
st.markdown("**By Ilakiyan Moorthy**")
st.caption('Official macroeconomic time series | ONS and Bank of England')
@st.cache_data(ttl=3600,show_spinner=False)
def load(name):
    return fetch(name)

if st.sidebar.button('Refresh official data'):
    st.cache_data.clear()
start = st.sidebar.number_input('Start year',2000,pd.Timestamp.today().year,2015)
labels = list(SERIES)+['Bank Rate']
selected = st.sidebar.multiselect('Indicators',labels,default=labels)
notes = {'CPI inflation':'Annual CPI change (%)','Real GDP growth':'Real GDP, quarter-on-quarter growth (%)','Unemployment':'Seasonally adjusted rate, age 16+, rolling three months (%)','Wage growth':'Nominal total pay, three-month annual growth (%)','Bank Rate':'Official policy rate (%)'}
frames=[]
cols=st.columns(len(labels))
for col,name in zip(cols,labels):
    if name not in selected: continue
    try:
        with st.spinner(f'Loading {name}'):
            df=load(name)
        latest=df.iloc[-1]
        col.metric(name,f"{latest.value:.2f}%")
        col.caption(latest.date.strftime('%b %Y'))
        df=df[df.date.dt.year>=start].assign(indicator=name)
        frames.append(df)
        st.subheader(name)
        st.caption(notes[name])
        fig=px.line(df,x='date',y='value',labels={'date':'Observation period','value':'Percent'})
        if name=='CPI inflation': fig.add_hline(y=2,line_dash='dash',annotation_text='2% target')
        st.plotly_chart(fig,use_container_width=True)
    except Exception as exc:
        col.warning('Unavailable')
        st.warning(f'{name}: source request failed ({exc}). No substitute figures used.')
if frames:
    combined=pd.concat(frames,ignore_index=True)
    st.subheader('Compare indicators')
    st.caption('Different frequencies and growth definitions; comparison is descriptive, not causal.')
    st.plotly_chart(px.line(combined,x='date',y='value',color='indicator'),use_container_width=True)
    st.download_button('Download filtered observations',combined.to_csv(index=False),'uk_indicators.csv','text/csv')
st.markdown('Sources: [ONS time series](https://www.ons.gov.uk/timeseriestool) · [Bank of England database](https://www.bankofengland.co.uk/boeapps/database/)')
st.caption('Latest observations may refer to different reference periods. Data can be revised. Educational use only.')
