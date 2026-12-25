# This program demonstrates opening an existing text file in read-text ('rt') mode,
# printing its file handler object, and then closing the file.

#opening  function in the file 
# open(file_name, mode_of_file)
# Mode: r(read), x(create), w(write), a(open), t(for text file), b(for binary file)
#  rt,tr are defult mode

file_handler = open("1_pratice_file.txt",'rt')  # Open the practice file in read-text mode
print(file_handler)  # Print the file object details



# Closing a file => close()
file_handler.close()  # Close the file to free system resources