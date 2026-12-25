"""
Associativity & Precedence of Operators:
When an expression has more than one operator, Python decides which one runs first
using two rules:

1. Precedence (Priority order from highest to lowest):
   ()           -> Parentheses
   **           -> Exponentiation (power)
   *, /, //, %  -> Multiplication, Division, Floor Division, Modulo
   +, -         -> Addition, Subtraction
   ==, !=, <, > -> Comparison operators
   not          -> Logical NOT
   and          -> Logical AND
   or           -> Logical OR

2. Associativity (Direction when two operators have the SAME precedence):
   - Most operators (like +, -, *, /) go Left-to-Right.
   - Exponentiation (**) goes Right-to-Left.

How it is used:
Use parentheses () whenever you want to make the order clear and avoid mistakes.
"""

# 1. Precedence example: * runs before +
result1 = 2 + 3 * 4          # 3 * 4 = 12, then 2 + 12 = 14
print("2 + 3 * 4 =", result1)

# 2. Using parentheses to change precedence
result2 = (2 + 3) * 4        # (2 + 3) = 5, then 5 * 4 = 20
print("(2 + 3) * 4 =", result2)

# 3. Left-to-Right associativity (for - and /)
result3 = 10 - 3 - 2         # (10 - 3) - 2 = 5
print("10 - 3 - 2 =", result3)

# 4. Right-to-Left associativity (for **)
result4 = 2 ** 3 ** 2        # 2 ** (3 ** 2) = 2 ** 9 = 512
print("2 ** 3 ** 2 =", result4)
