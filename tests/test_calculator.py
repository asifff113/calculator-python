import pytest
import sys
import os

# Add the parent directory to the path so we can import main
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from main import add, subtract, multiply, divide

class TestCalculator:
    """Test cases for calculator functions."""
    
    def test_add_positive_numbers(self):
        """Test addition with positive numbers."""
        assert add(2, 3) == 5
        assert add(10, 15) == 25
        assert add(0.5, 0.3) == pytest.approx(0.8)
    
    def test_add_negative_numbers(self):
        """Test addition with negative numbers."""
        assert add(-2, -3) == -5
        assert add(-5, 3) == -2
        assert add(5, -3) == 2
    
    def test_subtract_positive_numbers(self):
        """Test subtraction with positive numbers."""
        assert subtract(5, 3) == 2
        assert subtract(10, 7) == 3
        assert subtract(0.8, 0.3) == pytest.approx(0.5)
    
    def test_subtract_negative_numbers(self):
        """Test subtraction with negative numbers."""
        assert subtract(-5, -3) == -2
        assert subtract(-5, 3) == -8
        assert subtract(5, -3) == 8
    
    def test_multiply_positive_numbers(self):
        """Test multiplication with positive numbers."""
        assert multiply(2, 3) == 6
        assert multiply(4, 5) == 20
        assert multiply(0.5, 4) == pytest.approx(2.0)
    
    def test_multiply_negative_numbers(self):
        """Test multiplication with negative numbers."""
        assert multiply(-2, 3) == -6
        assert multiply(-2, -3) == 6
        assert multiply(0, 5) == 0
    
    def test_divide_positive_numbers(self):
        """Test division with positive numbers."""
        assert divide(6, 2) == 3
        assert divide(15, 3) == 5
        assert divide(1, 4) == 0.25
    
    def test_divide_negative_numbers(self):
        """Test division with negative numbers."""
        assert divide(-6, 2) == -3
        assert divide(-6, -2) == 3
        assert divide(6, -2) == -3
    
    def test_divide_by_zero_raises_error(self):
        """Test that division by zero raises ZeroDivisionError."""
        with pytest.raises(ZeroDivisionError, match="Cannot divide by zero"):
            divide(5, 0)
        
        with pytest.raises(ZeroDivisionError, match="Cannot divide by zero"):
            divide(-10, 0)
        
        with pytest.raises(ZeroDivisionError, match="Cannot divide by zero"):
            divide(0, 0)
    
    def test_edge_cases(self):
        """Test edge cases."""
        assert add(0, 0) == 0
        assert subtract(0, 0) == 0
        assert multiply(0, 100) == 0
        assert multiply(1, 999) == 999
        assert divide(0, 5) == 0