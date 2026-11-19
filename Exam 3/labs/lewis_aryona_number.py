'''
Program: Number
Author: Aryona Lewis
Description: creating a number class and then returning different number objects between the operations add,sub,multi,div.
'''


class Number:
    def __init__(self, num):
        self.num = num

    def __str__(self):
        return str(self.num)

    def __add__(self, other):
        return Number(self.num + other.num)

    def __sub__(self, other):
        return Number(self.num - other.num)

    def __mul__(self, other):
        return Number(self.num * other.num)

    def __truediv__(self, other):
        return Number(self.num // other.num)


num1 = Number(25)
num2 = Number(5)

added = num1 + num2
subtracted = num1 - num2
multiplied = num1 * num2
divided = num1 / num2
combined = (added + subtracted * num2) / multiplied

print(f"{num1} + {num2} = {added}")
print(f"{num1} - {num2} = {subtracted}")
print(f"{num1} * {num2} = {multiplied}")
print(f"{num1} / {num2} = {divided}")
print(f"( {added} + {subtracted} * {num2} ) / {multiplied} = {combined}")
