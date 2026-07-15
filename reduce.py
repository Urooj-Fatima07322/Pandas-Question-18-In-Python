from functools import reduce
def sum(x,y):
    return x+y
numbers = [1,2,3,4,5]
sum=reduce(sum,numbers)
print(sum)