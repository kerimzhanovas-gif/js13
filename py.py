# Интересное число 🤔

# Назовём число интересным, если в нём разность максимальной и минимальной цифры равняется средней по величине цифре. Напишите программу, которая определяет, интересное число или нет. Если число интересное, следует вывести текст «Число интересное» (без кавычек), иначе – «Число неинтересное» (без кавычек).

# Формат входных данных
# На вход программе подаётся натуральное трёхзначное число.

# Формат выходных данных
# Программа должна вывести текст в соответствии с условием задачи
# a = int(input())
# b = a // 100
# d = (a // 10) % 10
# c = a % 10
# max_d = max(b, d, c)
# min_d = min(b, d, c)
# mid_d = (b + d + c) - max_d - min_d
# if max_d - min_d == mid_d:
#     print("Число интересное")
# else:
#     print("Число неинтересное")


# a, b, c = int(input()), int(input()), int(input())
# max_d = max(a, b, c)
# min_d = min(a, b, c)
# mid_d = (a + b + c) - max_d - min_d
# print(max_d, mid_d, min_d, sep='\n')

# p1 = int(input())
# p2 = int(input())
# q1 = int(input())
# q2 = int(input())
# print(abs(p1 - q1) + abs(p2 - q2))

# a, b, c = input(), input(), input()
# shortest = min(a, b, c, key=len)
# longest = max(a, b, c, key=len)
# print(shortest, longest, sep='\n')

a, b, c = input(), input(), input()
