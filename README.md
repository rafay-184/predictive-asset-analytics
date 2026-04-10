# 📈 Predictive Asset Analytics Dashboard

![FastAPI](https://img.shields.io/badge/FastAPI-005571?style=for-the-badge&logo=fastapi) ![Docker](https://img.shields.io/badge/docker-%230db7ed.svg?style=for-the-badge&logo=docker&logoColor=white) ![JavaScript](https://img.shields.io/badge/javascript-%23323330.svg?style=for-the-badge&logo=javascript&logoColor=%23F7DF1E) ![Prophet](https://img.shields.io/badge/AI-Facebook_Prophet-blue)

## Overview
A full-stack, containerized web application that leverages live financial data and time-series machine learning to generate 30-day probabilistic price trajectories for any standard market asset. The project features a separated architecture, utilizing a high-performance Python FastAPI backend and a responsive, glassmorphism-styled HTML/JS frontend.

## Live Demonstration
![Analytics Dashboard](dashboard_demo.png)

*Live Deployment:* https://huggingface.co/spaces/Rafay2910/Financial-AI-Forecaster

## System Architecture
* **Backend Engine:** FastAPI (Python) routing and REST API endpoints.
* **Machine Learning:** Facebook Prophet for time-series forecasting, handling daily/yearly seasonality and market gaps.
* **Data Ingestion:** `yfinance` for real-time market historical data retrieval.
* **Frontend UI:** Vanilla JavaScript, CSS3 (Glassmorphism), and Chart.js for dynamic, interactive data visualization.
* **Deployment:** Fully containerized using Docker and deployed to Hugging Face Spaces.

## Local Execution

### Option 1: Run via Docker (Recommended)
If you have Docker installed, you can build and run the container exactly as it operates in production:
```bash
docker build -t financial-forecaster .
docker run -p 7860:7860 financial-forecaster
```

### Option 2: Run natively via Uvicorn
1. Clone the repository.
2. Install dependencies: 
   ```bash
   pip install -r requirements.txt
   ```
3. Boot the backend server: 
   ```bash
   uvicorn api:app --host 0.0.0.0 --port 8000
   ```
4. Open `index.html` in your web browser.