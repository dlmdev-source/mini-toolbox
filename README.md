# Mini-toolbox

A simple toolbox project for command-line utilities.

## Version
1.0.0

## Getting Started

### Usage
Run the application with:
```bash
python3 main.py
```
or make it executable and run:
```bash
./main.py
```

See the Command-Line Arguments section below for available options.

## Features

- Command-line argument handling
- Display current date and time
- User pseudo configuration

## Command-Line Arguments

The application supports the following command-line options:

- `--help`: Display help message with usage information
- `--version`: Display the current version of the application

**Only the first command-line argument is considered.**

## Behavior

### Default Mode
When no arguments are provided, the application displays:
- A startup message
- The configured pseudo
- The current date and time

### Error Handling
- Invalid options will display an error message and exit with code 1
- More than one argument will be treated as an invalid option

## Author

dlmdev-source
