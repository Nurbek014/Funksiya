def dublicat(nums):
    result = []
    for i in nums:
        if nums.count(i) != 1:
            result += [i]
    return result


N = 8
sonlar = [1, 2, 6, 4, 3, 2, 4, 6]
print(dublicat(sonlar))
