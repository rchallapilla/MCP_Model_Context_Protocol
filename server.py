from dotenv import load_dotenv
from mcp.server.fastmcp import FastMCP
from tavily import TavilyClient
import os
import math
from dice_roller import DiceRoller

load_dotenv()

mcp = FastMCP("mcp-server")
client = TavilyClient(os.getenv("TAVILY_API_KEY"))

@mcp.tool()
def web_search(query: str) -> str:
    """Search the web for information about the given query"""
    search_results = client.get_search_context(query=query)
    return search_results

@mcp.tool()
def roll_dice(notation: str, num_rolls: int = 1) -> str:
    """Roll the dice with the given notation"""
    roller = DiceRoller(notation, num_rolls)
    return str(roller)

"""
Add your own tool here, and then use it through Cursor!
"""
@mcp.tool()
def scientific_calculator(expression: str) -> str:
    """Evaluate mathematical expressions including scientific functions.
    
    Supports:
    - Basic arithmetic: +, -, *, /, **, %
    - Scientific functions: sin, cos, tan, asin, acos, atan, sinh, cosh, tanh
    - Logarithmic functions: log, log10, ln
    - Constants: pi, e
    - Power functions: sqrt, cbrt
    - Absolute value: abs
    - Rounding: round, floor, ceil
    
    Examples:
    - "2 + 3 * 4"
    - "sin(pi/2)"
    - "log10(100)"
    - "sqrt(16)"
    - "2**3 + cos(0)"
    """
    import re
    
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

if __name__ == "__main__":
    mcp.run(transport="stdio")