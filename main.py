from fastapi import FastAPI, Request, HTTPException
from limiter import RateLimiter

app = FastAPI(title="Rate Limiter API")

limiter = RateLimiter(
    limit=5,          # 5 запросов
    window_seconds=60 # за 60 секунд
)

@app.middleware("http")
async def rate_limit_middleware(request: Request, call_next):
    client = request.client
    client_ip = client.host if client else "unknown"

    if not limiter.is_allowed(client_ip):
        raise HTTPException(status_code=429, detail="Too many requests")

    return await call_next(request)
    return response

@app.get("/")
def root():
    return {"status": "ok"}

@app.get("/data")
def get_data():
    return {"data": "Very important backend data"}
