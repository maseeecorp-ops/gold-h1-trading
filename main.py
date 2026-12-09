from fastapi import FastAPI
from pydantic import BaseModel
from datetime import datetime

app = FastAPI(title="GOLD H1 Trading Assistant")

class MarketData(BaseModel):
    symbol: str = "XAUUSD"
    timeframe: str = "H1"
    price: float
    ema20: float
    ema50: float
    rsi: float

@app.get("/")
def home():
    return {
        "status": "online",
        "system": "GOLD H1",
        "risk": "MEDIUM",
        "execution": "MANUAL APPROVAL REQUIRED"
    }

@app.post("/analyze")
def analyze(data: MarketData):
    direction = "WAIT"

    if data.price > data.ema20 > data.ema50 and data.rsi < 70:
        direction = "BUY"

    elif data.price < data.ema20 < data.ema50 and data.rsi > 30:
        direction = "SELL"

    return {
        "symbol": data.symbol,
        "timeframe": data.timeframe,
        "signal": direction,
        "price": data.price,
        "rsi": data.rsi,
        "timestamp": datetime.utcnow().isoformat(),
        "requires_approval": True
    }
