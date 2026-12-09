#تمرین 2 جلسه 4
#میانگین حسابی(معدل)

sum_num = 0
count_num = 0

for i in range(100, 1000, 1):
    if i %2 == 0 and i % 7 == 0 :
        sum_nums = sum_num + i
        count_nums = count_num + 1
        print(i)

average = sum_nums / count_nums
print("Average : ", average)
