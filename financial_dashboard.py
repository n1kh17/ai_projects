import yfinance as yf
import pandas as pd
from datetime import datetime, timedelta
import plotly.graph_objs as go
import streamlit as st

def get_data(ticker,window=20):
    df = yf.download(ticker,datetime.today() - timedelta(days=180),datetime.today())

    df['MA']=df['Close'].rolling(window).mean()
    df.columns = ['_'.join(col).strip() if isinstance(col, tuple) else col for col in df.columns]
    return df


def plot_data(df,ticker):
    fig = go.Figure()

        # Price line
    fig.add_trace(go.Scatter(x=df.index,y=df[f'Close_{ticker}'],mode='lines',name='Close Price'))

        # Moving average line
    fig.add_trace(go.Scatter(
            x=df.index,
            y=df['MA_'],
            mode='lines',
            name='Moving Average'
        ))

    fig.update_layout(
            title='Price and Moving Average',
            xaxis_title='Date',
            yaxis_title='Price (USD)',
            hovermode='x unified',
            template='plotly_dark'
        )
    return fig




st.title("📈 Financial Data Dashboard")
ticker=st.sidebar.text_input("Ticker Symbol", value="AAPL")
start_date=st.sidebar.date_input("Start Date", value=datetime.today() - timedelta(days=180))
end_date=st.sidebar.date_input("End Date", value=datetime.today())
window_size=st.sidebar.slider("Moving Avg Window", min_value=5, max_value=60, value=20)
df=get_data(ticker,window_size)
st.plotly_chart(plot_data(df,ticker))


csv = df.to_csv().encode('utf-8')
st.download_button("Download CSV", data=csv, file_name=f"{ticker}_data.csv", mime='text/csv')

