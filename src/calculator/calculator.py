"""
High-level calculator interface.

Provides:
- module function: calculate(a, b, op)
- class: Calculator with memory, arithmetic wrappers, and scientific methods
"""

from typing import Callable, Dict
from .operations import add, subtract, multiply, divide
from .scientific import square_root as _sqrt, power as _power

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
    """Calculator with simple memory, arithmetic, and scientific operations."""

    def __init__(self) -> None:
        # tests expect memory to start at 0
        self._memory: float = 0

    # ---------- memory API ----------
    def memory_store(self, value: float) -> None:
        """Store a value in memory."""
        self._memory = value

    def memory_recall(self) -> float:
        """Return the value currently in memory."""
        return self._memory

    def memory_clear(self) -> None:
        """Clear memory to 0."""
        self._memory = 0

    def memory_add(self, value: float) -> float:
        """Add value to memory and return the new memory value."""
        self._memory += value
        return self._memory

    def memory_subtract(self, value: float) -> float:
        """Subtract value from memory and return the new memory value."""
        self._memory -= value
        return self._memory

    # ---------- arithmetic ----------
    def calculate(self, a: float, b: float, op: str) -> float:
        """Instance wrapper around the module-level calculate()."""
        return calculate(a, b, op)

    # Optional direct wrappers
    def add(self, a: float, b: float) -> float:       # noqa: D401
        """Add two numbers."""
        return add(a, b)

    def subtract(self, a: float, b: float) -> float:  # noqa: D401
        """Subtract two numbers."""
        return subtract(a, b)

    def multiply(self, a: float, b: float) -> float:  # noqa: D401
        """Multiply two numbers."""
        return multiply(a, b)

    def divide(self, a: float, b: float) -> float:    # noqa: D401
        """Divide two numbers."""
        return divide(a, b)

    # ---------- scientific ----------
    def square_root(self, x: float) -> float:
        """Calculate the square root of x."""
        return _sqrt(x)

    def power(self, base: float, exponent: float) -> float:
        """Calculate base raised to the power of exponent."""
        return _power(base, exponent)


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

    class Calculator:
    """Calculator class to perform arithmetic operations."""
    
    def __init__(self):
        """Initialize calculator with memory set to 0 and empty display."""
        self.memory = 0
        self.display = "0"
    
    # Add this method
    def update_display(self, value):
        """Update the calculator display."""
        self.display = str(value)