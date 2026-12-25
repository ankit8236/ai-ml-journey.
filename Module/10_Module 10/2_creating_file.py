# This program creates a brand new text file using exclusive creation mode ('xt'),
# writes two lines of text into it using write(), and closes the file.

# creating a file
# x mode is used to create a file

CF = open("2_new_file", 'wt')  # Open for writing (creates file or overwrites if it already exists)

# write in new file using w mode
# write(content)

CF.write("This file is create using write mode 'x' in python.\n")  # Write first line
CF.write("Next line.")  # Write second line

#closing the file
CF.close()  # Close the file to save changes