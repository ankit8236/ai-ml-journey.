# Type of argument
# This program demonstrates positional, default, and keyword arguments in functions.

#  positional arguments
# Here b has a default value of 100, which is overridden when 9 is passed.

def add(a, b = 100):
    print(f"a:{a}, b:{b}")
    return  a + b

result = add (10,9)  # a=10, b=9 (overrides default b=100)
print(result)

# positional argument with 3 argument
# Default parameter (b=100) is placed after non-default parameters (a, c).

def add(a, c,  b = 100):
    print(f"a:{a}, b:{b}, c:{c}")
    return  a + b + c

result = add (10,8)  # a=10, c=8, b uses default 100
print(result)

# keyword argument 
# Arguments can be passed by parameter name (e.g., c=0).

def add(a,b = 100,  c = 100):
    print(f"a:{a}, b:{b}, c:{c}")
    return  a + b + c

result = add (10,c = 0)  # a=10, b uses default 100, c=0 via keyword
print(result)