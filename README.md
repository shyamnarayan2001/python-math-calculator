# Python Math Calculator

A Python-based calculator for performing basic mathematical operations.

## Features

- **Addition**: Add two numbers
- **Subtraction**: Subtract two numbers
- **Multiplication**: Multiply two numbers
- **Division**: Divide two numbers (with zero division error handling)

## Installation

Clone the repository:

```bash
git clone https://github.com/shyamnarayan2001/python-math-calculator.git
cd python-math-calculator
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Usage

```python
from calculator import Calculator

calc = Calculator()

# Perform operations
result = calc.add(10, 5)      # 15
result = calc.subtract(10, 5)  # 5
result = calc.multiply(10, 5)  # 50
result = calc.divide(10, 5)    # 2.0
```

## Running Tests

Run the test suite using pytest:

```bash
pytest tests/
```

Run tests with coverage:

```bash
pytest --cov=calculator tests/
```

## Development

This project uses:
- **pytest** for testing
- **flake8** for linting
- **black** for code formatting

## Project Structure

```
python-math-calculator/
├── calculator.py          # Main calculator module
├── tests/
│   ├── __init__.py
│   └── test_calculator.py # Unit tests
├── requirements.txt       # Project dependencies
├── setup.py              # Package setup configuration
├── .gitignore           # Git ignore file
├── LICENSE              # MIT License
└── README.md            # This file
```

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.
