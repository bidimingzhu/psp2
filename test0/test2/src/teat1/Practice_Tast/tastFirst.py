l1 = input()
l2 = input()
i = 0
j = 0
ls1 = []
ls2 = []
ls3 = []
sum1 = 0
sum2 = 0
while i < len(l1):
    if i % 2 == 1:
        ls1.append(int(l1[i]))
    i += 1
while j < len(l2):
    if j % 2 == 1:
        ls2.append(int(l2[j]))
    j += 1
for k in ls1:
    sum1 = sum1 * 10 + k
for t in ls2:
    sum2 = sum2 * 10 + t
sum = sum1 + sum2
while sum != 0:
    l = sum % 10
    ls3.append(l)
    sum = sum // 10
print(ls3)
