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


# def calculate_salary(basic_salary,bonus=2000):
#     total_salary = basic_salary + bonus
#     return total_salary
# print("EMPLOYEE 1 SALARY : ",calculate_salary(30000,2000))
# print("EMPLOYEE 2 SALARY : ",calculate_salary(basic_salary=30000,bonus=5000))
# print("EMPLOYEE 3 SALARY : ",calculate_salary(25000))


# str1 = input("Enter first string: ")
# str2 = input("Enter second string: ")

# str1 = str1.lower()
# str2 = str2.lower()

# if len(str1) == len(str2):
#     if sorted(str1) == sorted(str2):
#         print("They are Anagrams")
#     else:
#         print("They are Not Anagrams")
# else:
#     print("They are Not Anagrams")

# without using sorted function
# str1 = input("Enter first string: ").lower()
# str2 = input("Enter second string: ").lower()

# if len(str1) != len(str2):
#     print("Strings are Not Anagrams")

# else:
#     count = {}

#     for ch in str1:
#         count[ch] = count.get(ch, 0) + 1

#     for ch in str2:
#         count[ch] = count.get(ch, 0) - 1

#     if all(value == 0 for value in count.values()):
#         print("Strings are Anagrams")
#     else:
#         print("Strings are Not Anagrams")


#missing number from a list containing numbers from 1 to N
# n = int(input("Enter the value of N: "))
# numbers = [1, 2, 3, 5, 6]
# total = n * (n + 1) // 2
# actual = sum(numbers)
# missing = total - actual
# print("Missing number is:", missing)

#longest sequence of consecutive numbers in a list
# numbers = [100, 4, 200, 1, 3, 2]
# num_set = set(numbers)
# longest = []
# for num in num_set:
#     if num - 1 not in num_set:
#         current = num
#         sequence = []
#         while current in num_set:
#             sequence.append(current)
#             current += 1
#         if len(sequence) > len(longest):
#             longest = sequence
# print("Longest consecutive sequence:", longest)
# print("Length:", len(longest))

# find all combinations of three numbers in a list whose sum is equal to zero
# numbers = [-1, 0, 1, 2, -1, -4]
# numbers.sort()
# for i in range(len(numbers) - 2):
#     if i > 0 and numbers[i] == numbers[i - 1]:
#         continue
#     left = i + 1
#     right = len(numbers) - 1
#     while left < right:
#         total = numbers[i] + numbers[left] + numbers[right]
#         if total == 0:
#             print(numbers[i], numbers[left], numbers[right])
        #     left += 1
        #     right -= 1
        #     while left < right and numbers[left] == numbers[left - 1]:
        #         left += 1
        #     while left < right and numbers[right] == numbers[right + 1]:
        #         right -= 1
        # elif total < 0:
        #     left += 1
        # else:
        #     right -= 1

# find the maximum possible sum of a continuous subarray
# numbers = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
# current_sum = numbers[0]
# max_sum = numbers[0]
# for i in range(1, len(numbers)):
#     current_sum = max(numbers[i], current_sum + numbers[i])
#     max_sum = max(max_sum, current_sum)
# print("Maximum subarray sum:", max_sum)

# whether a number is a Strong Number
# num = int(input("Enter a number: "))
# original = num
# total = 0
# while num > 0:
#     digit = num % 10
#     fact = 1
#     for i in range(1, digit + 1):
#         fact = fact * i
#     total = total + fact
#     num = num // 10
# if total == original:
#     print("Strong Number")
# else:
#     print("Not a Strong Number")

# GCD and LCM of two numbers without using built-in functions
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
num1 = a
num2 = b
while b != 0:
    temp = b
    b = a % b
    a = temp
gcd = a
lcm = (num1 * num2) // gcd
print("GCD:", gcd)
print("LCM:", lcm)
