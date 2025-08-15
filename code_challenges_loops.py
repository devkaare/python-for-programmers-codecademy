# def divisible_by_ten(nums):
#     counter = 0
#     for num in nums:
#         if (num % 10 == 0):
#             counter += 1
#
#     return counter
#
# print(divisible_by_ten([20, 25, 30, 35, 40]))

# def add_greetings(names):
#     names_and_greetings = []
#     for name in names:
#         name_and_greeting = "Hello, " + name 
#         names_and_greetings.append(name_and_greeting)
#
#     return names_and_greetings
#
# print(add_greetings(["Owen", "Max", "Sophie"]))

# def delete_starting_evens(my_list):
#     while (len(my_list) > 0 and my_list[0] % 2 == 0):
#         my_list = my_list[1:]
#
#     return my_list
#
# print(delete_starting_evens([4, 8, 10, 11, 12, 15]))
# print(delete_starting_evens([4, 8, 10]))

# def odd_indices(my_list):
#     new_list = []
#     for index in range(1, len(my_list), 2):
#         new_list.append(my_list[index])
#
#     return new_list
#
# print(odd_indices([4, 3, 7, 10, 11, -2]))

def exponents(bases, powers):
    new_list = []
    for base in bases:
        for power in powers:
            new_list.append(base ** power)

    return new_list

print(exponents([2,3,4], [1, 2, 3]))
