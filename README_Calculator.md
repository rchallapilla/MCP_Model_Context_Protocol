# Scientific Calculator MCP Tool

A comprehensive scientific calculator implemented as an MCP (Model Context Protocol) tool for use with Cursor and other MCP-compatible applications.

## Features

### Basic Arithmetic
- Addition, subtraction, multiplication, division
- Exponentiation (`**` or `^`)
- Modulo (`%`)
- Order of operations support
- Parentheses grouping

### Scientific Functions
- **Trigonometric**: `sin`, `cos`, `tan`, `asin`, `acos`, `atan`
- **Hyperbolic**: `sinh`, `cosh`, `tanh`
- **Power Functions**: `sqrt` (square root), `cbrt` (cube root)
- **Absolute Value**: `abs`

### Logarithmic Functions
- `log10` (base-10 logarithm)
- `ln` (natural logarithm)
- `log` (logarithm with custom base)

### Mathematical Constants
- `pi` (π ≈ 3.141593)
- `e` (Euler's number ≈ 2.718282)

### Utility Functions
- `round` (rounding)
- `floor` (floor function)
- `ceil` (ceiling function)
- `exp` (exponential function)

### Symbol Support
The calculator automatically converts common mathematical symbols:
- `^` → `**` (exponentiation)
- `×` → `*` (multiplication)
- `÷` → `/` (division)

## Usage Examples

### Basic Calculations
```
2 + 3 * 4          → Result: 14
(2 + 3) * 4        → Result: 20
17 % 5              → Result: 2
2 ** 8              → Result: 256
```

### Scientific Functions
```
sin(pi/2)           → Result: 1
cos(pi)             → Result: -1
tan(pi/4)           → Result: 1.000000
sqrt(16)            → Result: 4
cbrt(27)            → Result: 3
abs(-5)             → Result: 5
```

### Logarithmic Functions
```
log10(100)          → Result: 2
ln(e)               → Result: 1
log(1000, 10)       → Result: 3.000000
```

### Complex Expressions
```
sin(pi/2) + cos(0)  → Result: 2
sqrt(16) + 2**3     → Result: 12
log10(100) * sqrt(9) → Result: 6
abs(-5) + abs(3)    → Result: 8
```

### Symbol Replacement
```
2^3                 → Result: 8
10×5                → Result: 50
20÷4                → Result: 5
```

## Error Handling

The calculator provides clear error messages for invalid operations:

- **Division by zero**: `Error: Division by zero`
- **Invalid mathematical operations**: `Error: Invalid mathematical operation - [details]`
- **Syntax errors**: `Error: Invalid mathematical expression syntax`
- **Undefined variables**: `Error: name '[variable]' is not defined`

## Security Features

- **Safe evaluation**: Uses restricted namespace to prevent code injection
- **Function whitelist**: Only allows predefined mathematical functions
- **Input sanitization**: Converts common mathematical symbols safely
- **Error isolation**: Comprehensive exception handling

## Testing

The calculator has been thoroughly tested with comprehensive test suites:

### Test Coverage
- ✅ Basic arithmetic operations
- ✅ Scientific functions (trigonometric, hyperbolic, power)
- ✅ Logarithmic functions
- ✅ Mathematical constants
- ✅ Rounding functions
- ✅ Complex expressions
- ✅ Symbol replacement
- ✅ Error handling
- ✅ Edge cases

### Running Tests
```bash
# Run comprehensive test suite
python3 test_calculator_standalone.py

# Run demo
python3 calculator_demo.py
```

## Integration with MCP Server

The scientific calculator is integrated into the MCP server in `server.py`:

```python
@mcp.tool()
def scientific_calculator(expression: str) -> str:
    """Evaluate mathematical expressions including scientific functions."""
    # Implementation details...
```

## Files

- `server.py` - Main MCP server with scientific calculator tool
- `test_calculator_standalone.py` - Comprehensive test suite
- `calculator_demo.py` - Demo script showcasing features
- `README_Calculator.md` - This documentation

## Performance

- **Fast evaluation**: Uses Python's built-in `eval()` with restricted namespace
- **Memory efficient**: Minimal memory footprint
- **Scalable**: Handles complex expressions efficiently

## Limitations

- Limited to mathematical operations (no string manipulation)
- No support for complex numbers
- No support for matrices or vectors
- No support for symbolic mathematics

## Future Enhancements

Potential improvements could include:
- Complex number support
- Matrix operations
- Symbolic mathematics
- Unit conversions
- Statistical functions
- More mathematical constants

## License

This tool is part of the MCP server implementation and follows the same licensing terms as the parent project. 