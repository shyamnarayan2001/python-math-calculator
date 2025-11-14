"""Python Math Calculator

A simple calculator module for basic mathematical operations.
"""

class Calculator:
    """Calculator class for performing basic math operations."""
    
    def __init__(self):
        """Initialize the calculator."""
        self.result = 0
    
    def add(self, a, b):
        """Add two numbers.
        
        Args:
            a (float): First number
            b (float): Second number
            
        Returns:
            float: Sum of a and b
        """
        self.result = a + b
        return self.result
    
    def subtract(self, a, b):
        """Subtract two numbers.
        
        Args:
            a (float): First number
            b (float): Second number
            
        Returns:
            float: Difference of a and b
        """
        self.result = a - b
        return self.result
    
    def multiply(self, a, b):
        """Multiply two numbers.
        
        Args:
            a (float): First number
            b (float): Second number
            
        Returns:
            float: Product of a and b
        """
        self.result = a * b
        return self.result
    
    def divide(self, a, b):
        """Divide two numbers.
        
        Args:
            a (float): Numerator
            b (float): Denominator
            
        Returns:
            float: Quotient of a and b
            
        Raises:
            ValueError: If b is zero
        """
        if b == 0:
            raise ValueError("Cannot divide by zero")
        self.result = a / b
        return self.result


if __name__ == "__main__":
    # Example usage
    calc = Calculator()
    print(f"10 + 5 = {calc.add(10, 5)}")
    print(f"10 - 5 = {calc.subtract(10, 5)}")
    print(f"10 * 5 = {calc.multiply(10, 5)}")
    print(f"10 / 5 = {calc.divide(10, 5)}")
