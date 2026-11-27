# def are_anagrams(n1: int, n2: int) -> bool:
#     if n1 == 0 and n2 == 0:
#         return True
        
#     freq = [0] * 10
    
#     while n1 > 0:
#         freq[n1 % 10] += 1
#         n1 //= 10
            
#     for count in freq:
#         if count != 0:
#             return False        
#     return True


# def analyze_numbers(numbers)
#     :print("maximum =", max(numbers))
#     print("minimum =", min(numbers))
#     print("sum =", sum(numbers))
#     print("average =", sum(numbers)/len(numbers))
# analyze_numbers([10, 20, 30, 40]) 

# square = lambda x:x**2
# num = int(input("ENTER A NO. = "))
# print (square(num))

# import math
# import random
# n=random.randint(1,100)
# print ("RANDOM NUMBER=",n)
# print ("SQUARE ROOT=",math.sqrt(n))


def calculate_salary(basic_salary,bonus=2000):
    total_salary = basic_salary + bonus
    return total_salary
print("EMPLOYEE 1 SALARY : ",calculate_salary(30000,2000))
print("EMPLOYEE 2 SALARY : ",calculate_salary(basic_salary=30000,bonus=5000))
print("EMPLOYEE 3 SALARY : ",calculate_salary(25000))
