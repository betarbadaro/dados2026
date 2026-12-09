a = {1,2,3,4}
b = {3,4,5,6}

print(a|b)
print(a.union(b))

print(a - b)
print(b - a)
print(b.difference(a))
print(a&b)
print(a.symmetric_difference(b))
print (a<=b)