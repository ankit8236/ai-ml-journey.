# This program demonstrates full exception handling with try, except, else, and finally.
# It opens 'file10.txt' for writing, writes "Hello", and closes it.
# 'else' runs only when no exception occurs; 'finally' always runs at the end.

import io  # Import io module for UnsupportedOperation exception

try:  # Attempt to open and write to the file
    fh = open("file10.txt", "wt")

    fh.write("Hello")  # Write text to the file

    fh.close()  # Close the file

except FileNotFoundError as file_err:  # Handles missing file error
    print("File that you are trying to open does not exist!")
    print(file_err)

except io.UnsupportedOperation as io_err:  # Handles invalid file mode operations
    print(io_err)

else:  # Runs only if the try block completed without errors
    print("else block")

finally:  # Always runs whether an error happened or not
    print("Finally block")