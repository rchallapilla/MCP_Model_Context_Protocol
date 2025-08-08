.PHONY: install install-dev test test-calculator demo clean format lint type-check help

# Default target
help:
	@echo "🧮 MCP Server with Scientific Calculator - Development Commands"
	@echo "=============================================================="
	@echo ""
	@echo "📦 Installation:"
	@echo "  install      - Install production dependencies"
	@echo "  install-dev  - Install development dependencies"
	@echo ""
	@echo "🧪 Testing:"
	@echo "  test         - Run all tests"
	@echo "  test-calculator - Run calculator tests only"
	@echo ""
	@echo "🎯 Development:"
	@echo "  demo         - Run calculator demo"
	@echo "  format       - Format code with black"
	@echo "  lint         - Lint code with flake8"
	@echo "  type-check   - Run type checking with mypy"
	@echo ""
	@echo "🧹 Maintenance:"
	@echo "  clean        - Clean up cache files"
	@echo "  help         - Show this help message"

# Installation targets
install:
	@echo "📦 Installing production dependencies..."
	pip install -r requirements.txt

install-dev:
	@echo "📦 Installing development dependencies..."
	pip install -r requirements-dev.txt

# Testing targets
test:
	@echo "🧪 Running all tests..."
	python3 -m pytest test_*.py -v

test-calculator:
	@echo "🧮 Running calculator tests..."
	python3 test_calculator_standalone.py

# Development targets
demo:
	@echo "🎯 Running calculator demo..."
	python3 calculator_demo.py

format:
	@echo "🎨 Formatting code..."
	black *.py

lint:
	@echo "🔍 Linting code..."
	flake8 *.py

type-check:
	@echo "🔍 Running type checks..."
	mypy *.py

# Maintenance targets
clean:
	@echo "🧹 Cleaning up cache files..."
	find . -type f -name "*.pyc" -delete
	find . -type d -name "__pycache__" -delete
	find . -type d -name "*.egg-info" -exec rm -rf {} +
	rm -rf .pytest_cache
	rm -rf .mypy_cache

# Server targets
run-server:
	@echo "🚀 Starting MCP server..."
	python3 server.py

# Quick setup for new developers
setup: install install-dev
	@echo "✅ Setup complete! You can now:"
	@echo "  - Run tests: make test"
	@echo "  - Run demo: make demo"
	@echo "  - Start server: make run-server" 