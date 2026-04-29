# libraries
from fastmcp import FastMCP

mcp = FastMCP(name="Calculator")


@mcp.tool()
def multiply(a: float, b: float) -> float:
    """Multiplies two numbers
    args:
        a (float): The first number.
        b (float): The second number.
    returns:
        float: The product of the two numbers.
    """
    return a * b


# mcp with details
@mcp.tool(
    name="add", description="Adds two numbers", tags=["Math", "Arithmetic", "Basic"]
)
def add(a: float, b: float) -> float:
    """
    Adds two numbers
    Args:
        a (float): The first number.
        b (float): The second number.
    Returns:
        float: The sum of the two numbers.
    """
    return a + b


@mcp.tool(
    name="subtract",
    description="Subtracts two numbers",
    tags=["Math", "Arithmetic", "Basic"],
)
def subtract(a: float, b: float) -> float:
    """
    Subtracts two numbers
    Args:
        a (float): The first number.
        b (float): The second number.
    Returns:
        float: The difference of the two numbers.
    """
    return a - b


@mcp.tool(
    name="divide",
    description="Divides two numbers",
    tags=["Math", "Arithmetic", "Basic"],
)
def divide(a: float, b: float) -> float:
    """
    Divides two numbers
    Args:
        a (float): The first number.
        b (float): The second number.
    Returns:
        float: The quotient of the two numbers.
    """
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b

if __name__ == "__main__":
    mcp.run() #run the MCP 
