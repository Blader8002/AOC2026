dicts = {}

f = open("codes.txt")
for i in f:
    if i not in dicts:
        dicts[i] = 1
    else:
        dicts[i] += 1

max1 = [0, 0]
max2 = [0, 0]
max3 = [0, 0]

for i in dicts.items():
    number = i[0]
    count  = i[1]

    if count > max1[1]:
        max3[0] = max2[0]
        max3[1] = max2[1]

        max2[0] = max1[0]
        max2[1] = max1[1]
                
        max1[0] = number
        max1[1] = count

    elif count > max2[1]:
        max2[0] = max1[0]
        max2[1] = max1[1]
                
        max1[0] = number
        max1[1] = count

    elif count > max3[1]:
        max3[0] = number
        max2[1] = count
                        






print(max1)
print(max2)
print(max3)


