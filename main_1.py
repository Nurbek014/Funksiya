def zeros(lst):
    count = 0

    for i in range(len(lst)):
        if lst[i] != 0:
            lst[count] = lst[i]
            count += 1

    for i in range(count, len(lst)):
        lst[i] = 0

    return lst


nums = [3,4,0,0,0,6,2,0,6,7,6,0,0,0,9,10,7,4,4,5,3,0,0,2,9,7,1]
print(zeros(nums))
