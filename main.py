import os
import sys
from datetime import datetime

def main():
    # Print a welcome message
    print("Mini-toolbox is running...");
    
    # Print you're pseudo
    pseudo = "dlmdev-source"
    print(f"You're pseudo is set to {pseudo}");

    # Print curent date and time
    now = datetime.now();
    print(f"You're current date and time is: {now}");

if __name__ == "__main__":
    main();

