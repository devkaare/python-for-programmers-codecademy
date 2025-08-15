# num1 = 6
# num2 = 3
#
# if num1 + num2 != 10:
#     not_ten = True
# else:
#     not_ten = False
#
# print("Is the sum of the numbers not equal to 10? " + str(not_ten))

# budget = 2000
#
# food_bill = 200
# electricity_bill = 100
# internet_bill = 60
# rent = 1500
#
# total = food_bill + electricity_bill + internet_bill + rent
#
# if total > budget:
#     over_budget = True
# else:
#     over_budget = False
#
# print("Total: " + str(total))
# print("Is it over budget? " + str(over_budget))

# def large_power(base, exponent):
#     if base ** exponent > 5000:
#         return True 
#     else:
#         return False
#
# print(large_power(2, 13))
# print(large_power(2, 12))

# def twice_as_large(num1, num2):
#     if num1 > num2 * 2:
#         return True 
#     else:
#         return False
#
# print(twice_as_large(10, 15))
# print(twice_as_large(11, 5))

def divisible_by_ten(num):
    if (num % 10 == 0):
        return True 
    else:
        return False

print(divisible_by_ten(20))
print(divisible_by_ten(25))
