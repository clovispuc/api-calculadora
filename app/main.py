from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="API Calculadora", version="0.1.0")


class SumRequest(BaseModel):
    a: float
    b: float


@app.post("/sum")
async def sum_numbers(payload: SumRequest):
    """Retorna a soma de `a` e `b` passados no body da requisição."""
    return {"result": payload.a + payload.b}


@app.post("/multiply")
async def multiply_numbers(payload: SumRequest):
    """Retorna a multiplicação de `a` e `b` passados no body da requisição."""
    return {"result": payload.a * payload.b}


@app.post("/divide")
async def divide_numbers(payload: SumRequest):
    """Retorna a divisão de `a` por `b` passada no body da requisição.

    Nota: por enquanto não há tratamento para divisão por zero.
    """
    return {"result": payload.a / payload.b}
