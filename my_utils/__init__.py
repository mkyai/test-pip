"""
My Utils Package

A simple utility package with basic mathematical operations and value tracking.
"""

from .helpers import add, subtract, multiply, divide, get_current_value, set_current_value, print_current_value, request_command

__version__ = "0.1.0"
__author__ = "Your Name"
__email__ = "your.email@example.com"

__all__ = [
    "add",
    "subtract", 
    "multiply",
    "divide",
    "get_current_value",
    "set_current_value",
    "print_current_value",
    "request_command"
] 