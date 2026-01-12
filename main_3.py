def listlar(list1, list2):
    result = []
    min_len = len(list1)
    if len(list2) < min_len:
        min_len = len(list2)

    for i in range(min_len):
        result += [list1[i]]
        result += [list2[i]]

    for i in range(min_len, len(list1)):
        result += [list1[i]]

    for i in range(min_len, len(list2)):
        result += [list2[i]]

    return result


print(listlar([1, 2, 3], [11, 22, 33]))
print(listlar([1, 2, 3, 4, 5], [11, 22, 33]))
print(listlar([1, 2], [11, 22, 33, 44, 55]))
