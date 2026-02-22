"""
Emmanuela Mbe
CIS
Iterative and Recursive Functionality
"""

def iterative_factors(n):
    result = 1
    for i in range (2, n+1):
        result *= 1
    return result

def recursive_factors(n):
    if n == 0 or n == 1:
        return 1
    return n * recursive_factors(n-1)

print("Factorial results using an iterative function")
print(f"0! = {iterative_factors(0)}")
print(f"5! = {iterative_factors(5)}")
print(f"10! = {iterative_factors(10)}")
print(f"25! = {iterative_factors(25)}")
print(f"50! = {iterative_factors(50)}")
print(f"75! = {iterative_factors(75)}")
print(f"100! = {iterative_factors(100)}")

print("Factorial results using a recursive function")
print(f"0! = {recursive_factors(0)}")
print(f"5! = {recursive_factors(5)}")
print(f"10! = {recursive_factors(10)}")
print(f"25! = {recursive_factors(25)}")
print(f"50! = {recursive_factors(50)}")
print(f"75! = {recursive_factors(75)}")
print(f"100! = {recursive_factors(100)}")

input("Press any key to continue...")