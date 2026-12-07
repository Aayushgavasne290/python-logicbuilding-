# in genatos we use yeild keyword to return the value one by one instead of returning all the values at once
def square_num(n):
    for i in range (n):
        yield i * i
print(list(square_num(10)))        