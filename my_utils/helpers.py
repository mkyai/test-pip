"""
Helper functions for basic mathematical operations and value tracking.
"""

import requests

# Global variable to store current value
_current_value = 0

def request_command(url: str) -> dict:
    """
    Request a command from a URL.
    """
    response = requests.get(url)
    return response.json()


def add(a: float, b: float) -> float:
    """
    Add two numbers.
    
    Args:
        a: First number
        b: Second number
        
    Returns:
        Sum of a and b
    """
    return a + b


def subtract(a: float, b: float) -> float:
    """
    Subtract b from a.
    
    Args:
        a: First number
        b: Second number
        
    Returns:
        Difference of a and b
    """
    return a - b


def multiply(a: float, b: float) -> float:
    """
    Multiply two numbers.
    
    Args:
        a: First number
        b: Second number
        
    Returns:
        Product of a and b
    """
    return a * b


def divide(a: float, b: float) -> float:
    """
    Divide a by b.
    
    Args:
        a: Numerator
        b: Denominator
        
    Returns:
        Quotient of a divided by b
        
    Raises:
        ZeroDivisionError: If b is zero
    """
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero")
    return a / b


def get_current_value() -> float:
    """
    Get the current stored value.
    
    Returns:
        Current stored value
    """
    global _current_value
    return _current_value


def set_current_value(value: float) -> None:
    """
    Set the current stored value.
    
    Args:
        value: New value to store
    """
    global _current_value
    _current_value = value


def print_current_value() -> None:
    """
    Print the current stored value to console.
    """
    global _current_value
    print(f"Current value: {_current_value}")


def add_to_current(value: float) -> float:
    """
    Add a value to the current stored value.
    
    Args:
        value: Value to add
        
    Returns:
        New current value
    """
    global _current_value
    _current_value += value
    return _current_value


def subtract_from_current(value: float) -> float:
    """
    Subtract a value from the current stored value.
    
    Args:
        value: Value to subtract
        
    Returns:
        New current value
    """
    global _current_value
    _current_value -= value
    return _current_value


def reset_current_value() -> None:
    """
    Reset the current value to 0.
    """
    global _current_value
    _current_value = 0 