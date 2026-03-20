start, end = list(map(int, input().split()))
a, b = 0, 1
result = []
while a <= end:
    if a >= start:
        result.append(a)
    a, b = b, a + b
if result:
    print(*result)
else:
    print("В заданном диапазоне нет чисел Фибоначчи")