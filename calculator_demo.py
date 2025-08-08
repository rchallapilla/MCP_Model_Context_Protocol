#!/usr/bin/env python3
"""
Scientific Calculator Demo
Showcases various features of the scientific calculator MCP tool
"""

import math

def scientific_calculator(expression: str) -> str:
    """Evaluate mathematical expressions including scientific functions."""
    # Define safe mathematical functions
    safe_dict = {
        'sin': math.sin, 'cos': math.cos, 'tan': math.tan,
        'asin': math.asin, 'acos': math.acos, 'atan': math.atan,
        'sinh': math.sinh, 'cosh': math.cosh, 'tanh': math.tanh,
        'log': math.log, 'log10': math.log10, 'ln': math.log,
        'sqrt': math.sqrt, 'cbrt': lambda x: x**(1/3),
        'abs': abs, 'round': round, 'floor': math.floor, 'ceil': math.ceil,
        'pi': math.pi, 'e': math.e,
        'exp': math.exp, 'pow': pow
    }
    
    try:
        # Replace common mathematical notations
        expression = expression.replace('^', '**')
        expression = expression.replace('×', '*')
        expression = expression.replace('÷', '/')
        
        # Evaluate the expression safely
        result = eval(expression, {"__builtins__": {}}, safe_dict)
        
        # Format the result appropriately
        if isinstance(result, (int, float)):
            if result == int(result):
                return f"Result: {int(result)}"
            else:
                return f"Result: {result:.6f}"
        else:
            return f"Result: {result}"
            
    except ZeroDivisionError:
        return "Error: Division by zero"
    except ValueError as e:
        return f"Error: Invalid mathematical operation - {str(e)}"
    except SyntaxError:
        return "Error: Invalid mathematical expression syntax"
    except Exception as e:
        return f"Error: {str(e)}"

def run_demo():
    """Run a comprehensive demo of the scientific calculator"""
    print("🧮 Scientific Calculator MCP Tool Demo")
    print("=" * 50)
    
    # Demo categories with examples
    demos = {
        "Basic Arithmetic": [
            ("2 + 3 * 4", "Order of operations"),
            ("(2 + 3) * 4", "Parentheses grouping"),
            ("17 % 5", "Modulo operation"),
            ("2 ** 8", "Exponentiation"),
        ],
        "Scientific Functions": [
            ("sin(pi/2)", "Sine of 90 degrees"),
            ("cos(pi)", "Cosine of 180 degrees"),
            ("tan(pi/4)", "Tangent of 45 degrees"),
            ("sqrt(16)", "Square root"),
            ("cbrt(27)", "Cube root"),
        ],
        "Logarithmic Functions": [
            ("log10(100)", "Base-10 logarithm"),
            ("ln(e)", "Natural logarithm of e"),
            ("log(1000, 10)", "Logarithm with base 10"),
        ],
        "Mathematical Constants": [
            ("pi", "Value of π"),
            ("e", "Value of Euler's number"),
            ("2 * pi", "Circumference of unit circle"),
            ("e ** 2", "e squared"),
        ],
        "Complex Expressions": [
            ("sin(pi/2) + cos(0)", "Combined trigonometric functions"),
            ("sqrt(16) + 2**3", "Mixed operations"),
            ("log10(100) * sqrt(9)", "Logarithm and square root"),
            ("abs(-5) + abs(3)", "Absolute values"),
        ],
        "Symbol Replacement": [
            ("2^3", "Power using ^ symbol"),
            ("10×5", "Multiplication using × symbol"),
            ("20÷4", "Division using ÷ symbol"),
        ],
        "Error Handling": [
            ("1 / 0", "Division by zero"),
            ("sqrt(-1)", "Square root of negative number"),
            ("log(-1)", "Logarithm of negative number"),
        ],
        "Edge Cases": [
            ("0", "Zero"),
            ("-1", "Negative one"),
            ("sin(pi)", "Sine of π (should be 0)"),
            ("cos(pi/2)", "Cosine of π/2 (should be 0)"),
        ]
    }
    
    for category, examples in demos.items():
        print(f"\n📊 {category}")
        print("-" * 30)
        
        for expression, description in examples:
            result = scientific_calculator(expression)
            print(f"Expression: {expression}")
            print(f"Description: {description}")
            print(f"Result: {result}")
            print()
    
    print("=" * 50)
    print("🎉 Demo completed! The scientific calculator is ready for use.")
    print("\n💡 Try using it through Cursor with expressions like:")
    print("   - '2 + 3 * 4'")
    print("   - 'sin(pi/2)'")
    print("   - 'sqrt(16) + log10(100)'")
    print("   - 'abs(-5) * round(3.6)'")

if __name__ == "__main__":
    run_demo() 