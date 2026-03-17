from fastapi import FastAPI, Depends, HTTPException, Header
from services.data_collector import fetch_market_data
from services.ai_analyzer import analyze_data
from auth import verify_token
from rate_limiter import check_rate_limit
from utils import validate_sector

app = FastAPI(title="Trade Opportunities API")

def get_current_user(authorization: str = Header(...)):
    token = authorization.replace("Bearer ", "")
    payload = verify_token(token)
    if not payload:
        raise HTTPException(status_code=401, detail="Invalid token")
    return payload["sub"]

@app.get("/analyze/{sector}")
async def analyze_sector(sector: str, user: str = Depends(get_current_user)):
    if not validate_sector(sector):
        raise HTTPException(status_code=400, detail="Invalid sector")

    if not check_rate_limit(user):
        raise HTTPException(status_code=429, detail="Rate limit exceeded")

    try:
        data = await fetch_market_data(sector)
        report = analyze_data(sector, data)
        return {"sector": sector, "report": report}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
