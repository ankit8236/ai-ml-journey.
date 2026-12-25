"""
Installing Python:
Python must be installed on your computer before you can write and run Python programs.

How to install Python (Windows):
1. Go to the official website: https://www.python.org/downloads/
2. Click the "Download Python 3.x.x" button for Windows.
3. Run the downloaded installer.
4. IMPORTANT: Check the box that says "Add python.exe to PATH" at the bottom.
5. Click "Install Now" and wait until setup finishes.

How to verify Python is installed:
Open Command Prompt or Terminal and type:
    python --version
If it prints something like "Python 3.12.x" or "Python 3.14.x", Python is ready!

How it is used inside a program:
We can import the built-in 'sys' module to check the installed Python version right from code.
"""

# Import the built-in sys module to read system and Python details
import sys

# Print a confirmation message
print("Python is installed and working!")

# Print the exact Python version running this file
print("Installed Python version:", sys.version)
