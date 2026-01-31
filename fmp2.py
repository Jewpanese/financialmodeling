import requests
import pandas as pd
from api_key import API_KEY
import streamlit as st

st.header('Financial Modeling Prep Stock Screener')
symbol = st.sidebar.text_input('Ticker', 'AAPL')
free_paid = st.sidebar.selectbox('Account Information:',options=('FREE', 'PAID'))

if free_paid == 'FREE':
    base_url = 'http://financialmodellingprep.com/api/v3'
    financial_data = st.sidebar.selectbox('Financial Data Type',options = ('income-statement', 'balance-sheet-statement', 
                                                                        'cash-flow-statement', 'income-statement-growth', 
                                                                        'balance-sheet-statement-growth', 'cash-flow-statement-growth',
                                                                        'ratio-ttm', 'ratios', 'financial growth', 'quote', 'rating',
                                                                        'enterprise-values', 'key-metrics-ttm', 'key-metrics',
                                                                        'historical-rating', 'discounted-cash-flow',
                                                                        'historical-discounted-cash-flow-statement', 'historical-price-full',
                                                                        'Historical Price smaller intervals'))

    if financial_data == 'Historical Price smaller intervals':
        interval = st.sidebar.selectbox('Interval', options=('1min', '5min', '15min', '30min', '1hour', '4hour'))
        financial_data = 'histroical-chart/'+interval
    url = f'{base_url}/{financial_data}/{symbol}?apikey={API_KEY}'
    transpose = st.sidebar.selectbox('Transpose', options = ('Yes','No'))
    response = requests.get(url)
    data = response.json()
    if transpose == 'Yes':
        df = pd.DataFrame(data).T
    else:
        df = pd.DataFrame(data)
    st.write(df)                                                                      
             