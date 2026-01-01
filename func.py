'''
Задание 7 -
функция проверяет является ли число палиндромом.
число передается в параметр.
 Если число палиндром, то нужно вернуть из функции истину, иначе ложь

Задание 6 -
функция считает кол-во цифр в числе. Число передается в параметр.
Из функции вернуть полученное кол-во цифр.

Задание 5 -
 функция возвращает произведение чисел в указанном диапазоне.
 Перепутанные границы - поменять
'''
#7
def palindrome(num):
    return True if num[::] == num[::-1] else False


r2 = palindrome(str(230032))
print(f'Palindrome? {r2}')


#6
def length(number):
    return len(number)


r1 = length(str(345678))
print(f'Length of number = {r1}')


#5
def product_of_range(start, end):
    if start > end:
        start, end = end, start
    prod = 1
    for q in range(start, end + 1, 1):
        prod *= q
    return prod


r = product_of_range(5, 2)
print(f'Product of the range = {r}')










