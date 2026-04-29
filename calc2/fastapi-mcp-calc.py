#HTTP
from fastapi import FastAPI, HTTPException
from fastapi_mcp import FastApiMCP


app = FastAPI(title='Calculator API')

@app.post("/multiply")
def  multiply(a: float, b: float) -> dict[str, float]:
    """Multiply two numbers"""
    return {"result": a * b}

@app.post("/add")
def add(a: float, b: float) -> dict[str, float]:
    """Add two numbers"""
    return {"result": a + b}

@app.post("/subtract")
def subtract(a: float, b: float) -> dict[str, float]:
    """Subtract two numbers"""
    return {"result": a - b}

@app.post("/divide")
def divide(a: float, b: float) -> dict[str, float]:
    """Divide two numbers"""
    if b == 0:
        raise HTTPException(status_code=400, detail="Cannot divide by zero")
    return {"result": a / b}

# converting into mcp
mcp = FastApiMCP(app, name="Calculator MCP")
mcp.mount_http()       

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="localhost", port=8000)