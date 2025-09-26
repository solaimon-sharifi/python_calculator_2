"""
High-level calculator interface.

Provides:
- module function: calculate(a, b, op)
- class: Calculator with memory and operation methods
"""

from typing import Callable, Dict
from .operations import add, subtract, multiply, divide

# Map operators to functions
OPS: Dict[str, Callable[[float, float], float]] = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide,
}

def calculate(a: float, b: float, op: str) -> float:
    """Compute a (op) b using '+', '-', '*', '/'. Raises ValueError for invalid ops."""
    if op not in OPS:
        raise ValueError(f"Unsupported operator: {op!r}. Choose from {', '.join(OPS)}")
    return OPS[op](a, b)

class Calculator:
    """Calculator with simple memory and operations."""

    def __init__(self) -> None:
        self._memory: float = 0  # tests expect memory to start at 0

    # memory API
    def memory_store(self, value: float) -> None:
        self._memory = value

    def memory_recall(self) -> float:
        return self._memory

    def memory_clear(self) -> None:
        self._memory = 0

    # operation entry points
    def calculate(self, a: float, b: float, op: str) -> float:
        return calculate(a, b, op)

    # Optional direct wrappers (if tests ever call calculator.add(...))
    def add(self, a: float, b: float) -> float: return add(a, b)
    def subtract(self, a: float, b: float) -> float: return subtract(a, b)
    def multiply(self, a: float, b: float) -> float: return multiply(a, b)
    def divide(self, a: float, b: float) -> float: return divide(a, b)

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="Tiny calculator CLI")
    parser.add_argument("a", type=float, help="First number")
    parser.add_argument("op", choices=list(OPS.keys()), help="Operator (+, -, *, /)")
    parser.add_argument("b", type=float, help="Second number")
    args = parser.parse_args()
    print(calculate(args.a, args.b, args.op))

# Add to imports in calculator.py
from .scientific import square_root, power

# Add these methods to the Calculator class
def square_root(self, x):
    """Calculate the square root of x."""
    return square_root(x)

def power(self, base, exponent):
    """Calculate base raised to the power of exponent."""
    return power(base, exponent)

    # Add to imports in calculator.py
from .scientific import square_root, power

# Add these methods to the Calculator class
def square_root(self, x):
    """Calculate the square root of x."""
    return square_root(x)

def power(self, base, exponent):
    """Calculate base raised to the power of exponent."""
    return power(base, exponent)

    def memory_add(self, value):
    """
    Add a value to the memory.
    
    Args:
        value: Value to add to memory
    """
    self.memory += value

def memory_subtract(self, value):
    """
    Subtract a value from the memory.
    
    Args:
        value: Value to subtract from memory
    """
    self.memory -= valuegit add src/calculator/calculator.py
git commit -m "feat: add memory_add and memory_subtract functions"

# --- memory arithmetic ---
def memory_add(self, value: float) -> float:
    """Add value to memory and return the new memory value."""
    self._memory += value
    return self._memory

def memory_subtract(self, value: float) -> float:
    """Subtract value from memory and return the new memory value."""
    self._memory -= value
    return self._memory
