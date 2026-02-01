#!/usr/bin/env python3

import sys
from datetime import datetime
from sys import argv

# Print information about the project
name_project = "Mini-toolbox"
version = "1.0.0"  

def cliArguments():
    # Read command-line arguments and return a state
    if len(argv) > 2:
        return "INVALID"

    if len(argv) > 1:
        if argv[1] == "--help":
            return "HELP"
        elif argv[1] == "--version":
            return "VERSION"
        else:
            return "INVALID"
    return "DEFAULT"


def printProjectVersion():
    print(f"{name_project} version {version}")

def printProjectHelp():
    print(f"{name_project} - A simple toolbox project")
    print("Usage: python3 main.py [options]")
    print("--help: Show this help message")
    print("--version: Show version information")

def printInvalidOption():
    print("Invalid option provided. Use --help to see available options.")

def programContinue():
    # Continue the program
    print("Mini-toolbox is running...")
    pseudo = "dlmdev-source"

    print(f"Your pseudo is set to {pseudo}")
    now = datetime.now()

    print(f"Your current date and time is: {now}")

def main():
    state = cliArguments()
    exit_code = 0

    # Decide what to display based on the state
    if state == "HELP":
        printProjectHelp()
    elif state == "VERSION":
        printProjectVersion()
    elif state == "INVALID":
        printInvalidOption()
        exit_code = 1
    else:
        programContinue()

    sys.exit(exit_code)

if __name__ == "__main__":
    main()

