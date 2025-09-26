"""Tests for the Calculator class."""
import pytest
from calculator.calculator import Calculator

@pytest.fixture
def calculator():
    return Calculator()

def test_calculator_initialization(calculator):
    assert calculator.memory_recall() == 0

def test_calculator_operations(calculator):
    # using the instance calculate method
    assert calculator.calculate(1, 2, "+") == 3
    assert calculator.calculate(5, 3, "-") == 2
    assert calculator.calculate(2, 4, "*") == 8
    assert calculator.calculate(10, 2, "/") == 5

def test_memory_store_and_recall(calculator):
    calculator.memory_store(5)
    assert calculator.memory_recall() == 5

def test_memory_clear(calculator):
    calculator.memory_store(5)
    calculator.memory_clear()
    assert calculator.memory_recall() == 0

