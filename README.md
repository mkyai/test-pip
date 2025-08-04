# My Utils Package

A simple Python utility package with basic mathematical operations and value tracking functionality.

## Features

- Basic mathematical operations (add, subtract, multiply, divide)
- Value tracking with get/set/print operations
- Simple and easy to use API
- Type hints for better IDE support

## Installation

### From PyPI (when published)
```bash
pip install my-utils
```

### From local development
```bash
# Clone the repository
git clone <your-repo-url>
cd my-utils

# Install in development mode
pip install -e .
```

### Using requirements.txt
```bash
# Install all dependencies (including development)
pip install -r requirements.txt

# Install only development dependencies
pip install -r requirements-dev.txt
```

## Usage

### Basic Mathematical Operations

```python
from my_utils import add, subtract, multiply, divide

# Addition
result = add(5, 3)  # Returns 8.0

# Subtraction
result = subtract(10, 4)  # Returns 6.0

# Multiplication
result = multiply(6, 7)  # Returns 42.0

# Division
result = divide(20, 5)  # Returns 4.0
```

### Value Tracking

```python
from my_utils import (
    set_current_value, 
    get_current_value, 
    print_current_value,
    add_to_current,
    subtract_from_current,
    reset_current_value
)

# Set initial value
set_current_value(10)

# Get current value
value = get_current_value()  # Returns 10.0

# Print current value
print_current_value()  # Prints: "Current value: 10.0"

# Add to current value
add_to_current(5)  # Current value becomes 15.0

# Subtract from current value
subtract_from_current(3)  # Current value becomes 12.0

# Reset to zero
reset_current_value()  # Current value becomes 0.0
```

### Complete Example

```python
from my_utils import *

# Basic operations
print(f"5 + 3 = {add(5, 3)}")
print(f"10 - 4 = {subtract(10, 4)}")
print(f"6 * 7 = {multiply(6, 7)}")
print(f"20 / 5 = {divide(20, 5)}")

# Value tracking
set_current_value(100)
print_current_value()

add_to_current(50)
print_current_value()

subtract_from_current(25)
print_current_value()

reset_current_value()
print_current_value()
```

## Development

### Setup Development Environment

```bash
# Install development dependencies
pip install -e ".[dev]"
```

### Dependency Management

This package uses multiple approaches for dependency management:

1. **pyproject.toml** (Recommended for packages):
   - Runtime dependencies are defined in `[project.dependencies]`
   - Development dependencies are defined in `[project.optional-dependencies.dev]`
   - This is the modern standard for Python packages

2. **requirements.txt**:
   - Contains all dependencies (runtime + development)
   - Useful for quick setup and deployment

3. **requirements-dev.txt**:
   - Contains only development dependencies
   - Useful for CI/CD pipelines

#### Adding New Dependencies

**For runtime dependencies:**
```bash
# Add to pyproject.toml [project.dependencies]
# Then install with:
pip install -e .
```

**For development dependencies:**
```bash
# Add to pyproject.toml [project.optional-dependencies.dev]
# Then install with:
pip install -e ".[dev]"
```

**For requirements.txt:**
```bash
# Add to requirements.txt
# Then install with:
pip install -r requirements.txt
```

### Running Tests

```bash
pytest
```

### Code Formatting

```bash
black .
```

### Type Checking

```bash
mypy my_utils/
```

## Project Structure

```
my-utils/
├── my_utils/
│   ├── __init__.py      # Package initialization and exports
│   └── helpers.py       # Core utility functions
├── pyproject.toml       # Package configuration
├── README.md           # This file
└── LICENSE             # MIT License
```

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests for new functionality
5. Run the test suite
6. Submit a pull request

## Version History

- 0.1.0: Initial release with basic mathematical operations and value tracking
