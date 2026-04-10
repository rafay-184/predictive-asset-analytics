from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse
import yfinance as yf
import pandas as pd
from prophet import Prophet

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# NEW: This route serves your beautiful HTML dashboard to the user
@app.get("/", response_class=HTMLResponse)
def serve_frontend():
    with open("index.html", "r", encoding="utf-8") as f:
        return f.read()

# Your existing AI Engine route
@app.get("/forecast/{ticker}")
def get_forecast(ticker: str):
    try:
        data = yf.Ticker(ticker).history(period="1y")
        if data.empty:
            raise HTTPException(status_code=404, detail="Ticker not found")

        df = data.reset_index()[['Date', 'Close']]
        df.columns = ['ds', 'y']
        df['ds'] = df['ds'].dt.tz_localize(None)

        model = Prophet(daily_seasonality=True, yearly_seasonality=True)
        model.fit(df)

        future = model.make_future_dataframe(periods=30)
        forecast = model.predict(future)

        historical = df.tail(100) 
        
        return {
            "history_dates": historical['ds'].dt.strftime('%Y-%m-%d').tolist(),
            "history_prices": historical['y'].tolist(),
            "forecast_dates": forecast['ds'].dt.strftime('%Y-%m-%d').tolist()[-30:],
            "forecast_prices": forecast['yhat'].tolist()[-30:]
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))