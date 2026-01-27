import os
import sys
from datetime import datetime
from sys import argv

# Print information about the project
name_project = "Mini-toolbox"
version = "1.0.0"  

def cliArguments():
    # Add conditional handling for command-line arguments
    if len(argv) > 1:
        if argv[1] == "--help":
            print(f"{name_project} - A simple toolbox project")
            print("Usage: python3 main.py [options]")
            print("--help: Show this help message")
            print("--version: Show version information")
            sys.exit(0)
        elif argv[1] == "--version":
            print(f"{name_project} version {version}")
            sys.exit(0)
        else:
            print(f"Invalid option. Use --help to see available options.")
            sys.exit(1)

def main():
    cliArguments()

    # Print a welcome message
    print("Mini-toolbox is running...")

    # Print your pseudo
    pseudo = "dlmdev-source"
    print(f"Your pseudo is set to {pseudo}")

    # Print current date and time
    now = datetime.now()
    print(f"Your current date and time is: {now}")
    
    sys.exit(0)

if __name__ == "__main__":
    main()

