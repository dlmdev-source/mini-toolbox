import os
import sys
from datetime import datetime

from sys import argv

def main():
    # Print a welcome message
    print("Mini-toolbox is running...");
    
    # Print you're pseudo
    pseudo = "dlmdev-source"
    print(f"You're pseudo is set to {pseudo}");

    # Print curent date and time
    now = datetime.now();
    print(f"You're current date and time is: {now}");

    # Print information about the project
    name_project = "Mini-toolbox"
    version = "1.0.0"  

    if sys.argv[1] == "--version":
        print(f"\n{name_project} - version {version}");

if __name__ == "__main__":
    main();

