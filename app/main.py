
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from datetime import datetime, timezone

from app.database import get_db_connection

app = FastAPI(
    title="Stock Trading API",
    description="Local Performance Testing Lab",
    version="2.0.0"
)

# Simulated portfolio
portfolio = {
    "user_id": 1001,
    "cash_balance": 100000000,
    "holdings": [
        {"symbol": "BBCA", "quantity": 100, "average_price": 9000},
        {"symbol": "BBRI", "quantity": 200, "average_price": 3700},
    ]
}

# Simulated order storage
orders = []


class OrderRequest(BaseModel):
    symbol: str
    side: str = Field(pattern="^(BUY|SELL)$")
    quantity: int = Field(gt=0, le=10000)


def get_stock_by_symbol(symbol: str):
    with get_db_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                """
                SELECT symbol, company_name, price
                FROM stocks
                WHERE symbol = %s
                """,
                (symbol.upper(),)
            )
            row = cur.fetchone()

    if not row:
        return None

    return {
        "symbol": row[0],
        "name": row[1],
        "price": float(row[2])
    }


@app.get("/")
def home():
    return {
        "message": "Stock Trading API is running",
        "status": "healthy"
    }


@app.get("/health")
def health():
    return {"status": "UP"}


@app.get("/api/stocks")
def get_stocks():
    with get_db_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                """
                SELECT symbol, company_name, price
                FROM stocks
                ORDER BY symbol
                """
            )
            rows = cur.fetchall()

    stocks = [
        {
            "symbol": row[0],
            "name": row[1],
            "price": float(row[2])
        }
        for row in rows
    ]

    return {
        "total": len(stocks),
        "data": stocks
    }


@app.get("/api/stocks/{symbol}")
def get_stock(symbol: str):
    stock = get_stock_by_symbol(symbol)

    if not stock:
        raise HTTPException(
            status_code=404,
            detail="Stock not found"
        )

    return stock


@app.get("/api/portfolio/{user_id}")
def get_portfolio(user_id: int):
    if user_id != portfolio["user_id"]:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    symbols = [h["symbol"] for h in portfolio["holdings"]]

    with get_db_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                """
                SELECT symbol, price
                FROM stocks
                WHERE symbol = ANY(%s)
                """,
                (symbols,)
            )
            rows = cur.fetchall()

    stock_prices = {
        row[0]: float(row[1])
        for row in rows
    }

    total_asset = portfolio["cash_balance"]

    for holding in portfolio["holdings"]:
        price = stock_prices.get(holding["symbol"])

        if price is not None:
            total_asset += price * holding["quantity"]

    return {
        "user_id": user_id,
        "cash_balance": portfolio["cash_balance"],
        "holdings": portfolio["holdings"],
        "total_asset": total_asset
    }


@app.get("/api/orders")
def get_orders():
    return {
        "total": len(orders),
        "data": orders
    }


@app.post("/api/orders", status_code=201)
def create_order(order: OrderRequest):
    stock = get_stock_by_symbol(order.symbol)

    if not stock:
        raise HTTPException(
            status_code=404,
            detail="Stock not found"
        )

    transaction = {
        "order_id": len(orders) + 1,
        "symbol": order.symbol.upper(),
        "side": order.side,
        "quantity": order.quantity,
        "price": stock["price"],
        "status": "PENDING",
        "created_at": datetime.now(timezone.utc).isoformat()
    }

    orders.append(transaction)

    return transaction
