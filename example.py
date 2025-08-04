#!/usr/bin/env python3
"""
Example script demonstrating how to use the my_utils package.
"""

from my_utils import (
    add, subtract, multiply, divide,
    set_current_value, get_current_value, print_current_value,
    add_to_current, subtract_from_current, reset_current_value
)


def main():
    """Main function demonstrating package usage."""
    print("=== My Utils Package Demo ===\n")
    
    # Basic mathematical operations
    print("1. Basic Mathematical Operations:")
    print(f"   add(5, 3) = {add(5, 3)}")
    print(f"   subtract(10, 4) = {subtract(10, 4)}")
    print(f"   multiply(6, 7) = {multiply(6, 7)}")
    print(f"   divide(20, 5) = {divide(20, 5)}")
    print()
    
    # Value tracking demonstration
    print("2. Value Tracking:")
    
    # Set initial value
    set_current_value(100)
    print("   Set current value to 100")
    print_current_value()
    
    # Add to current value
    add_to_current(50)
    print("   Added 50 to current value")
    print_current_value()
    
    # Subtract from current value
    subtract_from_current(25)
    print("   Subtracted 25 from current value")
    print_current_value()
    
    # Get current value programmatically
    current = get_current_value()
    print(f"   Retrieved current value: {current}")
    
    # Reset to zero
    reset_current_value()
    print("   Reset current value to zero")
    print_current_value()
    
    print("\n=== Demo Complete ===")


if __name__ == "__main__":
    main() 