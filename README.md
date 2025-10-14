# Simple Python Calculator

A calculator project with both web and command-line interfaces that perform basic arithmetic operations. This project was built by a 3-member team as a learning exercise.

## Features

- **Two interfaces**: Web UI and CLI
- Basic arithmetic operations: addition, subtraction, multiplication, division
- Error handling for invalid inputs and division by zero
- Continuous operation until user chooses to quit (CLI version)
- Comprehensive test suite using pytest
- Beautiful, colorful web interface with gradient design

## Setup and Installation

### 1. Clone the repository

```bash
git clone <your-repo-url>
cd calculator-python
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the virtual environment

**On Windows:**

```bash
.venv\Scripts\activate
```

**On macOS/Linux:**

```bash
source .venv/bin/activate
```

### 4. Install dependencies

```bash
pip install pytest
```

## Usage

### Running the Web Calculator

Simply open `index.html` in your browser:

1. **Option 1**: Double-click `index.html` in your file explorer
2. **Option 2**: Right-click `index.html` → Open with → Your browser
3. **Option 3**: Use Python's built-in server:
   ```bash
   python -m http.server 8000
   # Then visit: http://localhost:8000
   ```

### Running the CLI Calculator

```bash
python main.py
```

The calculator will prompt you to:

1. Enter the first number (or 'q'/'quit' to exit)
2. Enter an operator (+, -, \*, /)
3. Enter the second number

The result will be displayed, and you can continue with more calculations.

### Example Session

```
Simple Python Calculator
Enter 'q' or 'quit' as the first number to exit
----------------------------------------
Enter first number: 10
Enter operator (+, -, *, /): +
Enter second number: 5
Result: 10.0 + 5.0 = 15.0
----------------------------------------
Enter first number: q
Goodbye!
```

## Running Tests

To run the test suite:

```bash
pytest -q
```

For more verbose output:

```bash
pytest -v
```

## Project Structure

```
calculator-python/
├── index.html              # Web calculator with colorful UI
├── main.py                 # CLI calculator application
├── tests/
│   └── test_calculator.py  # Test suite for CLI calculator
├── README.md               # This file
├── .gitignore              # Git ignore file
└── LICENSE                 # License file
```

## Error Handling

- **Invalid number input**: The program will ask you to re-enter a valid number
- **Invalid operator**: The program will ask you to enter a valid operator (+, -, \*, /)
- **Division by zero**: Displays "Cannot divide by zero" and continues to the next calculation

## Contributing

Feel free to submit issues and enhancement requests!

## License

This project is licensed under the terms specified in the LICENSE file.
