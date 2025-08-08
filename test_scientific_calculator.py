#!/usr/bin/env python3
"""
Test cases for the scientific calculator MCP tool
"""

import unittest
import sys
import os

# Add the current directory to the path so we can import the server module
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from server import scientific_calculator

class TestScientificCalculator(unittest.TestCase):
    
    def test_basic_arithmetic(self):
        """Test basic arithmetic operations"""
        test_cases = [
            ("2 + 3", "Result: 5"),
            ("10 - 4", "Result: 6"),
            ("6 * 7", "Result: 42"),
            ("15 / 3", "Result: 5.0"),
            ("17 % 5", "Result: 2"),
            ("2 ** 3", "Result: 8"),
            ("2 + 3 * 4", "Result: 14"),  # Order of operations
            ("(2 + 3) * 4", "Result: 20"),  # Parentheses
        ]
        
        for expression, expected in test_cases:
            with self.subTest(expression=expression):
                result = scientific_calculator(expression)
                self.assertEqual(result, expected)
    
    def test_scientific_functions(self):
        """Test scientific functions"""
        test_cases = [
            ("sin(0)", "Result: 0.0"),
            ("cos(0)", "Result: 1.0"),
            ("tan(0)", "Result: 0.0"),
            ("sin(pi/2)", "Result: 1.0"),
            ("cos(pi)", "Result: -1.0"),
            ("sqrt(16)", "Result: 4.0"),
            ("sqrt(2)", "Result: 1.414214"),
            ("cbrt(27)", "Result: 3.0"),
            ("abs(-5)", "Result: 5"),
            ("abs(3.14)", "Result: 3.14"),
        ]
        
        for expression, expected in test_cases:
            with self.subTest(expression=expression):
                result = scientific_calculator(expression)
                self.assertEqual(result, expected)
    
    def test_logarithmic_functions(self):
        """Test logarithmic functions"""
        test_cases = [
            ("log10(100)", "Result: 2.0"),
            ("log10(1000)", "Result: 3.0"),
            ("ln(e)", "Result: 1.0"),
            ("log(100, 10)", "Result: 2.0"),
        ]
        
        for expression, expected in test_cases:
            with self.subTest(expression=expression):
                result = scientific_calculator(expression)
                self.assertEqual(result, expected)
    
    def test_constants(self):
        """Test mathematical constants"""
        test_cases = [
            ("pi", "Result: 3.141593"),
            ("e", "Result: 2.718282"),
            ("2 * pi", "Result: 6.283185"),
            ("e ** 2", "Result: 7.389056"),
        ]
        
        for expression, expected in test_cases:
            with self.subTest(expression=expression):
                result = scientific_calculator(expression)
                self.assertEqual(result, expected)
    
    def test_rounding_functions(self):
        """Test rounding functions"""
        test_cases = [
            ("round(3.6)", "Result: 4"),
            ("floor(3.9)", "Result: 3"),
            ("ceil(3.1)", "Result: 4"),
            ("round(3.14159, 2)", "Result: 3.14"),
        ]
        
        for expression, expected in test_cases:
            with self.subTest(expression=expression):
                result = scientific_calculator(expression)
                self.assertEqual(result, expected)
    
    def test_complex_expressions(self):
        """Test complex mathematical expressions"""
        test_cases = [
            ("sin(pi/2) + cos(0)", "Result: 2.0"),
            ("sqrt(16) + 2**3", "Result: 12.0"),
            ("log10(100) * sqrt(9)", "Result: 6.0"),
            ("abs(-5) + abs(3)", "Result: 8"),
            ("(2 + 3) * (4 + 1)", "Result: 25"),
        ]
        
        for expression, expected in test_cases:
            with self.subTest(expression=expression):
                result = scientific_calculator(expression)
                self.assertEqual(result, expected)
    
    def test_symbol_replacement(self):
        """Test that mathematical symbols are properly replaced"""
        test_cases = [
            ("2^3", "Result: 8"),  # ^ should become **
            ("10×5", "Result: 50"),  # × should become *
            ("20÷4", "Result: 5.0"),  # ÷ should become /
        ]
        
        for expression, expected in test_cases:
            with self.subTest(expression=expression):
                result = scientific_calculator(expression)
                self.assertEqual(result, expected)
    
    def test_error_handling(self):
        """Test error handling for invalid expressions"""
        test_cases = [
            ("1 / 0", "Error: Division by zero"),
            ("sqrt(-1)", "Error: Invalid mathematical operation - math domain error"),
            ("log(-1)", "Error: Invalid mathematical operation - math domain error"),
            ("invalid_expression", "Error: Invalid mathematical expression syntax"),
            ("sin(", "Error: Invalid mathematical expression syntax"),
            ("2 +", "Error: Invalid mathematical expression syntax"),
        ]
        
        for expression, expected in test_cases:
            with self.subTest(expression=expression):
                result = scientific_calculator(expression)
                self.assertEqual(result, expected)
    
    def test_edge_cases(self):
        """Test edge cases and boundary conditions"""
        test_cases = [
            ("0", "Result: 0"),
            ("1", "Result: 1"),
            ("-1", "Result: -1"),
            ("0.0", "Result: 0.0"),
            ("1.0", "Result: 1.0"),
            ("sin(pi)", "Result: 0.0"),
            ("cos(pi/2)", "Result: 0.0"),
            ("tan(pi)", "Result: 0.0"),
        ]
        
        for expression, expected in test_cases:
            with self.subTest(expression=expression):
                result = scientific_calculator(expression)
                self.assertEqual(result, expected)
    
    def test_floating_point_precision(self):
        """Test floating point precision handling"""
        test_cases = [
            ("3.14159", "Result: 3.14159"),
            ("2.71828", "Result: 2.71828"),
            ("1.0 + 2.0", "Result: 3.0"),
            ("0.1 + 0.2", "Result: 0.300000"),  # Note: floating point precision
        ]
        
        for expression, expected in test_cases:
            with self.subTest(expression=expression):
                result = scientific_calculator(expression)
                self.assertEqual(result, expected)

def run_manual_tests():
    """Run some manual tests and print results"""
    print("Running manual tests for scientific calculator...")
    print("=" * 50)
    
    test_expressions = [
        "2 + 3 * 4",
        "sin(pi/2)",
        "log10(100)",
        "sqrt(16)",
        "2**3 + cos(0)",
        "abs(-5)",
        "round(3.6)",
        "pi * 2",
        "e ** 2",
        "1 / 0",  # Should error
        "sqrt(-1)",  # Should error
    ]
    
    for expr in test_expressions:
        result = scientific_calculator(expr)
        print(f"Expression: {expr}")
        print(f"Result: {result}")
        print("-" * 30)

if __name__ == "__main__":
    # Run unit tests
    print("Running unit tests...")
    unittest.main(verbosity=2, exit=False)
    
    print("\n" + "="*50 + "\n")
    
    # Run manual tests
    run_manual_tests() 