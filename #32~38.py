#32
a = {'10', '9', '8', '7', '6'}
b = {'6', '5', '7', '8', '1'}

c = a|b
d = a & b

print(c)
print(d)

#33
a = {'10', '9', '8', '7', '6'}
b = {'6', '5', '7', '8', '1'}

c = a - b
d = a ^ b

print(c)
print(d)

#34
a = {'1', '2', '3', '4', '5'}
a |= {100}

print(a)

#35
a = {100, 200, 300, 400, 500}
a &= {400, 500, 600, 700, 800}
print(a)

b = {100, 200, 300, 400, 500}
b -= {400, 500, 600, 700, 800}
print(b)

c = {100, 200, 300, 400, 500}
c ^={400, 500, 600, 700, 800}
print(c)

#36
a = {100, 200, 300, 400, 500}
b = {100, 200, 300, 400, 500}

if a == b:
    print("동시")
elif a.issuperset(b):
    print("상위")
elif a.issubset(b):
    print("부분")
else:
    print("없음")

#37
a = {'1', '2', '3', '4', '5'}
a.add(1000)
a.pop()
print(a)

#38
multiples = {x for x in range(1, 101) if x % 3 == 0 and x % 5 == 0}
print(multiples)




