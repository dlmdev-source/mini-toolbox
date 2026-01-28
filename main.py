import os
import sys
from datetime import datetime
from sys import argv

# Print information about the project
name_project = "Mini-toolbox"
version = "1.0.0"  

def cliArguments():
    # Read command-line arguments and return a state
    if len(argv) > 1:
        if argv[1] == "--help":
            return "HELP"
        elif argv[1] == "--version":
            return "VERSION"
        else:
            return "INVALID"
    return "DEFAULT"

def main():
    state = cliArguments()

    # Decide what to display based on the state
    if state == "HELP":
        print(f"{name_project} - A simple toolbox project")
        print("Usage: python3 main.py [options]")
        print("--help: Show this help message")
        print("--version: Show version information")
        exit_code = 0
    elif state == "VERSION":
        print(f"{name_project} version {version}")
        exit_code = 0
    elif state == "INVALID":
        print(f"Invalid option. Use --help to see available options.")
        exit_code = 1
    else:
        # Continue the program
        print("Mini-toolbox is running...")
        pseudo = "dlmdev-source"

        print(f"Your pseudo is set to {pseudo}")
        now = datetime.now()

        print(f"Your current date and time is: {now}")
        exit_code = 0

    sys.exit(exit_code)

if __name__ == "__main__":
    main()

