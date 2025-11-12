# DecliveData_Nov12_Fresh

A Python application to analyze stock delivery data and identify the stock with the highest delivery percentage.

## Overview

This project provides functionality to:
- Store and manage stock delivery information (delivered quantity vs total quantity)
- Calculate delivery percentages for each stock
- Identify the stock with the highest delivery percentage
- Display comprehensive delivery data

## Features

- **StockDelivery Class**: Object-oriented representation of stock delivery data
- **Automatic Percentage Calculation**: Delivery percentage is automatically calculated
- **Highest Delivery Finder**: Efficiently finds stock with highest delivery percentage
- **Formatted Output**: Clean, readable display of stock information
- **Sample Data**: Pre-loaded sample data for demonstration

## Installation

No external dependencies required. This project uses only Python standard library.

```bash
git clone https://github.com/deepak160988/DecliveData_Nov12_Fresh.git
cd DecliveData_Nov12_Fresh
```

## Usage

### Running the Main Script

```bash
python3 stock_delivery.py
```

This will:
1. Load sample stock delivery data
2. Display all stocks sorted by delivery percentage
3. Highlight the stock with the highest delivery percentage

### Example Output

```
============================================================
Stock Delivery Data Analysis
============================================================

Total stocks analyzed: 8

All Stocks:
------------------------------------------------------------
ITC        | ITC Ltd                        |  88.00%
BHARTI     | Bharti Airtel Ltd              |  86.00%
TCS        | Tata Consultancy Services      |  85.00%
...

============================================================
STOCK WITH HIGHEST DELIVERY PERCENTAGE
============================================================

Symbol: ITC
Name: ITC Ltd
Delivered Quantity: 1,100,000
Total Quantity: 1,250,000
Delivery Percentage: 88.00%

============================================================
```

### Using as a Library

```python
from stock_delivery import StockDelivery, get_stock_with_highest_delivery_percentage

# Create stock objects
stocks = [
    StockDelivery("AAPL", "Apple Inc", 800, 1000),
    StockDelivery("GOOGL", "Alphabet Inc", 950, 1000),
]

# Find highest delivery percentage
highest = get_stock_with_highest_delivery_percentage(stocks)
print(f"Highest delivery: {highest.symbol} - {highest.delivery_percentage}%")

# Get stock data as dictionary
stock_dict = highest.to_dict()
```

## Testing

Run the test suite:

```bash
python3 -m unittest test_stock_delivery.py -v
```

All tests should pass:
- Delivery percentage calculation tests
- Edge case handling (zero quantities, empty lists)
- String representation tests
- Dictionary conversion tests

## Project Structure

```
DecliveData_Nov12_Fresh/
├── README.md                  # This file
├── stock_delivery.py          # Main application code
└── test_stock_delivery.py     # Unit tests
```

## API Documentation

### StockDelivery Class

```python
StockDelivery(symbol: str, name: str, delivered_qty: int, total_qty: int)
```

**Attributes:**
- `symbol`: Stock ticker symbol
- `name`: Company name
- `delivered_qty`: Number of stocks delivered
- `total_qty`: Total number of stocks
- `delivery_percentage`: Calculated delivery percentage

**Methods:**
- `to_dict()`: Returns stock data as a dictionary
- `__str__()`: Returns formatted string representation

### Functions

```python
get_stock_with_highest_delivery_percentage(stocks: List[StockDelivery]) -> Optional[StockDelivery]
```

Finds and returns the stock with the highest delivery percentage from a list of stocks.

## Requirements

- Python 3.6 or higher
- No external dependencies

## License

This project is open source and available under the MIT License.
