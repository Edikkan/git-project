"""
Simple Python Application for DevOps Project 1
Version: 1.0.0
"""
import sys
from logger import app_logger

def greet(name="World"):
    """Return a greeting message"""
    app_logger.info(f"Generating greeting for {name}")
    return f"Hello, {name}! Welcome to DevOps Project 1."

def main():
    """Main application entry point"""
    app_logger.info("Application started")

    if len(sys.argv) > 1:
        name = sys.argv[1]
    else:
        name = "World"

    message = greet(name)
    print(message)
    app_logger.info(f"Greeting message: {message}")

    app_logger.info("Application completed")
    return message

if __name__ == "__main__":
    main()
