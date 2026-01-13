"""
Simple Python Application for DevOps Project 1
Version: 1.2.0
"""
import sys
import random
from logger import app_logger, setup_logger
from config import config

GREETINGS = [
    "Hello", "Hi", "Greetings", "Welcome", "Hey there",
    "Good day", "Salutations", "Howdy"
]

def get_random_greeting():
    """Return a random greeting from the list"""
    return random.choice(GREETINGS)

def greet(name="World"):
    """Return a greeting message"""
    if not config.get("features.greeting", True):
        app_logger.warning("Greeting feature is disabled")
        return "Feature disabled"

    app_logger.debug(f"Generating greeting for {name}")

    greeting_type = config.get("greeting.style", "standard")

    if greeting_type == "random":
        greeting_word = get_random_greeting()
        message = f"{greeting_word}, {name}! Welcome to {config.get('app.name')}."
    elif greeting_type == "formal":
        message = f"Greetings, {name}. We welcome you to {config.get('app.name')}."
    else:
        message = f"Hello, {name}! Welcome to {config.get('app.name')}."

    app_logger.info(f"Greeting generated: {message}")
    return message

def main():
    """Main application entry point"""
    # Configure logger from settings
    log_level = config.get("logging.level", "INFO")
    level_map = {
        "DEBUG": 10, "INFO": 20, "WARNING": 30,
        "ERROR": 40, "CRITICAL": 50
    }

    # Reconfigure logger with settings
    global app_logger
    for handler in app_logger.handlers[:]:
        app_logger.removeHandler(handler)

    app_logger = setup_logger("devops-app", level_map.get(log_level, 20))

    app_logger.info(f"Starting {config.get('app.name')} v{config.get('app.version')}")

    if config.get("app.debug"):
        app_logger.debug("Debug mode enabled")

    if len(sys.argv) > 1:
        name = sys.argv[1]
    else:
        name = "World"

    message = greet(name)
    print(message)

    app_logger.info("Application completed successfully")
    return message

if __name__ == "__main__":
    main()
