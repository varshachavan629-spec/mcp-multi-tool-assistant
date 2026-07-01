from mcp.server.fastmcp import FastMCP
import math

mcp = FastMCP("Smart Calculator")


@mcp.tool()
def add(a: float, b: float) -> float:
    """Add two numbers."""
    return a + b


@mcp.tool()
def subtract(a: float, b: float) -> float:
    """Subtract two numbers."""
    return a - b


@mcp.tool()
def multiply(a: float, b: float) -> float:
    """Multiply two numbers."""
    return a * b


@mcp.tool()
def divide(a: float, b: float) -> float:
    """Divide two numbers."""
    if b == 0:
        return "Error: Cannot divide by zero."
    return a / b


@mcp.tool()
def power(base: float, exponent: float) -> float:
    """Raise a number to a power."""
    return base ** exponent


@mcp.tool()
def square_root(number: float) -> float:
    """Find the square root of a number."""
    if number < 0:
        return "Error: Cannot take square root of a negative number."
    return math.sqrt(number)


@mcp.tool()
def factorial(number: int) -> int:
    """Find factorial of a non-negative integer."""
    if number < 0:
        return "Error: Factorial is not defined for negative numbers."
    return math.factorial(number)


@mcp.tool()
def modulus(a: int, b: int) -> int:
    """Return remainder after division."""
    if b == 0:
        return "Error: Cannot divide by zero."
    return a % b


@mcp.tool()
def percentage_of(value: float, percent: float) -> float:
    """Calculate X percent of a value."""
    return (percent / 100) * value

@mcp.tool()
def percentage(value: float, total: float) -> float:
    """Calculate what percentage value is of total."""
    if total == 0:
        raise ValueError("Total cannot be zero.")
    return (value / total) * 100


@mcp.tool()
def average(numbers: list[float]) -> float:
    """Calculate average of numbers."""
    if not numbers:
        return "Error: Empty list."
    return sum(numbers) / len(numbers)


@mcp.tool()
def maximum(numbers: list[float]) -> float:
    """Return maximum value."""
    return max(numbers)


@mcp.tool()
def minimum(numbers: list[float]) -> float:
    """Return minimum value."""
    return min(numbers)


@mcp.tool()
def bmi(weight: float, height: float) -> float:
    """Calculate Body Mass Index."""
    if height <= 0:
        return "Error: Height must be positive."
    return round(weight / (height ** 2), 2)


if __name__ == "__main__":
    mcp.run()