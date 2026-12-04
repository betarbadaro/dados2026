nuns = [1,2,3,4,5,6,7,9,10]

for i in nuns[:]:

    if i % 2 != 0:
        nuns.remove(i)

print(nuns)        