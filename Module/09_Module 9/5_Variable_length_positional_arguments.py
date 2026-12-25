# *args - Variable length positional arguments
# (args is just a standand naming you have use *xyz anything)
# This program shows how *args collects any number of positional arguments into a tuple.

def add(*total):  # Accepts any number of positional values and sums them
    return sum(total)

result = add( 10,12,14,1,15,11 )  # Passes 6 numbers into 'total'
print(result)

# different use of *args 
# Combines regular parameters (name, id) with variable-length marks (*marks).

def students_detials(name,id,*marks):
    if len(marks) == 0:  # Check if no marks were passed
        print(f"{name} with {id} was abest on all exam")
    else:
        persent = sum(marks) / len(marks)  # Calculate average percentage
        print(f"{name} with roll no. {id} has obtain percentage {persent}")
        
students_detials("Ankit",3,75,75,90,69,)  # Calculate and print Ankit's percentage
students_detials("Kanak",25,90,90,90,90,)  # Calculate and print Kanak's percentage
