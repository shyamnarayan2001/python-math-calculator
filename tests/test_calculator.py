"""Unit tests for the Calculator class."""

import pytest
from calculator import Calculator


class TestCalculator:
    """Test cases for Calculator class."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.calc = Calculator()
    
    def test_add(self):
        """Test addition operation."""
        assert self.calc.add(5, 3) == 8
        assert self.calc.add(-1, 1) == 0
        assert self.calc.add(0, 0) == 0
    
    def test_subtract(self):
        """Test subtraction operation."""
        assert self.calc.subtract(10, 5) == 5
        assert self.calc.subtract(5, 10) == -5
        assert self.calc.subtract(0, 0) == 0
    
    def test_multiply(self):
        """Test multiplication operation."""
        assert self.calc.multiply(4, 5) == 20
        assert self.calc.multiply(-2, 3) == -6
        assert self.calc.multiply(0, 10) == 0
    
    def test_divide(self):
        """Test division operation."""
        assert self.calc.divide(10, 2) == 5
        assert self.calc.divide(9, 3) == 3
        assert self.calc.divide(1, 2) == 0.5
    
    def test_divide_by_zero(self):
        """Test division by zero raises ValueError."""
        with pytest.raises(ValueError, match="Cannot divide by zero"):
            self.calc.divide(10, 0)
    
    def test_result_storage(self):
        """Test that result is stored correctly."""
        self.calc.add(5, 3)
        assert self.calc.result == 8
        
        self.calc.multiply(2, 4)
        assert self.calc.result == 8
