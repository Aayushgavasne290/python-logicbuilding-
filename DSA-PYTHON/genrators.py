def square_num(n):
    for i in range (n):
        yield i * i
print(list(square_num(10)))        