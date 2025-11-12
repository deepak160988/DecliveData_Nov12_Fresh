#!/usr/bin/env python3
"""
Stock Delivery Data Analysis
This script identifies the stock with the highest delivery percentage
and retrieves its complete delivery data.
"""

from typing import List, Dict, Optional


class StockDelivery:
    """Represents delivery data for a stock."""
    
    def __init__(self, symbol: str, name: str, delivered_qty: int, total_qty: int):
        """
        Initialize StockDelivery object.
        
        Args:
            symbol: Stock symbol (e.g., 'AAPL', 'RELIANCE')
            name: Company name
            delivered_qty: Quantity of stocks delivered
            total_qty: Total quantity of stocks
        """
        self.symbol = symbol
        self.name = name
        self.delivered_qty = delivered_qty
        self.total_qty = total_qty
        self.delivery_percentage = self._calculate_delivery_percentage()
    
    def _calculate_delivery_percentage(self) -> float:
        """Calculate delivery percentage."""
        if self.total_qty == 0:
            return 0.0
        return (self.delivered_qty / self.total_qty) * 100
    
    def __str__(self) -> str:
        """String representation of stock delivery data."""
        return (f"Symbol: {self.symbol}\n"
                f"Name: {self.name}\n"
                f"Delivered Quantity: {self.delivered_qty:,}\n"
                f"Total Quantity: {self.total_qty:,}\n"
                f"Delivery Percentage: {self.delivery_percentage:.2f}%")
    
    def to_dict(self) -> Dict:
        """Convert to dictionary format."""
        return {
            'symbol': self.symbol,
            'name': self.name,
            'delivered_qty': self.delivered_qty,
            'total_qty': self.total_qty,
            'delivery_percentage': round(self.delivery_percentage, 2)
        }


def get_stock_with_highest_delivery_percentage(stocks: List[StockDelivery]) -> Optional[StockDelivery]:
    """
    Find the stock with the highest delivery percentage.
    
    Args:
        stocks: List of StockDelivery objects
        
    Returns:
        StockDelivery object with highest delivery percentage, or None if list is empty
    """
    if not stocks:
        return None
    
    return max(stocks, key=lambda stock: stock.delivery_percentage)


def load_sample_data() -> List[StockDelivery]:
    """
    Load sample stock delivery data.
    In a real application, this would fetch data from a database or API.
    
    Returns:
        List of StockDelivery objects
    """
    sample_data = [
        StockDelivery("RELIANCE", "Reliance Industries Ltd", 1500000, 2000000),
        StockDelivery("TCS", "Tata Consultancy Services", 850000, 1000000),
        StockDelivery("INFY", "Infosys Ltd", 920000, 1200000),
        StockDelivery("HDFC", "HDFC Bank Ltd", 780000, 950000),
        StockDelivery("ICICI", "ICICI Bank Ltd", 650000, 800000),
        StockDelivery("WIPRO", "Wipro Ltd", 540000, 750000),
        StockDelivery("ITC", "ITC Ltd", 1100000, 1250000),
        StockDelivery("BHARTI", "Bharti Airtel Ltd", 430000, 500000),
    ]
    return sample_data


def main():
    """Main function to demonstrate the functionality."""
    print("=" * 60)
    print("Stock Delivery Data Analysis")
    print("=" * 60)
    print()
    
    # Load stock data
    stocks = load_sample_data()
    
    print(f"Total stocks analyzed: {len(stocks)}")
    print()
    
    # Display all stocks with their delivery percentages
    print("All Stocks:")
    print("-" * 60)
    for stock in sorted(stocks, key=lambda s: s.delivery_percentage, reverse=True):
        print(f"{stock.symbol:10} | {stock.name:30} | {stock.delivery_percentage:6.2f}%")
    print()
    
    # Find stock with highest delivery percentage
    highest_delivery_stock = get_stock_with_highest_delivery_percentage(stocks)
    
    if highest_delivery_stock:
        print("=" * 60)
        print("STOCK WITH HIGHEST DELIVERY PERCENTAGE")
        print("=" * 60)
        print()
        print(highest_delivery_stock)
        print()
        print("=" * 60)
    else:
        print("No stock data available.")


if __name__ == "__main__":
    main()
