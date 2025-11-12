#!/usr/bin/env python3
"""
Unit tests for stock_delivery.py
"""

import unittest
from stock_delivery import StockDelivery, get_stock_with_highest_delivery_percentage


class TestStockDelivery(unittest.TestCase):
    """Test cases for StockDelivery class."""
    
    def test_delivery_percentage_calculation(self):
        """Test that delivery percentage is calculated correctly."""
        stock = StockDelivery("TEST", "Test Company", 75, 100)
        self.assertEqual(stock.delivery_percentage, 75.0)
    
    def test_delivery_percentage_zero_total(self):
        """Test delivery percentage when total quantity is zero."""
        stock = StockDelivery("TEST", "Test Company", 0, 0)
        self.assertEqual(stock.delivery_percentage, 0.0)
    
    def test_delivery_percentage_full_delivery(self):
        """Test delivery percentage when all stocks are delivered."""
        stock = StockDelivery("TEST", "Test Company", 100, 100)
        self.assertEqual(stock.delivery_percentage, 100.0)
    
    def test_to_dict(self):
        """Test conversion to dictionary."""
        stock = StockDelivery("TEST", "Test Company", 80, 100)
        stock_dict = stock.to_dict()
        
        self.assertEqual(stock_dict['symbol'], "TEST")
        self.assertEqual(stock_dict['name'], "Test Company")
        self.assertEqual(stock_dict['delivered_qty'], 80)
        self.assertEqual(stock_dict['total_qty'], 100)
        self.assertEqual(stock_dict['delivery_percentage'], 80.0)
    
    def test_string_representation(self):
        """Test string representation of stock."""
        stock = StockDelivery("TEST", "Test Company", 50, 100)
        str_repr = str(stock)
        
        self.assertIn("TEST", str_repr)
        self.assertIn("Test Company", str_repr)
        self.assertIn("50", str_repr)
        self.assertIn("100", str_repr)
        self.assertIn("50.00%", str_repr)


class TestHighestDeliveryPercentage(unittest.TestCase):
    """Test cases for finding stock with highest delivery percentage."""
    
    def test_find_highest_delivery_percentage(self):
        """Test finding stock with highest delivery percentage."""
        stocks = [
            StockDelivery("STOCK1", "Company 1", 70, 100),
            StockDelivery("STOCK2", "Company 2", 90, 100),
            StockDelivery("STOCK3", "Company 3", 60, 100),
        ]
        
        highest = get_stock_with_highest_delivery_percentage(stocks)
        
        self.assertIsNotNone(highest)
        self.assertEqual(highest.symbol, "STOCK2")
        self.assertEqual(highest.delivery_percentage, 90.0)
    
    def test_empty_list(self):
        """Test with empty list of stocks."""
        highest = get_stock_with_highest_delivery_percentage([])
        self.assertIsNone(highest)
    
    def test_single_stock(self):
        """Test with single stock."""
        stocks = [StockDelivery("ONLY", "Only Company", 45, 100)]
        highest = get_stock_with_highest_delivery_percentage(stocks)
        
        self.assertIsNotNone(highest)
        self.assertEqual(highest.symbol, "ONLY")
    
    def test_multiple_stocks_same_percentage(self):
        """Test with multiple stocks having same delivery percentage."""
        stocks = [
            StockDelivery("STOCK1", "Company 1", 80, 100),
            StockDelivery("STOCK2", "Company 2", 80, 100),
        ]
        
        highest = get_stock_with_highest_delivery_percentage(stocks)
        
        self.assertIsNotNone(highest)
        self.assertEqual(highest.delivery_percentage, 80.0)
        # Should return one of them (either is valid)
        self.assertIn(highest.symbol, ["STOCK1", "STOCK2"])


if __name__ == "__main__":
    unittest.main()
