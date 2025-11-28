from typing import Annotated
from fastapi import Depends, FastAPI, HTTPException, Request, status
from datetime import datetime

from fastapi.security import HTTPBasic, HTTPBasicCredentials
from db import create_all_tables
from app.routers import customers, transactions, plans

from models import Invoice
import zoneinfo
import time


app = FastAPI(lifespan=create_all_tables)
app.include_router(customers.router)
app.include_router(transactions.router)
app.include_router(plans.router)


@app.middleware("http")
async def log_request_time(request: Request, call_next):
    start_time = time.time()
    response = await call_next(request)
    process_time = time.time() - start_time
    print(f"Request: {request.url } completed in {process_time:.4f} seconds")
    return response


@app.middleware("http") 
async def log_request_headers(request: Request, call_next):
    print("Request Headers:")
    for header, value in request.headers.items():
        print(f"{header}: {value}")
    response = await call_next(request)
    return response


countries = {
    "CO": "America/Bogota",
    "US": "America/New_York",
    "FR": "Europe/Paris",
    "JP": "Asia/Tokyo",
    "IN": "Asia/Kolkata",
    "GB": "Europe/London",
    "DE": "Europe/Berlin",
    "AU": "Australia/Sydney",
    "BR": "America/Sao_Paulo",
    "AR": "America/Argentina/Buenos_Aires",
    # Add more countries as needed
}


def get_time_in_timezone(iso_code: str, format_code: str = "24"):
    iso = iso_code.upper()
    timezone_str = countries.get(iso)
    tz = zoneinfo.ZoneInfo(timezone_str)

    if timezone_str is None:
        return {"error": "Unsupported country ISO code"}

    if format_code == "24":
        return {"time": datetime.now(tz).strftime("%H:%M:%S")}
    elif format_code == "12":
        return {"time": datetime.now(tz).strftime("%I:%M:%S %p")}
    else:
        return {"error": "Unsupported time format code"}


security = HTTPBasic()
import os
auth_user = os.getenv("AUTH_USER")
auth_pass = os.getenv("AUTH_PASS")


@app.get("/")
async def read_root(credentials: Annotated[HTTPBasicCredentials, Depends(security)]):
    print(credentials)
    if credentials.username == auth_user and credentials.password == auth_pass:
        return {"message": f"Hola {credentials.username}!"}
    else:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid credentials"
        )


@app.get("/time")
async def get_time():
    current_time = datetime.now().strftime("%H:%M:%S")
    return {"time": current_time}


@app.get("/time/{iso_code}")
async def get_time_by_iso_code(iso_code: str):
    return get_time_in_timezone(iso_code)


@app.get("/time/{iso_code}/{format_code}")
async def get_time_by_zone_and_format(iso_code: str, format_code: str):
    return get_time_in_timezone(iso_code, format_code)


@app.post("/invoices")
async def create_invoice(invoice_data: Invoice):
    return invoice_data
