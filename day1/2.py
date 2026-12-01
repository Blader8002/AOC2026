dicts = {}

f = open("codes.txt")
for i in f:
    if i not in dicts:
        dicts[i] = 1
    else:
        dicts[i] += 1

min1 = [0, 100]
min2 = [0, 100]
min3 = [0, 100]

for i in dicts.items():
    number = i[0]
    count  = i[1]

    if count < min1[1] and count >= min2[1]:
        min1[0] = number
        min1[1] = count

    elif count < min2[1] and count >= min3[1]:
        min1[0] = min2[0]
        min1[1] = min2[1]
        
        min2[0] = number
        min2[1] = count



    elif count < min3[1]:

        min1[0] = min2[0]
        min1[1] = min2[1]

        min2[0] = min3[0]
        min2[1] = min3[1]
        
        min3[0] = number
        min3[1] = count
        


asc = {k: v for k, v in sorted(dicts.items(), key=lambda item: item[1])}
print(asc)




print(min1)
print(min2)
print(min3)


