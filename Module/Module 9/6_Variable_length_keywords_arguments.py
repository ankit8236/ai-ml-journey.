# **kwargs -  Variable length keywords arguments
# **kwargs always used in last
# This program shows how **kwargs collects any number of keyword arguments into a dictionary.

def students_detalis(name, id, **marks): # Variable length keywords arguments store n no. of key arguments
    if len(marks) == 0:  # Check if no subject marks were passed
        print(f"{name} with roll no. {id} has not attend the exams")
    else:
        persent = sum(marks.values()) / len(marks)  # Average of all subject marks
        print(f"{name} with roll no. {id} has {persent}% ")

students_detalis("Ankit", 3, sub1 = 90, sub2 = 75, sub3 = 75, sub4 = 69)  # Pass marks as keyword arguments



# **kwargs -  Variable length keywords arguments with  *args - Variable length positional arguments
# Shows how normal parameters, *extra, and **marks can all be combined in one function.

def students_detalis(name, id, *extra,  **marks): # Variable length keywords arguments store n no. of key arguments
    if len(marks) == 0:
        print(f"{name} with roll no. {id} has not attend the exams")
    else:
        persent = sum(marks.values()) / len(marks)  # Average of subject marks from dictionary values
        print(f"{name} with roll no. {id} has {persent}% wtih exrta {extra} activity")

students_detalis("Ankit", 3, "volleyball", "sketching", sub1 = 90, sub2 = 75, sub3 = 75, sub4 = 69)  # Activities go to *extra, marks go to **marks
