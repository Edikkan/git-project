"""
Simple Python Application for DevOps Project 1
Version: 1.0.0
"""
import sys

def greet(name="World"):
    """Return a greeting message"""
    return f"Hello, {name}! Welcome to DevOps Project 1."

def main():
    """Main application entry point"""
    if len(sys.argv) > 1:
        name = sys.argv[1]
    else:
        name = "World"

    message = greet(name)
    print(message)
    return message

if __name__ == "__main__":
    main()
